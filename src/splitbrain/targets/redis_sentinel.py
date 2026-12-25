"""Redis with Sentinel, from the official image with Redis's default settings (Sentinel's down-after is 3 s
unless a variant says otherwise): three servers, each a Redis and a
Sentinel, and one client that adds unique integers to a set.

Redis replicates asynchronously, and its documentation says a failover can lose acknowledged writes. This target
is here to measure how many, under which fault, and whether `min-replicas-to-write` bounds it as documented.
"""

from __future__ import annotations

import ipaddress
import json
from collections import Counter
from collections.abc import Sequence
from importlib import resources

from ..check import Op
from ..overlay import Overlay

SERVICE = "mymaster"
KEY = "splitbrain"
WORKLOAD = "/opt/splitbrain/setadd.py"
OPS = "/var/log/splitbrain/ops.jsonl"
STOP = "/tmp/splitbrain-stop"
VARIANTS = {
    "default": "",
    # What the Redis documentation recommends against losing writes on an isolated primary.
    "guarded": " --min-replicas-to-write 1 --min-replicas-max-lag 2",
    # Redis as it ships, and Sentinel with the timeouts it ships with too (see SENTINEL_TIMES).
    "sentinel-defaults": "",
}
SENTINEL_TIMES = {"sentinel-defaults": (30000, 180000)}
"""down-after-milliseconds and failover-timeout of a variant. The others use 3000 and 10000 so a trial fits in a
minute; Sentinel's own defaults are 30000 and 180000."""


PEERS = ("master", "replicas", "sentinels")
"""What a sentinel keeps a link to, as its SENTINEL subcommands name them."""

WATCH = (
    "import time",
    "w, m = time.time(), time.monotonic()",
    "while True:",
    "    time.sleep(0.05)",
    "    a, b = time.time(), time.monotonic()",
    "    if abs(a - w - (b - m)) > 0.03 or b - m > 0.25:",
    '        open("/var/log/stalls", "a").write("%.3f %.3f %.3f\\n" % (a, a - w, b - m))',
    "    w, m = a, b",
)
"""Run on every server. Between two looks 50 ms apart it notes a wall clock that was set (it moved 30 ms more or
less than the monotonic clock did) and a machine that stood still (the monotonic clock moved a quarter of a second
or more). It is how a run knows what a pause, a capture or a fork did to a guest's sense of time."""


def parse_stalls(text: str) -> list[tuple[float, float, float]]:
    """(when it was noticed on the wall clock, how far the wall clock moved, how far the monotonic clock moved)."""
    found = []
    for line in text.splitlines():
        parts = line.split()
        if len(parts) == 3:
            try:
                found.append((float(parts[0]), float(parts[1]), float(parts[2])))
            except ValueError:
                continue
    return found


IMAGE = "sha256:7f7d30b7fdd09467bac58198a1f166dd69789d348d4fe859cccb20e0cf287fbe"
"""The redis:7-alpine image of 25 December 2026: Redis 7.4.12, and redis-py 6.1.0 as Alpine's py3-redis. Named by
its digest so that a later image cannot change what was measured."""
REGISTRIES = ("mirror.gcr.io", "docker.io", "public.ecr.aws/docker")


