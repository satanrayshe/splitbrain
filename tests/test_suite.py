import asyncio

import pytest

from splitbrain.group import Cluster
from splitbrain.overlay import Overlay
from splitbrain.platform import Ran
from splitbrain.report import markdown, one_line, summary
from splitbrain.schedule import parse
from splitbrain.suite import default_suite, run_forked
from splitbrain.targets import RedisSentinel

from fakes import FakePlatform
from test_lab import HEALTHY, Clock


def setup(members="1\n2\n"):
    platform = FakePlatform()
    target = RedisSentinel()
    platform.outputs = {
        "get-master-addr-by-name": "10.99.0.1\n10.99.0.1\n10.99.0.1\n",
        "info replication": HEALTHY,
        "ops.jsonl": '{"v": 1, "o": "ok", "s": 1.0, "e": 1.1}\n{"v": 2, "o": "ok", "s": 5.0, "e": 5.1}\n',
        "smembers": members,
        "time.time()": "0.0",
    }
    machines = {node: platform._machine(node) for node in target.nodes}
    platform.networks.add("net_base")
    base = Cluster(tag="base", network="net_base", machines=machines, overlay=Overlay(target.nodes))
    return platform, target, base, Clock()


def forked(lines, parallel=2, repeats=1, **kw):
    platform, target, base, clock = setup(**kw)
    schedules = [parse(line, target.nodes) for line in lines]
    trials = asyncio.run(
        run_forked(
            platform, target, base, schedules, parallel=parallel, repeats=repeats, now=clock.now, sleep=clock.sleep
        )
    )
    return platform, trials


def test_every_schedule_gets_a_universe_of_its_own_and_every_universe_is_removed():
    platform, trials = forked(["control:", "p: 1 pause r1; 2 resume r1"])
    assert [t.schedule for t in trials] == ["control:", "p: 1 pause r1; 2 resume r1"]
    assert platform.kinds().count("from_point") == 8
    assert platform.machines == set(base_machines(platform)) and platform.networks == {"net_base"}


def base_machines(platform):
    return [call for call in platform.addresses if "-u" not in call]


def test_every_batch_starts_from_a_cut_of_its_own_taken_just_before_it_and_removed_after():
    platform, trials = forked([f"s{i}:" for i in range(5)], parallel=2)
    kinds = platform.kinds()
    assert kinds.count("capture") == 4 * 4  # the throwaway cut and three batches, four machines each
    assert platform.points == set()
    first_fork = kinds.index("from_point")
    assert kinds[:first_fork].count("capture") == 8  # the second batch's cut is not taken before the first is forked
    assert len(trials) == 5


def test_the_first_cut_of_a_cluster_is_thrown_away():
    # The first capture of a machine writes all of its memory and takes seconds; the ones after it write what
    # changed. A fork of the first would be old enough to step its clock past what Sentinel forgives.
    platform, _ = forked(["control:"])
    kinds = platform.kinds()
    first_fork = kinds.index("from_point")
    assert kinds[:first_fork].count("capture") == 8 and kinds[:first_fork].count("remove_point") == 4
    assert kinds.count("ready") == 4 and "ready" not in kinds[first_fork:]


def test_repeats_run_each_schedule_that_many_times():
    _, trials = forked(["control:"], repeats=3)
    assert len(trials) == 3 and len({t.tag for t in trials}) == 3


def test_a_universe_is_removed_even_when_its_trial_breaks():
    platform, target, base, clock = setup()
    platform.fail_on["hibernate"] = RuntimeError("the worker is gone")
    schedules = [parse("p: 1 hibernate r1", target.nodes), parse("control:", target.nodes)]
    trials = asyncio.run(run_forked(platform, target, base, schedules, parallel=1, now=clock.now, sleep=clock.sleep))
    assert platform.machines == set(base_machines(platform)) and platform.networks == {"net_base"}
    assert trials[0].error and "the worker is gone" in trials[0].error and trials[0].verdict is None
    assert trials[1].error is None and trials[1].verdict.passed


def test_no_more_universes_run_at_once_than_asked():
    platform, target, base, clock = setup()
    alive, most = 0, 0
    real_network, real_remove = platform.network, platform.remove_network

    async def network(name):
        nonlocal alive, most
        alive += 1
        most = max(most, alive)
        return await real_network(name)

    async def remove_network(network_id):
        nonlocal alive
        alive -= 1
        await real_remove(network_id)

    platform.network, platform.remove_network = network, remove_network
    schedules = [parse(f"s{i}:", target.nodes) for i in range(6)]
    asyncio.run(run_forked(platform, target, base, schedules, parallel=2, now=clock.now, sleep=clock.sleep))
    assert most == 2


