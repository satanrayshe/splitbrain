"""Builds a cluster of a target, and runs one fault schedule against one copy of it."""

from __future__ import annotations

import asyncio
import time
from collections.abc import Awaitable, Callable
from dataclasses import asdict, dataclass, field

from .check import Verdict, check, longest_silence, split_lost
from .group import Cluster, Pair, destroy, stitch
from .overlay import Overlay
from .platform import Boot, Platform
from .schedule import Action, Schedule
from .targets.redis_sentinel import RedisSentinel, majority, online_replicas, parse_members, parse_ops, parse_stalls

Now = Callable[[], float]
Sleep = Callable[[float], Awaitable[None]]
MENDS = ("heal", "plug", "resume", "wake", "restart")
"""The actions that undo a fault."""
GUEST_CLOCK = 'python3 -c "import time; print(time.time())"'
GUEST_OFFSET = 'python3 -c "import time; print(time.time() - time.monotonic())"'


@dataclass(frozen=True, slots=True)
class Settled:
    primary: str | None
    """The inner address most sentinels name."""
    agreed: bool
    """Most sentinels name one primary, and it says both replicas are online."""
    waited: float


@dataclass(slots=True)
class Trial:
    schedule: str
    """The schedule's line."""
    tag: str
    verdict: Verdict | None
    """None when the trial itself broke: see `error`."""
    settled: bool
    primary_after: str | None
    """The node that is primary at the end."""
    lost_window: tuple[float, float] | None
    """In seconds since the trial began."""
    events: list[dict] = field(default_factory=list)
    """Each fault as it was applied: when it was due, when it began, how long applying it took."""
    seconds: dict[str, float] = field(default_factory=dict)
    """How long each stage took: setup (fork or build), faults, settle, read."""
    error: str | None = None
    """Why the trial could not be run to its end; a broken trial says nothing about the target."""
    said: dict[str, list[str]] = field(default_factory=dict)
    """The last things each server's sentinel logged about the primary: the evidence for what the trial found."""
    stalls: dict[str, list[tuple[float, float, float]]] = field(default_factory=dict)
    """Each time a server's watcher saw its wall clock set (30 ms more or less than the monotonic clock moved) or
    the machine stand still (a quarter of a second or more) between two looks 50 ms apart: when (wall clock), how
    far the wall clock moved, how far the monotonic clock moved. A fork inherits its base's."""
    steps: dict[str, float] = field(default_factory=dict)
    """How far the fork stepped each machine's clock, in seconds. Sentinel forgives 2."""
    silence: float | None = None
    """The longest time since the fork in which no write was acknowledged, in seconds."""
    lost_after_mend: int | None = None
    """Of the writes lost since the fork, those begun after the last fault was mended."""
    lost_by_server: dict[str, int] = field(default_factory=dict)
    """Of the writes lost since the fork, how many each server had acknowledged."""
    acknowledged_since_fork: int = 0
    lost_since_fork: int = 0
    """The verdict counts the client's whole history, which the universe inherited; these count its own part."""

    def to_json(self) -> dict:
        data = asdict(self)
        verdict = data["verdict"]
        if verdict is None:
            return data
        for name in ("lost", "recovered", "surfaced", "phantom"):
            verdict[f"{name}_count"] = len(verdict[name])
            verdict[name] = verdict[name][:50]  # the counts are whole; the lists are a sample
        verdict["passed"] = self.verdict.passed
        return data


async def bake(platform: Platform, target: RedisSentinel, tag: str) -> Boot:
    """The boot disk every node is copied from: the target's stock image, with the packages the overlay and the
    client need and the workload's files. Baked by booting the image once on virtax itself; no image is built
    anywhere else."""
    image = await platform.image(target.images)
    network = await platform.network(f"splitbrain-{tag}-bake")
    machine = await platform.boot(image, f"bake-{tag}", network, 512)
    try:
        packages = " ".join(target.packages)
        (await platform.sh(machine, f"apk add --no-cache {packages} 2>&1 | tail -n 3", timeout=240)).ok("apk add")
        for path, body in target.files().items():
            await platform.put(machine, path, body)
        (await platform.sh(machine, "command -v bridge >/dev/null && python3 -c 'import redis' && sync")).ok("the bake")
    finally:
        await platform.retire(machine)
        await platform.remove_network(network)
    return image


