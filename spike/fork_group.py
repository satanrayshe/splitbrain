"""Throwaway: can two machines be captured together and carried on, as a pair, with the TCP session between them intact?"""

import time
import traceback
from datetime import timedelta

import virtax

IMAGES = ["mirror.gcr.io/library/redis:7-alpine", "docker.io/library/redis:7-alpine", "public.ecr.aws/docker/library/redis:7-alpine"]
IDLE = ["tail", "-f", "/dev/null"]
INNER = {"a": "10.99.0.1", "b": "10.99.0.2"}
MAC = {"a": "02:00:00:00:00:01", "b": "02:00:00:00:00:02"}


def run(c, machine, script, quiet=False, timeout=30):
    out, code = b"", None
    with c.inside.exec(machine, ["sh", "-c", script], timeout=timedelta(seconds=timeout)) as cmd:
        cmd.end()
        for written in cmd:
            match written:
                case virtax.Output(bytes=data):
                    out += data
                case virtax.Exited(code=k):
                    code = k
    text = out.decode(errors="replace").strip()
    if not quiet:
        print(f"   $ {script[:90]} -> {code}: {text[-300:]}", flush=True)
    return code, text


class step:
    def __init__(self, name):
        self.name = name

    def __enter__(self):
        self.t = time.perf_counter()

    def __exit__(self, *exc):
        print(f"[{time.perf_counter() - self.t:7.3f}s] {self.name}{' FAILED' if exc[0] else ''}", flush=True)


def attempt(name, fn):
    try:
        with step(name):
            return fn()
    except Exception:
        print(traceback.format_exc().strip().splitlines()[-1])
        return None


def address(c, machine):
    shape = c.machine.get(machine).shape
    for device in shape.devices:
        if getattr(device, "address", None):
            return str(device.address)
    raise RuntimeError(f"no address in {shape}")


def stitch(c, machines):
    """Points each machine's overlay at where its peers are now."""
    real = {name: address(c, m) for name, m in machines.items()}
    for name, m in machines.items():
        lines = [f"bridge fdb replace {MAC[p]} dev vx0 dst {real[p]} self permanent" for p in machines if p != name]
        run(c, m, " && ".join(lines), quiet=True)
    return real


