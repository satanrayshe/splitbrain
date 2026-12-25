import asyncio

import pytest

from splitbrain.group import Cluster, cut, destroy, forget, fork, keep, stitch
from splitbrain.overlay import Overlay

from fakes import FakePlatform

NODES = ("r1", "r2", "c1")


def a_cluster(platform):
    machines = {name: platform._machine(name) for name in NODES}
    platform.networks.add("net_base")
    return Cluster(tag="base", network="net_base", machines=machines, overlay=Overlay(NODES))


def run(coroutine):
    return asyncio.run(coroutine)


def test_a_cut_holds_every_machine_still_before_it_captures_any_and_lets_all_run_on_after():
    platform = FakePlatform()
    cluster = a_cluster(platform)
    taken = run(cut(platform, cluster, "t0"))
    kinds = platform.kinds()
    assert kinds.index("capture") > max(i for i, k in enumerate(kinds) if k == "pause")
    assert min(i for i, k in enumerate(kinds) if k == "resume") > max(i for i, k in enumerate(kinds) if k == "capture")
    assert kinds.count("pause") == kinds.count("capture") == kinds.count("resume") == 3
    assert set(taken.points) == set(NODES)


def test_a_cut_that_fails_still_lets_every_machine_run_on_and_keeps_no_point():
    platform = FakePlatform()
    cluster = a_cluster(platform)
    platform.fail_on[f"capture {cluster.machines['r2']}"] = RuntimeError("no room")
    with pytest.raises(RuntimeError):
        run(cut(platform, cluster, "t0"))
    assert platform.kinds().count("resume") == 3
    assert platform.points == set()


def test_a_cut_can_be_used_at_once_and_keep_waits_until_it_would_outlive_its_worker():
    platform = FakePlatform()
    taken = run(cut(platform, a_cluster(platform), "t0"))
    assert "ready" not in platform.kinds()
    run(keep(platform, taken))
    assert sorted(call[1] for call in platform.calls if call[0] == "ready") == sorted(taken.points.values())


def test_forgetting_a_cut_removes_its_points():
    platform = FakePlatform()
    taken = run(cut(platform, a_cluster(platform), "t0"))
    run(forget(platform, taken))
    assert platform.points == set()


def test_a_fork_is_one_machine_for_each_point_on_a_network_of_its_own():
    platform = FakePlatform()
    base = a_cluster(platform)
    taken = run(cut(platform, base, "t0"))
    universe = run(fork(platform, taken, "u1"))
    assert universe.network != base.network and universe.network in platform.networks
    assert set(universe.machines) == set(NODES)
    assert set(universe.machines.values()).isdisjoint(base.machines.values())
    started = {call[1]: call[3] for call in platform.calls if call[0] == "from_point"}
    assert started == {point: universe.network for point in taken.points.values()}


def test_a_fork_tells_every_node_where_its_peers_are_now():
    platform = FakePlatform()
    taken = run(cut(platform, a_cluster(platform), "t0"))
    platform.calls.clear()
    universe = run(fork(platform, taken, "u1"))
    for name, machine in universe.machines.items():
        script = platform.scripts(machine)[-1]
        for peer in NODES:
            if peer != name:
                assert f"dst {platform.addresses[universe.machines[peer]]} " in script


def test_a_fork_that_fails_half_way_removes_what_it_made():
    platform = FakePlatform()
    taken = run(cut(platform, a_cluster(platform), "t0"))
    before = (set(platform.machines), set(platform.networks))
    platform.fail_on[f"from_point {taken.points['c1']}"] = RuntimeError("no room")
    with pytest.raises(RuntimeError):
        run(fork(platform, taken, "u1"))
    assert (platform.machines, platform.networks) == before


def test_stitch_with_a_partition_makes_both_sides_forget_each_other():
    platform = FakePlatform()
    cluster = a_cluster(platform)
    run(stitch(platform, cluster, cuts={frozenset({"r1", "r2"})}))
    overlay = cluster.overlay
    assert f"bridge fdb del {overlay.mac('r2')}" in platform.scripts(cluster.machines["r1"])[-1]
    assert f"bridge fdb del {overlay.mac('r1')}" in platform.scripts(cluster.machines["r2"])[-1]
    assert "bridge fdb del" not in platform.scripts(cluster.machines["c1"])[-1]


def test_stitch_skips_a_machine_that_cannot_be_talked_to():
    platform = FakePlatform()
    cluster = a_cluster(platform)
    run(stitch(platform, cluster, cuts=set(), skip={"r2"}))
    assert platform.scripts(cluster.machines["r2"]) == []
    assert len(platform.scripts(cluster.machines["r1"])) == 1


def test_destroy_removes_every_machine_and_the_network_and_goes_on_past_one_that_fails():
    platform = FakePlatform()
    cluster = a_cluster(platform)
    platform.fail_on[f"remove {cluster.machines['r1']}"] = RuntimeError("busy")
    problems = run(destroy(platform, cluster))
    assert platform.machines == {cluster.machines["r1"]}
    assert len(problems) >= 1 and "busy" in problems[0]


def test_a_fork_says_how_long_its_machines_ran_before_they_could_reach_each_other():
    import inspect

    from splitbrain import group

    assert "unstitched" in {f.name for f in __import__("dataclasses").fields(group.Cluster)}
    assert "unstitched" in inspect.getsource(group.fork)