async def build(
    platform: Platform, target: RedisSentinel, golden: Boot, tag: str, warm: float = 5.0, sleep: Sleep = asyncio.sleep
) -> Cluster:
    """A new cluster from the golden disk: machines, overlay, services, a healthy replica set, and the client
    writing for `warm` seconds."""
    overlay = Overlay(target.nodes)
    network = await platform.network(f"splitbrain-{tag}")

    async def boot(node: str) -> str:
        disk = await platform.copy(golden.disk, f"{node}-{tag}-boot")
        return await platform.boot(Boot(disk=disk, says=golden.says), f"{node}-{tag}", network, target.memory_mib)

    made = await asyncio.gather(*(boot(node) for node in target.nodes), return_exceptions=True)
    machines = {node: m for node, m in zip(target.nodes, made, strict=True) if not isinstance(m, BaseException)}
    cluster = Cluster(tag=tag, network=network, machines=machines, overlay=overlay)
    try:
        for result in made:
            if isinstance(result, BaseException):
                raise result
        hosts = overlay.hosts().replace("\n", "\\n")
        for node, machine in machines.items():
            (await platform.sh(machine, f"{overlay.setup(node)} && printf '{hosts}' >> /etc/hosts")).ok(
                f"overlay on {node}"
            )
        await stitch(platform, cluster)
        for node in target.servers:
            (await platform.sh(machines[node], target.start(node, overlay))).ok(f"starting {node}")
        ready = await settle(platform, cluster, target, timeout=60, sleep=sleep)
        if not ready.agreed:
            raise RuntimeError(f"the cluster {tag} did not become healthy in {ready.waited:.0f} s")
        (await platform.sh(machines[target.client], target.start_workload(overlay))).ok("starting the workload")
        await sleep(warm)
    except BaseException:
        await destroy(platform, cluster)
        raise
    return cluster


async def settle(
    platform: Platform,
    cluster: Cluster,
    target: RedisSentinel,
    timeout: float = 45.0,
    now: Now = time.monotonic,
    sleep: Sleep = asyncio.sleep,
) -> Settled:
    """Waits until most sentinels name one primary and that primary says both replicas are online."""
    client = cluster.machines[target.client]
    began = now()
    primary = None
    while True:
        answers = (await platform.sh(client, target.ask_sentinels(cluster.overlay), timeout=15)).output.split("\n")
        answers += [""] * (len(target.servers) - len(answers))
        primary = majority(answers[: len(target.servers)])
        if primary is not None:
            info = (await platform.sh(client, target.ask_replication(primary), timeout=10)).output
            if online_replicas(info) == len(target.servers) - 1:
                return Settled(primary=primary, agreed=True, waited=now() - began)
        if now() - began >= timeout:
            return Settled(primary=primary, agreed=False, waited=now() - began)
        await sleep(1.0)


async def clock(platform: Platform, cluster: Cluster, target: RedisSentinel) -> float:
    """The client's wall clock, which is the clock its log of writes is kept in."""
    return float((await platform.sh(cluster.machines[target.client], GUEST_CLOCK)).ok("reading the client's clock"))


async def clock_offsets(platform: Platform, cluster: Cluster) -> dict[str, float]:
    """For each machine, how far its wall clock is ahead of the time it has lived through. virtax puts a guest's
    wall clock right whenever it lets it run again, so this grows by exactly the time the guest was not running:
    the difference between a fork's machine and its original is the step that machine saw."""
    asked = await asyncio.gather(*(platform.sh(machine, GUEST_OFFSET) for machine in cluster.machines.values()))
    return {
        node: float(answer.ok(f"reading {node}'s clocks")) for node, answer in zip(cluster.machines, asked, strict=True)
    }


async def wall_lag(platform: Platform, cluster: Cluster, wall: Callable[[], float] = time.time) -> dict[str, float]:
    """For each machine, how far its wall clock is behind this host's, to about the time one question takes. A
    guest whose clocks stand still while it is paused, and are not put right after, falls behind by every pause."""

    async def one(machine: str) -> float:
        before = wall()
        answer = await platform.sh(machine, GUEST_CLOCK)
        return round((before + wall()) / 2 - float(answer.ok("reading a clock")), 3)

    lags = await asyncio.gather(*(one(machine) for machine in cluster.machines.values()))
    return dict(zip(cluster.machines, lags, strict=True))