with virtax.Client() as c:
    one = c.network.create(name="one")
    two = c.network.create(name="two")
    image = None
    for ref in IMAGES:
        with step(f"image {ref}"):
            disk = c.disk.from_image(ref)
            for _ in range(80):
                disk = c.disk.get(disk.id)
                if disk.ready or disk.failed:
                    break
                time.sleep(0.5)
        if disk.ready:
            image = virtax.FromOci(disk=disk.id, says=disk.says)
            break
        print("   not ready:", disk.failed or disk.waiting)
        attempt("remove", lambda: c.disk.remove(disk.id))

    with step("bake: boot"):
        baker = c.machine.create(image, name="baker", memory=512 * virtax.MiB, command=IDLE,
                                 devices=[virtax.NetDevice(network=one.id, name="eth0")], wait=True).machine
    print("baker shape:", c.machine.get(baker).shape)
    run(c, baker, "ip -4 addr show eth0; ip route; cat /etc/resolv.conf")
    run(c, baker, "ping -c 1 -W 3 1.1.1.1 | tail -n 2; nslookup dl-cdn.alpinelinux.org 2>&1 | tail -n 3", timeout=20)
    with step("bake: apk add"):
        run(c, baker, "apk add --no-cache iproute2 python3 py3-redis 2>&1 | tail -n 2", timeout=120)
    with step("bake: stop"):
        run(c, baker, "sync", quiet=True)
        c.machine.stop(baker, wait=True)
    golden = image.disk

    def boot(name):
        with step(f"copy golden for {name}"):
            disk = c.disk.copy(golden, name=f"{name}-boot", wait=True)
        with step(f"boot {name}"):
            return c.machine.create(virtax.FromOci(disk=disk.id, says=image.says), name=name, memory=256 * virtax.MiB,
                                    command=IDLE, devices=[virtax.NetDevice(network=one.id, name="eth0")], wait=True).machine

    base = {"a": boot("a"), "b": boot("b")}
    for name, m in base.items():
        run(c, m, f"ip link add vx0 type vxlan id 7 dstport 4789 nolearning && ip link set vx0 address {MAC[name]} mtu 1400 up"
                  f" && ip addr add {INNER[name]}/24 dev vx0", quiet=True)
        for peer in base:
            if peer != name:
                run(c, m, f"ip neigh replace {INNER[peer]} lladdr {MAC[peer]} dev vx0 nud permanent", quiet=True)
    print("real:", stitch(c, base))
    run(c, base["a"], f"ping -c 2 -W 2 {INNER['b']} | tail -n 2")
    run(c, base["a"], f"redis-server --daemonize yes --bind {INNER['a']} --protected-mode no --dir /tmp | tail -n 1")
    run(c, base["b"], f"redis-server --daemonize yes --bind {INNER['b']} --protected-mode no --dir /tmp --replicaof {INNER['a']} 6379 | tail -n 1")
    for _ in range(40):
        code, out = run(c, base["b"], f"redis-cli -h {INNER['b']} info replication | grep link_status", quiet=True)
        if "up" in out:
            break
        time.sleep(0.5)
    print("link:", out)
    run(c, base["a"], f"redis-cli -h {INNER['a']} set before cut")
    time.sleep(3)
    run(c, base["a"], f"redis-cli -h {INNER['a']} client list | grep -o 'addr=[^ ]* .*age=[0-9]*' | cut -c1-60")

    with step("cut: pause, capture, resume"):
        for m in base.values():
            c.machine.pause(m, wait=True)
        points = {name: c.machine.capture(m, name=f"{name}-cut") for name, m in base.items()}
        for m in base.values():
            c.machine.resume(m, wait=True)
    with step("points ready"):
        points = {name: c.point.ready(p) for name, p in points.items()}
    run(c, base["a"], f"redis-cli -h {INNER['a']} set after cut")

    def fork(tag):
        made = {}
        for name, point in points.items():
            start = c.image.point(point)
            made[name] = c.machine.create(start, name=f"{name}-{tag}",
                                          devices=[virtax.NetDevice(network=two.id, name="eth0")], wait=True).machine
        return made

    with step("fork the pair"):
        u1 = fork("u1")
    run(c, u1["a"], "ip -4 addr show eth0 | grep inet; date -u")
    print("host date:", time.strftime("%H:%M:%S", time.gmtime()))
    with step("stitch"):
        print("real:", stitch(c, u1))
    time.sleep(2)
    run(c, u1["a"], f"redis-cli -h {INNER['a']} set only-in-fork 1; redis-cli -h {INNER['a']} keys '*' | tr '\\n' ' '")
    time.sleep(1)
    run(c, u1["a"], f"redis-cli -h {INNER['a']} client list | grep -o 'addr=[^ ]* .*age=[0-9]*' | cut -c1-60")
    run(c, u1["b"], f"redis-cli -h {INNER['b']} info replication | grep -E 'link_status|master_sync|slave_read_repl'; redis-cli -h {INNER['b']} keys '*' | tr '\\n' ' '")
    run(c, base["b"], f"redis-cli -h {INNER['b']} keys '*' | tr '\\n' ' '")

    with step("fork the pair again"):
        u2 = attempt("second fork", lambda: fork("u2"))

    attempt("unplug b eth0", lambda: c.machine.unplug(u1["b"], "eth0"))
    time.sleep(2)
    run(c, u1["b"], "ip -br link | tr '\\n' ';'")
    attempt("plug b eth0", lambda: c.machine.plug(u1["b"], virtax.NetDevice(network=two.id, name="eth0")))
    time.sleep(2)
    run(c, u1["b"], "ip -br -4 addr | tr '\\n' ';'; ip link show vx0 | head -n 1")
    attempt("hibernate b", lambda: c.machine.hibernate(u1["b"], wait=True))
    time.sleep(5)
    attempt("wake b", lambda: c.machine.wake(u1["b"], wait=True))
    run(c, u1["b"], "date -u")
    print("host date:", time.strftime("%H:%M:%S", time.gmtime()))
    attempt("resize b memory", lambda: c.machine.resize(u1["b"], memory=128 * virtax.MiB))
    run(c, u1["b"], "free -m | sed -n 2p")