def test_a_batch_whose_cut_fails_reports_each_of_its_trials_broken_and_the_next_batch_still_runs():
    platform, target, base, clock = setup()
    failed = []

    real_capture = platform.capture

    async def capture(machine, name):
        if "-000-" in name and not failed:
            failed.append(1)
            raise RuntimeError("no room for the point")
        return await real_capture(machine, name)

    platform.capture = capture
    schedules = [parse(f"s{i}:", target.nodes) for i in range(2)]
    trials = asyncio.run(run_forked(platform, target, base, schedules, parallel=1, now=clock.now, sleep=clock.sleep))
    assert "no room for the point" in trials[0].error and trials[1].error is None


def test_the_default_suite_parses_for_its_target_and_has_a_control():
    target = RedisSentinel()
    suite = default_suite(target)
    assert suite[0].name == "control" and suite[0].actions == ()
    assert len({s.name for s in suite}) == len(suite) >= 10
    with pytest.raises(ValueError):
        parse("x: 1 pause r9", target.nodes)


def test_a_line_and_a_table_say_what_was_lost():
    _, trials = forked(["control:", "p: 1 pause r1; 2 resume r1"], members="1\n")
    assert "LOST 1 of 2" in one_line(trials[0])
    table = markdown(trials)
    assert "| control | none | 2 | 1 | 0 | 5.0 to 5.1 | 4.0 | r1 |" in table and "| p | " in table
    assert summary(trials) == {"trials": 2, "passed": 0, "lost_writes": 2, "errors": 0, "unsettled": 0}


def test_a_clean_trial_reads_as_clean():
    _, trials = forked(["control:"])
    assert "ok" in one_line(trials[0]) and "LOST" not in one_line(trials[0])


def test_a_line_tells_losses_from_before_the_fork_apart():
    _, trials = forked(["control:"], members="2\n")  # value 1, written at 1.0 s on the client's clock, is gone
    trials[0].lost_since_fork, trials[0].acknowledged_since_fork = 0, 1
    assert "LOST 1 of 2 (0 of 1 since the fork)" in one_line(trials[0])


def test_a_line_says_when_the_sentinels_had_to_be_waited_for():
    _, trials = forked(["control:"])
    trials[0].seconds["thaw"] = 29.4
    assert "waited 29 s for TILT" in one_line(trials[0])


def test_each_trial_says_how_far_the_fork_stepped_its_clock():
    # What a guest did not live through: the time from the cut to its copy running, added to its clock at once.
    platform, target, base, clock = setup()
    real = platform.sh

    async def sh(machine, script, timeout=30.0):
        if "time.monotonic()" in script:
            return Ran(code=0, output="1000.0" if machine in base.machines.values() else "1001.75")
        return await real(machine, script, timeout)

    platform.sh = sh
    schedules = [parse("control:", target.nodes)]
    trials = asyncio.run(run_forked(platform, target, base, schedules, now=clock.now, sleep=clock.sleep))
    assert trials[0].seconds["step"] == 1.75
    assert "clock stepped 1.75 s" in one_line(trials[0])


def test_the_suite_stalls_the_replicas_before_a_crash_to_see_what_a_stepped_clock_costs():
    suite = {s.name: s for s in default_suite(RedisSentinel())}
    stalled = suite["stall-replicas-3s-crash-primary"]
    kinds = [(a.at, a.kind) for a in stalled.actions]
    assert kinds[:5] == [(3, "pause"), (3, "pause"), (6, "resume"), (6, "resume"), (7, "crash")]
    assert "crash-primary" in suite  # the same crash with no stall before it, to compare


def test_the_step_is_the_largest_any_machine_of_the_universe_saw():
    # Sentinel runs on the servers. A step measured on the client alone hid servers that had stepped further.
    platform, target, base, clock = setup()
    real = platform.sh
    servers = {m for node, m in base.machines.items() if node != target.client}

    async def sh(machine, script, timeout=30.0):
        if "time.monotonic()" in script:
            if machine in base.machines.values():
                return Ran(code=0, output="1000.0")
            node = machine.split("_")[1].split("-")[0]  # the fake names a machine mch_<node>-<tag>_<n>
            return Ran(code=0, output="1000.6" if node == target.client else "1003.1")
        return await real(machine, script, timeout)

    platform.sh = sh
    schedules = [parse("control:", target.nodes)]
    trials = asyncio.run(run_forked(platform, target, base, schedules, now=clock.now, sleep=clock.sleep))
    assert servers and trials[0].seconds["step"] == 3.1
    assert trials[0].steps == {"r1": 3.1, "r2": 3.1, "r3": 3.1, "c1": 0.6}


def test_a_batch_forks_different_schedules_from_one_cut():
    # Repeats of one schedule go to different batches, so universes of one cut differ in their fault.
    platform, trials = forked(["a: 1 pause r1; 2 resume r1", "b: 1 crash r1; 2 restart r1"], parallel=2, repeats=2)
    names = [t.schedule.split(":")[0] for t in sorted(trials, key=lambda t: t.tag)]
    assert names == ["a", "b", "a", "b"]