async def thaw(
    platform: Platform,
    cluster: Cluster,
    target: RedisSentinel,
    timeout: float = 45.0,
    now: Now = time.monotonic,
    sleep: Sleep = asyncio.sleep,
) -> float:
    """Waits until no sentinel is in TILT, and answers how long that took.

    A machine started from a point finds its clock moved on by the age of the point. Sentinel takes a step of more
    than 2 s as a sign its host cannot be trusted and does nothing for 30 s, failovers included. A fault injected
    in that time would test nothing, so a trial does not begin until it is over. A fork of a fresh cut never
    enters it."""
    client = cluster.machines[target.client]
    began = now()
    while True:
        said = (await platform.sh(client, target.ask_tilt(cluster.overlay), timeout=15)).output
        answered = said.count("sentinel_tilt:")
        if answered == len(target.servers) and "sentinel_tilt:1" not in said:
            return now() - began
        if now() - began >= timeout:
            if answered < len(target.servers):  # silence is not readiness
                missing = len(target.servers) - answered
                raise RuntimeError(f"{missing} sentinel(s) of {cluster.tag} did not answer for {timeout:.0f} s")
            raise RuntimeError(f"a sentinel of {cluster.tag} is still in TILT after {timeout:.0f} s")
        await sleep(1.0)


async def listen(
    platform: Platform,
    cluster: Cluster,
    target: RedisSentinel,
    limit: float = 1.5,
    timeout: float = 20.0,
    now: Now = time.monotonic,
    sleep: Sleep = asyncio.sleep,
) -> float:
    """Waits until every sentinel has had a valid reply from the primary, from both replicas and from both other
    sentinels within the last `limit` seconds, and answers how long that took.

    A fork's machines run for a second or two before its overlay is re-pointed at their new addresses, and TCP backs
    off while nothing gets through. A partition that began on top of that silence would be longer, to the
    sentinels, than its schedule says, so a trial does not begin until every link has just been heard on."""
    client = cluster.machines[target.client]
    expected = len(target.servers) * (2 * len(target.servers) - 1)
    began = now()
    while True:
        said = (await platform.sh(client, target.ask_heard(cluster.overlay), timeout=15)).output
        ages = [int(word) for word in said.split() if word.isdigit()]
        if len(ages) == expected and max(ages) <= limit * 1000:
            return now() - began
        if now() - began >= timeout:
            if len(ages) != expected:  # silence is not readiness
                raise RuntimeError(
                    f"the sentinels of {cluster.tag} told of {len(ages)} of {expected} peers for {timeout:.0f} s"
                )
            raise RuntimeError(
                f"a sentinel of {cluster.tag} had not heard from a peer for {max(ages) / 1000:.1f} s"
                f" after {timeout:.0f} s of waiting"
            )
        await sleep(1.0)


async def leads(platform: Platform, cluster: Cluster, target: RedisSentinel) -> None:
    """Refuses a cluster whose primary is not the first server. The schedules name the primary as that server; in
    a copy of a cluster that has failed over, "isolate the primary" would isolate a replica and say nothing."""
    first = cluster.overlay.inner(target.servers[0])
    said = (
        await platform.sh(cluster.machines[target.client], target.ask_sentinels(cluster.overlay), timeout=15)
    ).output
    answers = [answer.strip() for answer in said.split("\n")][: len(target.servers)]
    if answers != [first] * len(target.servers):
        named = majority(answers) or "no one server"
        raise RuntimeError(
            f"{cluster.tag} names {named} as primary, and the schedules mean {target.servers[0]} ({first}):"
            " a fault given to it would not be the fault its schedule describes"
        )


async def apply(platform: Platform, cluster: Cluster, target: RedisSentinel, action: Action) -> None:
    """Does one fault to the cluster. Faults of the platform go through virtax; cuts go through the overlay."""
    kind, node = action.kind, action.node
    machine = cluster.machines[node] if node else ""
    if kind == "cut":
        cluster.cuts |= {Pair({node, peer}) for peer in action.peers}
        await stitch(platform, cluster)
    elif kind == "heal":
        cluster.cuts.clear()
        await stitch(platform, cluster)
    elif kind in ("pause", "hibernate"):
        await (platform.pause(machine) if kind == "pause" else platform.hibernate(machine))
        cluster.dark.add(node)
    elif kind in ("resume", "wake"):
        await (platform.resume(machine) if kind == "resume" else platform.wake(machine))
        cluster.dark.discard(node)
        await stitch(platform, cluster)  # it missed whatever changed while it was dark
    elif kind == "unplug":
        await platform.unplug(machine)
        await stitch(platform, cluster)  # its peers forget it
    elif kind == "plug":
        await platform.plug(machine, cluster.network)
        await stitch(platform, cluster)  # it has a new outer address
    elif kind == "crash":
        await platform.sh(machine, target.crash(node))
    elif kind == "restart":
        (await platform.sh(machine, target.restart(node, cluster.overlay))).ok(f"restarting {node}")
    else:
        raise ValueError(f"no fault '{kind}'")


