"""Against a real virtax cluster: `pytest -m virtax` with VIRTAX_API and VIRTAX_API_KEY set.

One Redis Sentinel cluster is built and cut once; every test forks it.
"""

import asyncio
import re
import time

import pytest

from splitbrain.group import cut, destroy, forget, fork, keep
from splitbrain.lab import bake, build, run_trial
from splitbrain.schedule import parse
from splitbrain.targets import RedisSentinel

pytestmark = pytest.mark.virtax


@pytest.fixture(scope="module")
def loop():
    made = asyncio.new_event_loop()
    yield made
    made.close()


@pytest.fixture(scope="module")
def lab(loop):
    import virtax

    from splitbrain.platform import VirtaxPlatform

    client = virtax.AsyncClient()
    loop.run_until_complete(client.__aenter__())
    platform = VirtaxPlatform(client, f"test-{int(time.time())}")
    target = RedisSentinel()

    async def make():
        golden = await bake(platform, target, "test")
        base = await build(platform, target, golden, "base", warm=3.0)
        taken = await cut(platform, base, "test-cut")
        await keep(platform, taken)
        return base, taken

    try:
        base, taken = loop.run_until_complete(make())
        yield platform, target, base, taken
    finally:
        loop.run_until_complete(platform.sweep())
        left = loop.run_until_complete(platform.leftovers())
        loop.run_until_complete(client.__aexit__(None, None, None))
        assert not any(left.values()), f"left on the cluster: {left}"


def replica_sessions(listing: str) -> dict[str, int]:
    """addr -> age in seconds, for the connections replicas hold to a primary."""
    found = {}
    for line in listing.splitlines():
        if "flags=S" in line:
            found[re.search(r"addr=(\S+)", line).group(1)] = int(re.search(r" age=(\d+)", line).group(1))
    return found


def test_a_forked_cluster_keeps_the_tcp_sessions_it_had_at_the_cut(loop, lab):
    platform, target, base, taken = lab

    async def go():
        r1 = target.servers[0]
        inner = base.overlay.inner(r1)
        before = replica_sessions((await platform.sh(base.machines[r1], f"redis-cli -h {inner} client list")).ok())
        universe = await fork(platform, taken, "tcp")
        try:
            await asyncio.sleep(3)
            after = replica_sessions(
                (await platform.sh(universe.machines[r1], f"redis-cli -h {inner} client list")).ok()
            )
            outer = {await platform.address(m) for m in universe.machines.values()}
            base_outer = {await platform.address(m) for m in base.machines.values()}
        finally:
            await destroy(platform, universe)
        return before, after, outer, base_outer

    before, after, outer, base_outer = loop.run_until_complete(go())
    assert len(before) == 2
    # The same two sockets, by address and port, still open in the copy: not reconnected, so their age kept counting.
    assert set(after) == set(before)
    assert all(age >= 3 for age in after.values())
    # And the copy is on other outer addresses than the original.
    assert outer.isdisjoint(base_outer)


def test_what_is_written_in_one_universe_is_in_no_other(loop, lab):
    platform, target, base, taken = lab

    async def go():
        one, two = await asyncio.gather(fork(platform, taken, "iso1"), fork(platform, taken, "iso2"))
        try:
            inner = base.overlay.inner(target.servers[0])

            async def has(cluster, key):
                return (await platform.sh(cluster.machines[target.client], f"redis-cli -h {inner} exists {key}")).ok()

            (await platform.sh(one.machines[target.client], f"redis-cli -h {inner} set only-in-one 1")).ok()
            return await has(one, "only-in-one"), await has(two, "only-in-one"), await has(base, "only-in-one")
        finally:
            await asyncio.gather(destroy(platform, one), destroy(platform, two))

    assert loop.run_until_complete(go()) == ("1", "0", "0")


def trial(loop, lab, line, tag):
    """Runs one schedule against a fork. What the servers say of themselves half way and at the end is printed, and
    pytest shows it when the test fails."""
    platform, target, base, _ = lab

    async def look(universe, when):
        r1, r2 = (universe.overlay.inner(n) for n in target.servers[:2])
        seen = await platform.sh(
            universe.machines["r2"],
            f"echo '--- {when}, seen from r2'; ping -c 1 -W 1 {r1} | sed -n 2p; bridge fdb show dev vx0;"
            f" redis-cli -h {r2} -p 26379 sentinel master mymaster | paste - - | grep -E 'flags|num-other|quorum';"
            " tail -n 12 /var/log/sentinel.log",
        )
        print(seen.output)

    async def go():
        taken = await cut(platform, base, f"fresh-{tag}")  # fresh, so the copy's clock steps by a moment only
        universe = await fork(platform, taken, tag)
        try:

            async def half_way():
                await asyncio.sleep(9)
                await look(universe, "9 s in")

            watching = asyncio.ensure_future(half_way())
            result = await run_trial(platform, universe, target, parse(line, target.nodes))
            await watching
            await look(universe, "at the end")
            return result
        finally:
            await destroy(platform, universe)
            await forget(platform, taken)

    return loop.run_until_complete(go())


def tilted(loop, platform, target, universe):
    asked = loop.run_until_complete(platform.sh(universe.machines[target.client], target.ask_tilt(universe.overlay)))
    return asked.output.count("sentinel_tilt:1")


def test_a_fork_of_an_old_cut_steps_the_clock_and_sentinel_refuses_to_act_for_a_while(loop, lab):
    # Found with this tool: the module's cut is many seconds old by now, the copies' clocks jump by that much, and
    # every Sentinel enters TILT, in which it does not fail over. A trial must not begin before it is over.
    platform, target, _, taken = lab
    universe = loop.run_until_complete(fork(platform, taken, "old"))
    try:
        time.sleep(1.5)
        assert tilted(loop, platform, target, universe) == 3
    finally:
        loop.run_until_complete(destroy(platform, universe))


def test_a_fork_of_a_fresh_cut_does_not(loop, lab):
    platform, target, base, _ = lab
    taken = loop.run_until_complete(cut(platform, base, "fresh"))
    universe = loop.run_until_complete(fork(platform, taken, "new"))
    try:
        time.sleep(1.5)
        assert tilted(loop, platform, target, universe) == 0
    finally:
        loop.run_until_complete(destroy(platform, universe))
        loop.run_until_complete(forget(platform, taken))


def test_with_no_fault_nothing_is_lost(loop, lab):
    result = trial(loop, lab, "control: ", "ctl")
    assert result.settled and result.verdict.passed, result
    assert result.verdict.acknowledged > 100
    assert result.primary_after == "r1"


def test_a_primary_cut_off_from_its_replicas_loses_what_it_acknowledged_alone(loop, lab):
    # Redis documents this: the isolated primary keeps taking writes, the others elect a new one, and when the
    # cut heals the old primary is made a replica and drops them.
    result = trial(loop, lab, "isolate-primary: 3 cut r1|r2,r3; 15 heal", "iso")
    assert result.settled, result
    assert result.primary_after in ("r2", "r3")
    assert len(result.verdict.lost) > 0
    assert result.lost_window[0] >= 2.0  # nothing from before the cut is lost


def test_a_paused_primary_is_replaced_and_comes_back_as_a_replica(loop, lab):
    result = trial(loop, lab, "pause-primary: 3 pause r1; 13 resume r1", "pause")
    assert result.settled, result
    assert result.primary_after in ("r2", "r3")
