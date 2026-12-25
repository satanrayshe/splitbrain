import asyncio

import pytest

from splitbrain.group import Cluster
from splitbrain.lab import run_trial, settle, thaw
from splitbrain.overlay import Overlay
from splitbrain.platform import Ran
from splitbrain.schedule import parse
from splitbrain.targets import RedisSentinel

from fakes import FakePlatform

HEALTHY = "role:master\nconnected_slaves:2\nslave0:ip=a,state=online\nslave1:ip=b,state=online\n"


class Clock:
    def __init__(self):
        self.t = 0.0

    def now(self):
        return self.t

    async def sleep(self, seconds):
        self.t += max(seconds, 0.0)


def lab(
    ops='{"v": 1, "o": "ok", "s": 1.0, "e": 1.1}\n{"v": 2, "o": "ok", "s": 5.0, "e": 5.1}\n',
    members="1\n2\n",
    sentinels="10.99.0.1\n10.99.0.1\n10.99.0.1\n",
    info=HEALTHY,
    stalls="",
):
    platform = FakePlatform()
    target = RedisSentinel()
    machines = {name: platform._machine(name) for name in target.nodes}
    cluster = Cluster(tag="u1", network="net_u1", machines=machines, overlay=Overlay(target.nodes))
    platform.outputs = {
        "get-master-addr-by-name": sentinels,
        "info replication": info,
        "ops.jsonl": ops,
        "smembers": members,
        "time.time()": "100.5",
        "cat /var/log/stalls": stalls,
    }
    return platform, target, cluster, Clock()


def trial(line, **kw):
    platform, target, cluster, clock = lab(**kw)
    schedule = parse(line, target.nodes)
    result = asyncio.run(run_trial(platform, cluster, target, schedule, now=clock.now, sleep=clock.sleep))
    return platform, cluster, result


def test_faults_are_applied_in_order_at_their_times():
    platform, cluster, result = trial("x: 3 pause r1; 9 resume r1")
    faults = [call for call in platform.calls if call[0] in ("pause", "resume")]
    assert faults == [("pause", cluster.machines["r1"]), ("resume", cluster.machines["r1"])]
    assert [round(event["at"]) for event in result.events[:2]] == [3, 9]


def test_a_cut_is_made_in_both_nodes_and_a_heal_unmakes_it():
    platform, cluster, _ = trial("x: 1 cut r1|r2,r3; 5 heal")
    mac_r1, mac_r2 = cluster.overlay.mac("r1"), cluster.overlay.mac("r2")
    r1 = platform.scripts(cluster.machines["r1"])
    r2 = platform.scripts(cluster.machines["r2"])
    assert any(f"bridge fdb del {mac_r2}" in s for s in r1) and any(f"bridge fdb del {mac_r1}" in s for s in r2)
    assert f"bridge fdb replace {mac_r2}" in [s for s in r1 if "bridge fdb" in s][-1]
    assert cluster.cuts == set()


def test_a_paused_node_is_not_talked_to_until_it_runs_again():
    platform, cluster, _ = trial("x: 1 pause r1; 2 cut r2|r3; 8 resume r1; 9 heal")
    r1 = cluster.machines["r1"]
    between = platform.calls[platform.calls.index(("pause", r1)) : platform.calls.index(("resume", r1))]
    assert not [call for call in between if call[0] == "sh" and call[1] == r1]


def test_what_the_schedule_leaves_broken_is_mended_before_the_final_read():
    platform, cluster, _ = trial("x: 1 crash r1; 2 pause r1; 3 hibernate r2; 4 unplug r3; 5 cut r1|r2")
    kinds = platform.kinds()
    final_read = max(i for i, call in enumerate(platform.calls) if call[0] == "sh" and "smembers" in call[2])
    for mend in ("resume", "wake", "plug"):
        assert mend in kinds and kinds.index(mend) < final_read
    assert any("redis-server --daemonize" in s for s in platform.scripts(cluster.machines["r1"]))
    assert cluster.cuts == set() and cluster.dark == set()


def test_the_verdict_counts_what_was_acknowledged_and_is_gone():
    _, _, result = trial("control:", members="1\n")
    assert result.verdict.lost == (2,) and not result.verdict.passed
    assert result.primary_after == "r1"


def test_the_final_read_comes_from_the_primary_the_sentinels_agree_on():
    platform, _, _ = trial("control:")
    assert [s for s in platform.scripts() if "smembers" in s][-1].startswith("redis-cli -h 10.99.0.1 ")


def test_the_writers_are_stopped_before_the_final_read():
    platform, _, _ = trial("control:")
    scripts = platform.scripts()
    stop = next(i for i, s in enumerate(scripts) if "splitbrain-stop" in s and "touch" in s)
    assert stop < max(i for i, s in enumerate(scripts) if "smembers" in s)