async def run_trial(
    platform: Platform,
    cluster: Cluster,
    target: RedisSentinel,
    schedule: Schedule,
    tail: float = 2.0,
    settle_timeout: float = 45.0,
    forked_at: float | None = None,
    now: Now = time.monotonic,
    sleep: Sleep = asyncio.sleep,
) -> Trial:
    """Runs the schedule against the cluster, mends what it left broken, waits for the cluster to settle, stops
    the writers, reads the final state from the primary and judges it. The client is already writing.

    `forked_at` is the client's clock when the universe was made; what was written from then on is the universe's
    own, the rest it inherited. Without it the trial's start is taken."""
    client = cluster.machines[target.client]
    thawed = await thaw(platform, cluster, target, now=now, sleep=sleep)
    heard = await listen(platform, cluster, target, now=now, sleep=sleep)
    await leads(platform, cluster, target)
    began = now()
    guest_began = await clock(platform, cluster, target)
    events: list[dict] = []

    async def do(action: Action) -> None:
        started = now()
        await apply(platform, cluster, target, action)
        events.append(
            {
                "due": action.at,
                "at": round(started - began, 3),
                "took": round(now() - started, 3),
                "what": action.words().split(" ", 1)[1],
            }
        )

    for action in schedule.actions:
        await sleep(began + action.at - now())
        await do(action)
    faults_done = now()

    left = schedule.left_broken()
    at = now() - began
    for node in left["paused"]:
        await do(Action(at=at, kind="resume", node=node))
    for node in left["hibernated"]:
        await do(Action(at=at, kind="wake", node=node))
    for node in left["unplugged"]:
        await do(Action(at=at, kind="plug", node=node))
    for node in left["crashed"]:
        await do(Action(at=at, kind="restart", node=node))
    if left["cut"]:
        await do(Action(at=at, kind="heal"))
    await sleep(tail)

    settled = await settle(platform, cluster, target, timeout=settle_timeout, now=now, sleep=sleep)
    settle_done = now()
    await platform.sh(client, target.stop_workload(), timeout=20)
    ops = parse_ops((await platform.sh(client, target.read_ops(), timeout=60)).ok("reading the client's log"))
    final = None
    if settled.agreed:
        # A failover can end while the writers are being stopped: the read is from whoever is the primary now.
        settled = await settle(platform, cluster, target, timeout=settle_timeout, now=now, sleep=sleep)
    if settled.agreed:
        await sleep(0.5)  # the last acknowledged writes reach the primary's set before it is read
        final = parse_members(
            (await platform.sh(client, target.read_members(settled.primary), timeout=60)).ok("the final read")
        )
    verdict = check(ops, final)
    logs = await asyncio.gather(
        *(platform.sh(cluster.machines[node], target.said(), timeout=15) for node in target.servers),
        return_exceptions=True,
    )
    said = {
        node: log.output.splitlines()
        for node, log in zip(target.servers, logs, strict=True)
        if not isinstance(log, BaseException)
    }
    noted = await asyncio.gather(
        *(platform.sh(cluster.machines[node], target.stalls(), timeout=15) for node in target.servers),
        return_exceptions=True,
    )
    stalls = {
        node: parse_stalls(one.output)
        for node, one in zip(target.servers, noted, strict=True)
        if not isinstance(one, BaseException)
    }
    since = guest_began if forked_at is None else min(forked_at, guest_began)
    own = {op.value for op in ops if op.outcome == "ok" and op.start >= since}

    inner = {cluster.overlay.inner(node): node for node in target.servers}
    mends = [e["at"] + e["took"] for e in events if e["what"].split()[0] in MENDS]
    after_mend, by_address = split_lost(ops, verdict.lost, since, guest_began + max(mends) if mends else None)
    window = verdict.lost_window
    return Trial(
        schedule=schedule.line(),
        tag=cluster.tag,
        verdict=verdict,
        settled=settled.agreed,
        primary_after=inner.get(settled.primary) if settled.primary else None,
        lost_window=(round(window[0] - guest_began, 3), round(window[1] - guest_began, 3)) if window else None,
        events=events,
        said=said,
        stalls=stalls,
        silence=longest_silence(ops, guest_began),
        acknowledged_since_fork=len(own),
        lost_since_fork=len(own.intersection(verdict.lost)),
        lost_after_mend=after_mend,
        lost_by_server={inner.get(address, address): count for address, count in by_address.items()},
        seconds={
            "thaw": round(thawed, 3),
            "heard": round(heard, 3),
            "faults": round(faults_done - began, 3),
            "settle": round(settle_done - faults_done, 3),
            "read": round(now() - settle_done, 3),
        },
    )