class RedisSentinel:
    name = "redis-sentinel"
    images = tuple(f"{registry}/library/redis:7-alpine@{IMAGE}" for registry in REGISTRIES)
    packages = ("iproute2", "python3", "py3-redis")
    servers = ("r1", "r2", "r3")
    client = "c1"
    nodes = servers + (client,)

    def __init__(
        self,
        variant: str = "default",
        down_after_ms: int = 3000,
        threads: int = 4,
        gap: float = 0.02,
        memory_mib: int = 128,
    ) -> None:
        if variant not in VARIANTS:
            raise ValueError(f"no variant '{variant}' (there are {', '.join(VARIANTS)})")
        if memory_mib < 64:
            raise ValueError("a machine needs at least 64 MiB")
        self.memory_mib = memory_mib
        self.variant = variant
        self.down_after_ms, self.failover_timeout_ms = SENTINEL_TIMES.get(variant, (down_after_ms, 10000))
        self.threads = threads
        self.gap = gap

    # -- what runs in the servers

    def _redis(self, node: str, overlay: Overlay) -> str:
        follow = "" if node == self.servers[0] else f" --replicaof {overlay.inner(self.servers[0])} 6379"
        return (
            f"redis-server --daemonize yes --bind {overlay.inner(node)} --protected-mode no --dir /data"
            f" --logfile /var/log/redis.log{VARIANTS[self.variant]}{follow}"
        )

    def start(self, node: str, overlay: Overlay) -> str:
        """The script that starts a node's services; nothing for the client."""
        if node == self.client:
            return ""
        first = overlay.inner(self.servers[0])
        conf = "\n".join(
            [
                "port 26379",
                f"bind {overlay.inner(node)}",
                "daemonize yes",
                "logfile /var/log/sentinel.log",
                "dir /tmp",
                f"sentinel announce-ip {overlay.inner(node)}",
                f"sentinel monitor {SERVICE} {first} 6379 2",
                f"sentinel down-after-milliseconds {SERVICE} {self.down_after_ms}",
                f"sentinel failover-timeout {SERVICE} {self.failover_timeout_ms}",
                f"sentinel parallel-syncs {SERVICE} 1",
            ]
        )
        watch = " ".join(f"'{line}'" for line in WATCH)
        return (
            "sysctl -qw vm.overcommit_memory=1; mkdir -p /data /etc/splitbrain"
            f" && printf '%s\\n' '{conf}' > /etc/splitbrain/sentinel.conf"
            f" && {self._redis(node, overlay)} && redis-sentinel /etc/splitbrain/sentinel.conf"
            f" && printf '%s\\n' {watch} > /etc/splitbrain/watch.py"
            " && (nohup python3 /etc/splitbrain/watch.py >/dev/null 2>&1 &)"
        )

    def versions(self) -> str:
        """What is installed in a guest, for the record."""
        return "python3 -c 'import redis; print(\"redis-py\", redis.__version__)'; redis-server --version"

    def stalls(self) -> str:
        """What this machine's watcher noted: a line for each time its wall clock was set or it stood still."""
        return "cat /var/log/stalls 2>/dev/null; true"

    def crash(self, node: str) -> str:
        self._server(node)
        return "pkill -9 redis-server; true"

    def restart(self, node: str, overlay: Overlay) -> str:
        """Starts the node's Redis again with the command it was first started with, as a supervisor would."""
        self._server(node)
        return self._redis(node, overlay)

    def _server(self, node: str) -> None:
        if node not in self.servers:
            raise ValueError(f"{node} runs no Redis")

    # -- what runs in the client

    def files(self) -> dict[str, bytes]:
        body = resources.files("splitbrain.workloads").joinpath("setadd.py").read_bytes()
        return {WORKLOAD: body}

    def start_workload(self, overlay: Overlay) -> str:
        sentinels = ",".join(overlay.inner(node) for node in self.servers)
        return (
            f"rm -f {STOP}; mkdir -p /var/log/splitbrain;"
            f" nohup python3 {WORKLOAD} {sentinels} {self.threads} {self.gap} >/var/log/splitbrain/workload.log 2>&1 &"
        )

    def stop_workload(self) -> str:
        """Asks the writers to stop and waits until the last write in flight has been answered and noted."""
        return f"touch {STOP}; for i in $(seq 100); do pgrep -f '[s]etadd.py' >/dev/null || break; sleep 0.1; done"

    def read_ops(self) -> str:
        return f"cat {OPS}"

    def ask_sentinels(self, overlay: Overlay) -> str:
        """One line for each sentinel: the primary it names, or an empty line when it does not answer."""
        return "; ".join(
            f'echo "$(timeout 2 redis-cli -h {overlay.inner(node)} -p 26379 sentinel get-master-addr-by-name {SERVICE}'
            ' 2>/dev/null | head -n 1)"'
            for node in self.servers
        )

    def said(self) -> str:
        """What this machine's sentinel logged about the primary: who it thought was down, votes, switches, TILT."""
        return (
            "grep -E '[+-](sdown|odown|tilt|try-failover|vote-for-leader|elected-leader|selected-slave"
            "|promoted-slave|failover-end|switch-master|new-epoch|convert-to-slave)'"
            " /var/log/sentinel.log | tail -n 40; true"
        )

    def ask_tilt(self, overlay: Overlay) -> str:
        """One line for each sentinel that answers: sentinel_tilt:1 while it refuses to act."""
        return (
            "; ".join(
                f"timeout 2 redis-cli -h {overlay.inner(node)} -p 26379 info sentinel 2>/dev/null | grep sentinel_tilt:"
                for node in self.servers
            )
            + "; true"
        )

    def ask_heard(self, overlay: Overlay) -> str:
        """For each sentinel, how many milliseconds ago it last had a valid reply from the primary, from each
        replica and from each other sentinel: one number to a line, five for each sentinel."""
        asks = "; ".join(f"timeout 2 redis-cli -h $s -p 26379 sentinel {what} {SERVICE} 2>/dev/null" for what in PEERS)
        hosts = " ".join(overlay.inner(node) for node in self.servers)
        return f"for s in {hosts}; do {asks}; done | awk 'p{{print; p=0}} /^last-ok-ping-reply$/{{p=1}}'; true"

    def ask_replication(self, address: str) -> str:
        return f"timeout 2 redis-cli -h {address} info replication 2>/dev/null"

    def read_members(self, address: str) -> str:
        return f"redis-cli -h {address} smembers {KEY}"


def _is_address(text: str) -> bool:
    try:
        ipaddress.IPv4Address(text)
    except ValueError:
        return False
    return True


def majority(answers: Sequence[str]) -> str | None:
    """The address more than half of the sentinels name; none when they do not agree that far."""
    named = Counter(answer.strip() for answer in answers if _is_address(answer.strip()))
    if not named:
        return None
    address, votes = named.most_common(1)[0]
    return address if votes * 2 > len(answers) else None


def online_replicas(info: str) -> int:
    """How many replicas the server says are online; -1 when it is not a primary."""
    if "role:master" not in info:
        return -1
    return sum(1 for line in info.splitlines() if line.startswith("slave") and "state=online" in line)


def parse_ops(text: str) -> list[Op]:
    ops = []
    lines = text.split("\n")
    for index, line in enumerate(lines):
        if not line.strip():
            continue
        try:
            raw = json.loads(line)
        except json.JSONDecodeError:
            if index == len(lines) - 1:
                break  # the line being written when the log was read
            raise ValueError(f"line {index + 1} of the client's log is not JSON: {line[:80]}") from None
        if raw["o"] not in ("ok", "fail", "unknown"):
            raise ValueError(f"line {index + 1} of the client's log has the outcome '{raw['o']}'")
        ops.append(
            Op(
                value=int(raw["v"]),
                outcome=raw["o"],
                start=float(raw["s"]),
                end=float(raw["e"]),
                server=raw.get("to", ""),
            )
        )
    return ops


def parse_members(text: str) -> set[int]:
    members = set()
    for line in text.splitlines():
        if line.strip():
            try:
                members.add(int(line))
            except ValueError:
                raise ValueError(f"the final read is not a list of numbers: {line[:120]}") from None
    return members