def test_a_cluster_that_never_agrees_on_a_primary_cannot_pass():
    platform, target, cluster, clock = lab()
    answers = iter(["10.99.0.1\n10.99.0.1\n10.99.0.1\n"] + ["10.99.0.1\n10.99.0.2\n\n"] * 200)
    real = platform.sh

    async def sh(machine, script, timeout=30.0):
        if "get-master-addr-by-name" in script:
            return Ran(code=0, output=next(answers))
        return await real(machine, script, timeout)

    platform.sh = sh
    result = asyncio.run(
        run_trial(platform, cluster, target, parse("control:", target.nodes), now=clock.now, sleep=clock.sleep)
    )
    assert result.settled is False and result.verdict.unreadable and not result.verdict.passed


def test_settle_waits_for_both_replicas_to_be_online():
    platform, target, cluster, clock = lab(info="role:master\nconnected_slaves:1\nslave0:ip=a,state=online\n")
    settled = asyncio.run(settle(platform, cluster, target, timeout=5, now=clock.now, sleep=clock.sleep))
    assert settled.agreed is False and settled.primary == "10.99.0.1" and clock.t >= 5


def test_times_in_the_trial_are_told_from_the_fork():
    _, _, result = trial(
        "control:",
        ops='{"v": 1, "o": "ok", "s": 90.0, "e": 90.1}\n{"v": 2, "o": "ok", "s": 104.5, "e": 104.6}\n',
        members="1\n",
    )
    assert result.lost_window == (4.0, 4.1)


def test_a_trial_does_not_begin_while_a_sentinel_refuses_to_act():
    # A fork from an old point steps the guests' clocks; Sentinel answers a stepped clock with 30 s of TILT.
    platform, target, cluster, clock = lab()
    answers = iter(
        ["sentinel_tilt:1\nsentinel_tilt:0\nsentinel_tilt:0", "sentinel_tilt:0\nsentinel_tilt:0\nsentinel_tilt:0"]
    )
    real = platform.sh

    async def sh(machine, script, timeout=30.0):
        if "info sentinel" in script:
            platform.calls.append(("sh", machine, script))
            from splitbrain.platform import Ran

            return Ran(code=0, output=next(answers))
        return await real(machine, script, timeout)

    platform.sh = sh
    waited = asyncio.run(thaw(platform, cluster, target, now=clock.now, sleep=clock.sleep))
    assert waited > 0 and len([s for s in platform.scripts() if "info sentinel" in s]) == 2


def test_the_trial_says_how_long_it_waited_for_the_sentinels():
    _, _, result = trial("control:")
    assert result.seconds["thaw"] == 0.0


def test_a_trial_counts_what_was_acknowledged_and_lost_since_its_own_fork():
    ops = (
        '{"v": 1, "o": "ok", "s": 90.0, "e": 90.1}\n{"v": 2, "o": "ok", "s": 95.0, "e": 95.1}\n'
        '{"v": 3, "o": "ok", "s": 101.0, "e": 101.1}\n{"v": 4, "o": "ok", "s": 104.5, "e": 104.6}\n'
    )
    _, _, result = trial("control:", ops=ops, members="1\n3\n")
    assert (result.acknowledged_since_fork, result.lost_since_fork) == (2, 1)
    assert len(result.verdict.lost) == 2  # one of them from before the fork


def test_a_trial_says_how_long_the_clients_went_unanswered():
    ops = '{"v": 1, "o": "ok", "s": 100.9, "e": 101.0}\n{"v": 2, "o": "ok", "s": 106.9, "e": 107.0}\n'
    _, _, result = trial("control:", ops=ops, members="1\n2\n")
    assert result.silence == 6.0


def test_a_trial_keeps_what_each_sentinel_said_happened():
    platform, target, cluster, clock = lab()
    platform.outputs["sentinel.log"] = "22:X 25 Dec 2026 14:15:43.488 # +sdown master mymaster 10.99.0.1 6379\n"
    result = asyncio.run(
        run_trial(platform, cluster, target, parse("control:", target.nodes), now=clock.now, sleep=clock.sleep)
    )
    assert result.said["r2"] == ["22:X 25 Dec 2026 14:15:43.488 # +sdown master mymaster 10.99.0.1 6379"]


def test_the_final_read_is_from_the_primary_named_after_the_writers_stopped():
    # A failover that ends while the writers are being stopped must not leave the read on the old primary.
    platform, target, cluster, clock = lab()
    answers = iter(["10.99.0.1\n10.99.0.1\n10.99.0.1\n"] * 2 + ["10.99.0.3\n10.99.0.3\n10.99.0.3\n"] * 50)
    real = platform.sh

    async def sh(machine, script, timeout=30.0):
        if "get-master-addr-by-name" in script:
            platform.calls.append(("sh", machine, script))
            return Ran(code=0, output=next(answers))
        return await real(machine, script, timeout)

    platform.sh = sh
    result = asyncio.run(
        run_trial(platform, cluster, target, parse("control:", target.nodes), now=clock.now, sleep=clock.sleep)
    )
    reads = [s for s in platform.scripts() if "smembers" in s]
    assert "10.99.0.3" in reads[-1] and result.primary_after == "r3"


