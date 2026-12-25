"""Throwaway: can two machines be captured together and carried on, as a pair, on another network with the same addresses?"""

import time
import traceback

import virtax

IMAGE = "public.ecr.aws/docker/library/redis:7-alpine"
RANGE = "10.80.0.0/24"
A, B = "10.80.0.2", "10.80.0.3"


def run(client, machine, command):
    out, code = b"", None
    with client.inside.exec(machine, command) as cmd:
        cmd.end()
        for written in cmd:
            match written:
                case virtax.Output(bytes=data):
                    out += data
                case virtax.Exited(code=c):
                    code = c
    return code, out.decode(errors="replace").strip()


def step(name):
    class T:
        def __enter__(self):
            self.t = time.perf_counter()

        def __exit__(self, *exc):
            print(f"[{time.perf_counter() - self.t:7.3f}s] {name}{' FAILED' if exc[0] else ''}", flush=True)

    return T()


def attempt(name, fn):
    try:
        with step(name):
            return fn()
    except Exception:
        traceback.print_exc()
        return None


with virtax.Client() as c:
    print("sdk", getattr(virtax, "__version__", "?"))
    with step("network one"):
        one = c.network.create(range=RANGE, name="one")
    two = attempt("network two, same range", lambda: c.network.create(range=RANGE, name="two"))
    with step("image"):
        image = c.image.oci(IMAGE)
    with step("image again (second boot disk)"):
        image_b = c.image.oci(IMAGE)

    def boot(start, name, address, command):
        return c.machine.create(
            start,
            name=name,
            memory=256 * virtax.MiB,
            command=command,
            devices=[virtax.NetDevice(network=one.id, name="eth0", address=address)],
            wait=True,
        ).machine

    with step("boot a"):
        a = boot(image, "a", A, ["redis-server", "--protected-mode", "no"])
    with step("boot b"):
        b = boot(image_b, "b", B, ["redis-server", "--protected-mode", "no", "--replicaof", A, "6379"])
    for _ in range(40):
        code, out = run(c, b, ["redis-cli", "info", "replication"])
        if "master_link_status:up" in out:
            break
        time.sleep(0.5)
    print("b:", [line for line in out.splitlines() if "master" in line][:4])
    print(run(c, a, ["redis-cli", "set", "before", "cut"]))
    print(run(c, a, ["ip", "-4", "addr", "show", "eth0"]))

    with step("pause both"):
        c.machine.pause(a, wait=True)
        c.machine.pause(b, wait=True)
    with step("capture both"):
        pa = c.machine.capture(a, name="a-cut")
        pb = c.machine.capture(b, name="b-cut")
    with step("resume both"):
        c.machine.resume(a, wait=True)
        c.machine.resume(b, wait=True)
    with step("points ready"):
        pa = c.point.ready(pa)
        pb = c.point.ready(pb)
    print("point shape:", pa.shape)
    print(run(c, a, ["redis-cli", "set", "after", "cut"]))

    target = two or attempt("network two, no range", lambda: c.network.create(name="two"))

    def fork(point, name, address):
        with step(f"copy boot disk for {name}"):
            start = c.image.point(point)
        with step(f"start {name} from point"):
            return c.machine.create(
                start,
                name=name,
                devices=[virtax.NetDevice(network=target.id, name="eth0", address=address if two else None)],
                wait=True,
            ).machine

    with step("fork pair"):
        a2 = attempt("fork a", lambda: fork(pa, "a2", A))
        b2 = attempt("fork b", lambda: fork(pb, "b2", B))
    if a2 and b2:
        print("a2 shape:", c.machine.get(a2).shape)
        print(run(c, a2, ["ip", "-4", "addr", "show", "eth0"]))
        print("a2 keys:", run(c, a2, ["redis-cli", "keys", "*"]))
        print("a2 set:", run(c, a2, ["redis-cli", "set", "only-in-fork", "1"]))
        time.sleep(2)
        print("b2 replication:", [l for l in run(c, b2, ["redis-cli", "info", "replication"])[1].splitlines() if "master" in l][:5])
        print("b2 keys:", run(c, b2, ["redis-cli", "keys", "*"]))
        print("b  keys:", run(c, b, ["redis-cli", "keys", "*"]))
        print("a2 date:", run(c, a2, ["date", "-u"]), "host:", time.strftime("%H:%M:%S", time.gmtime()))

        # A partition by unplugging and plugging a net.
        attempt("unplug b2 eth0", lambda: c.machine.unplug(b2, "eth0"))
        time.sleep(3)
        print("b2 unplugged:", [l for l in run(c, b2, ["redis-cli", "info", "replication"])[1].splitlines() if "link" in l][:3])
        attempt("plug b2 eth0", lambda: c.machine.plug(b2, virtax.NetDevice(network=target.id, name="eth0", address=B if two else None)))
        time.sleep(5)
        print("b2 plugged:", [l for l in run(c, b2, ["redis-cli", "info", "replication"])[1].splitlines() if "link" in l][:3])
        print(run(c, b2, ["ip", "-4", "addr"]))
        with step("hibernate b2"):
            attempt("hibernate", lambda: c.machine.hibernate(b2, wait=True))
        with step("wake b2"):
            attempt("wake", lambda: c.machine.wake(b2, wait=True))
        print("b2 date after wake:", run(c, b2, ["date", "-u"]), "host:", time.strftime("%H:%M:%S", time.gmtime()))