def test_the_cut_time_is_how_long_the_cluster_stood_still():
    platform, trials = forked(["control:"])
    assert 0 <= trials[0].seconds["cut"] < 1  # the fake platform answers at once; a wait before the cut is not in it


def test_a_universe_that_ran_unstitched_for_longer_than_sentinel_waits_is_not_judged():
    # Its machines could not reach each other for that long: the sentinels may have acted before any fault.
    from splitbrain import suite

    platform, target, base, clock = setup()
    real = suite.fork

    async def slow_fork(platform, taken, tag):
        cluster = await real(platform, taken, tag)
        cluster.unstitched = 3.5
        return cluster

    suite.fork = slow_fork
    try:
        trials = asyncio.run(
            run_forked(platform, target, base, [parse("control:", target.nodes)], now=clock.now, sleep=clock.sleep)
        )
    finally:
        suite.fork = real
    assert trials[0].verdict is None and "ran unstitched for 3.5 s" in trials[0].error


def test_no_cut_is_taken_while_a_sentinel_of_the_base_is_in_tilt():
    # A cut of a cluster in TILT hands every fork 30 s in which no sentinel acts.
    platform, target, base, clock = setup()
    answers = iter(["sentinel_tilt:1\nsentinel_tilt:0\nsentinel_tilt:0"])
    real = platform.sh

    async def sh(machine, script, timeout=30.0):
        if "info sentinel" in script and machine in base.machines.values():
            platform.calls.append(("asked", machine))
            return Ran(code=0, output=next(answers, "sentinel_tilt:0\n" * 3))
        return await real(machine, script, timeout)

    platform.sh = sh
    notes: dict = {}
    schedules = [parse("control:", target.nodes)]
    asyncio.run(run_forked(platform, target, base, schedules, notes=notes, now=clock.now, sleep=clock.sleep))
    kinds = [call[0] for call in platform.calls]
    second_ask = [i for i, k in enumerate(kinds) if k == "asked"][1]
    forked_from = kinds.index("from_point")  # the cut that is forked is taken after the base has left TILT
    assert kinds[second_ask:forked_from].count("pause") == len(target.nodes)
    assert notes["base_tilt_waits"] and notes["base_tilt_waits"][0] > 0


def test_the_run_keeps_the_stalls_the_base_cluster_saw():
    platform, target, base, clock = setup()
    platform.outputs["/var/log/stalls"] = "100.5 2.4 0.05\n"
    notes: dict = {}
    schedules = [parse("control:", target.nodes)]
    asyncio.run(run_forked(platform, target, base, schedules, notes=notes, now=clock.now, sleep=clock.sleep))
    assert notes["base_stalls"]["r1"] == [(100.5, 2.4, 0.05)]


def test_each_cut_records_how_far_the_base_clocks_are_behind_the_host_before_and_after():
    # A guest whose clocks stand still while it is paused falls behind the host by the length of every pause.
    platform, target, base, clock = setup()
    notes: dict = {}
    schedules = [parse("control:", target.nodes)]
    asyncio.run(run_forked(platform, target, base, schedules, notes=notes, now=clock.now, sleep=clock.sleep))
    (one,) = notes["base_wall_lag"]
    assert set(one) == {"at", "still", "before", "after"} and set(one["before"]) == set(target.nodes) == set(
        one["after"]
    )


def test_the_run_keeps_what_the_sentinels_of_the_base_said_about_tilt():
    platform, target, base, clock = setup()
    platform.outputs["sentinel.log"] = "1:X 25 Dec 2026 16:55:40.645 # +tilt #tilt mode entered\n1:X +sdown x\n"
    notes: dict = {}
    schedules = [parse("control:", target.nodes)]
    asyncio.run(run_forked(platform, target, base, schedules, notes=notes, now=clock.now, sleep=clock.sleep))
    assert notes["base_said"]["r1"] == ["1:X 25 Dec 2026 16:55:40.645 # +tilt #tilt mode entered"]


def test_a_universe_that_ran_unstitched_too_long_is_thrown_away_and_forked_once_more():
    from splitbrain import suite

    platform, target, base, clock = setup()
    real, made = suite.fork, []

    async def fork(platform, taken, tag):
        cluster = await real(platform, taken, tag)
        made.append(cluster)
        cluster.unstitched = 3.5 if len(made) == 1 else 0.4
        return cluster

    suite.fork = fork
    try:
        trials = asyncio.run(
            run_forked(platform, target, base, [parse("control:", target.nodes)], now=clock.now, sleep=clock.sleep)
        )
    finally:
        suite.fork = real
    assert len(made) == 2 and not trials[0].error
    assert trials[0].seconds["reforked"] == 1 and trials[0].seconds["unstitched"] == 0.4
    assert set(made[0].machines.values()).isdisjoint(platform.machines)  # the first universe was removed