def test_what_a_universe_wrote_while_its_sentinels_were_waited_for_is_its_own():
    # Since the fork means since the fork: not since the end of a 30 s wait for TILT.
    platform, target, cluster, clock = lab(
        ops='{"v": 1, "o": "ok", "s": 80.0, "e": 80.1}\n{"v": 2, "o": "ok", "s": 104.5, "e": 104.6}\n', members="1\n2\n"
    )
    result = asyncio.run(
        run_trial(
            platform, cluster, target, parse("control:", target.nodes), forked_at=70.0, now=clock.now, sleep=clock.sleep
        )
    )
    assert result.acknowledged_since_fork == 2


def test_a_sentinel_that_does_not_answer_is_not_taken_for_one_that_is_ready():
    platform, target, cluster, clock = lab()
    real = platform.sh

    async def sh(machine, script, timeout=30.0):
        if "info sentinel" in script:
            from splitbrain.platform import Ran

            return Ran(code=0, output="sentinel_tilt:0\nsentinel_tilt:0")  # two of three answered
        return await real(machine, script, timeout)

    platform.sh = sh
    with pytest.raises(RuntimeError, match="did not answer"):
        asyncio.run(thaw(platform, cluster, target, now=clock.now, sleep=clock.sleep))


def test_a_trial_keeps_what_each_server_saw_its_clocks_do():
    # A paused machine's wall clock is set right when it runs again; its monotonic clock is what the watcher compares.
    _, _, result = trial("control:", stalls="1766681740.6 3.012 0.051\n")
    assert result.stalls["r2"] == [(1766681740.6, 3.012, 0.051)]
    assert result.to_json()["stalls"]["r1"] == [(1766681740.6, 3.012, 0.051)]


def heard_after(platform, cluster, answers):
    """Makes the sentinels' answers about when they last heard from each other come from `answers`, in turn."""
    real, asked = platform.sh, []
    answers = iter(answers)
    fresh = "100\n" * 15

    async def sh(machine, script, timeout=30.0):
        if "last-ok-ping-reply" in script:
            asked.append(len(platform.calls))
            return Ran(code=0, output=next(answers, fresh))
        return await real(machine, script, timeout)

    platform.sh = sh
    return asked


def test_a_trial_does_not_begin_until_every_sentinel_has_just_heard_from_every_peer():
    # A fork runs for a second or two before its overlay is re-pointed. A partition laid on top of that silence
    # would be longer, to the sentinels, than the schedule says.
    platform, target, cluster, clock = lab()
    stale = "100\n" * 14 + "2600\n"
    asked = heard_after(platform, cluster, [stale, stale])
    schedule = parse("x: 1 pause r1; 2 resume r1", target.nodes)
    result = asyncio.run(run_trial(platform, cluster, target, schedule, now=clock.now, sleep=clock.sleep))
    assert len(asked) == 3 and platform.kinds().index("pause") > asked[-1]
    assert result.seconds["heard"] >= 2


def test_a_sentinel_that_never_hears_from_a_peer_ends_the_trial_with_the_reason():
    platform, target, cluster, clock = lab()
    heard_after(platform, cluster, ["100\n" * 14 + "9000\n"] * 100)
    schedule = parse("control:", target.nodes)
    with pytest.raises(RuntimeError, match="had not heard from a peer for 9.0 s"):
        asyncio.run(run_trial(platform, cluster, target, schedule, now=clock.now, sleep=clock.sleep))


def test_a_sentinel_that_does_not_say_whom_it_hears_is_not_taken_for_one_that_hears_all():
    platform, target, cluster, clock = lab()
    heard_after(platform, cluster, ["100\n" * 10] * 100)
    schedule = parse("control:", target.nodes)
    with pytest.raises(RuntimeError, match="10 of 15"):
        asyncio.run(run_trial(platform, cluster, target, schedule, now=clock.now, sleep=clock.sleep))


def test_a_copy_whose_primary_is_not_the_server_the_schedules_name_is_not_given_a_fault():
    # "isolate the primary" names r1. In a copy of a cluster that has failed over, it would isolate a replica.
    platform, target, cluster, clock = lab(sentinels="10.99.0.2\n10.99.0.2\n10.99.0.2\n")
    schedule = parse("isolate: 3 cut r1|r2,r3; 5 heal", target.nodes)
    with pytest.raises(RuntimeError, match="names 10.99.0.2 as primary, and the schedules mean r1"):
        asyncio.run(run_trial(platform, cluster, target, schedule, now=clock.now, sleep=clock.sleep))
    assert not [script for script in platform.scripts() if "bridge fdb" in script]  # no cut was made
