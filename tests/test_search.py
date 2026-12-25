import asyncio
from types import SimpleNamespace

from splitbrain.schedule import parse
from splitbrain.search import Fault, bisect, generate, line, narrow, probes, shrink, smaller

SERVERS = ("r1", "r2", "r3")
NODES = (*SERVERS, "c1")


def trial(lost, unreadable=False):
    return SimpleNamespace(verdict=SimpleNamespace(unreadable=unreadable), error=None, lost_since_fork=lost)


def test_probes_divide_the_open_interval_evenly():
    assert probes(1.0, 5.0, 4) == [1.8, 2.6, 3.4, 4.2]


def test_the_interval_narrows_to_the_longest_safe_and_the_shortest_losing_length():
    assert narrow(1.0, 5.0, {1.8: False, 2.6: False, 3.4: True, 4.2: True}) == (2.6, 3.4)
    assert narrow(1.0, 5.0, {1.8: False, 2.6: False}) == (2.6, 5.0)
    assert narrow(1.0, 5.0, {1.8: True}) == (1.0, 1.8)
    # not monotone: a safe length above a losing one does not move the lower end past the loss
    assert narrow(1.0, 5.0, {1.8: False, 2.6: True, 3.4: False}) == (1.8, 2.6)
    assert narrow(1.0, 5.0, {}) == (1.0, 5.0)


def test_bisecting_finds_where_loss_begins_to_the_asked_precision():
    asked = []

    async def run(schedules):
        asked.append([s.name for s in schedules])
        return [trial(5 if s.actions[1].at - s.actions[0].at >= 3.05 else 0) for s in schedules]

    def make(d):
        return parse(f"cut-{d:g}s: 3 cut r1|r2,r3; {3 + d:g} heal", NODES)

    lo, hi, rounds = asyncio.run(bisect(run, make, 1.0, 5.0, n=4, until=0.1))
    assert lo < 3.05 <= hi and hi - lo <= 0.1
    assert len(rounds) == len(asked) == 3 and rounds[0]["lost"] == {"1.8": 0, "2.6": 0, "3.4": 5, "4.2": 5}


def test_a_seed_always_gives_the_same_runnable_schedule():
    for seed in range(200):
        faults = generate(seed, SERVERS)
        assert faults == generate(seed, SERVERS) and 1 <= len(faults) <= 3
        assert len({f.node for f in faults}) == len(
            faults
        )  # one fault for a machine, so none is done inside a stopped one
        assert sum(1 for f in faults if f.kind == "cut") <= 1
        parse(line(f"seed-{seed}", faults, SERVERS), NODES)
    assert len({tuple(generate(seed, SERVERS)) for seed in range(200)}) > 100


def test_a_schedule_is_written_the_way_the_parser_reads_it():
    faults = [Fault("cut", "r1", 3, 4), Fault("pause", "r2", 2.5, 1)]
    assert line("x", faults, SERVERS) == "x: 2.5 pause r2; 3 cut r1|r2,r3; 3.5 resume r2; 7 heal"


def test_smaller_schedules_drop_a_fault_or_halve_its_length():
    faults = [Fault("cut", "r1", 3, 4), Fault("pause", "r2", 2, 1)]
    assert smaller(faults) == [
        [Fault("pause", "r2", 2, 1)],
        [Fault("cut", "r1", 3, 4)],
        [Fault("cut", "r1", 3, 2), Fault("pause", "r2", 2, 1)],
    ]


def test_shrinking_keeps_the_smallest_schedule_that_still_loses_writes():
    # Only a cut of r1 for 3 s or more loses writes here.
    async def run(schedules):
        def cut_for(s):
            at = {a.kind: a.at for a in s.actions if a.kind in ("cut", "heal") and a.node in ("r1", None)}
            return at["heal"] - at["cut"] if len(at) == 2 else 0

        return [trial(9 if cut_for(s) >= 3 else 0) for s in schedules]

    start = [Fault("cut", "r1", 3, 12), Fault("pause", "r2", 2, 8), Fault("crash", "r3", 4, 4)]
    kept, steps = asyncio.run(shrink(run, start, SERVERS, NODES))
    assert kept == [Fault("cut", "r1", 3, 3)]
    assert steps and all(step["lost"] > 0 for step in steps)


def test_the_band_is_where_the_same_length_can_go_either_way():
    # A failover is a race, so near the threshold a longer partition can lose nothing where a shorter one lost writes.
    from splitbrain.search import band

    rounds = [
        {"from": 1.0, "to": 5.0, "lost": {"1.8": 0, "2.6": 0, "3.4": 0, "4.2": 9}},
        {"from": 3.4, "to": 4.2, "lost": {"3.56": 7, "3.72": 0, "3.88": 8, "4.04": 9}},
    ]
    assert band(rounds) == (3.56, 3.72)  # the shortest that lost writes, the longest that lost none
    assert band([{"from": 1.0, "to": 5.0, "lost": {"1.8": 0, "4.2": 0}}]) == (None, 4.2)


def test_a_profile_runs_every_length_the_same_number_of_times_and_mixes_them_in_each_cut():
    from splitbrain.search import profile

    batches = []

    async def run(schedules):
        batches.append([s.name for s in schedules])
        return [trial(7 if s.actions[1].at - s.actions[0].at > 3.5 else 0) for s in schedules]

    def make(d):
        return parse(f"cut-{d:g}s: 3 cut r1|r2,r3; {3 + d:g} heal", NODES)

    found = asyncio.run(profile(run, make, [3.0, 3.25, 3.5, 3.75, 4.0], repeats=4, batch=4))
    assert found == {"3": [0] * 4, "3.25": [0] * 4, "3.5": [0] * 4, "3.75": [7] * 4, "4": [7] * 4}
    assert len(batches) == 5 and all(len(set(names)) == 4 for names in batches)  # no cut is spent on one length


def test_the_lengths_profiled_span_the_band_and_a_margin_on_each_side():
    from splitbrain.search import span

    assert span(3.2, 3.8, 7, margin=0.3) == [2.9, 3.1, 3.3, 3.5, 3.7, 3.9, 4.1]
    assert span(3.4, 3.4, 3, margin=0.2) == [3.2, 3.4, 3.6]


def test_a_cluster_that_never_settled_is_not_taken_for_one_that_lost_nothing():
    # Its final state could not be read, so its count of lost writes is 0 and means nothing.
    from splitbrain.search import profile, usable

    assert usable(trial(0)) and not usable(trial(0, unreadable=True))

    async def run(schedules):
        return [trial(0, unreadable=True) for _ in schedules]

    make = lambda d: parse(f"p: 3 cut r1|r2,r3; {3 + d:g} heal", NODES)  # noqa: E731
    lo, hi, rounds = asyncio.run(bisect(run, make, 1.0, 5.0))
    assert (lo, hi) == (1.0, 5.0) and rounds[0]["lost"] == {}
    assert asyncio.run(profile(run, make, [3.0, 3.5], repeats=2)) == {"3": [], "3.5": []}


def test_the_search_keeps_what_each_fork_did():
    from splitbrain.search import evidence

    events = [
        {"due": 3.0, "at": 3.001, "took": 0.25, "what": "cut r1|r2,r3"},
        {"due": 6.2, "at": 6.2, "took": 0.2, "what": "heal"},
    ]
    one = SimpleNamespace(
        verdict=SimpleNamespace(unreadable=False), error=None, lost_since_fork=7, tag="u003", settled=True,
        schedule="p: 3 cut r1|r2,r3; 6.2 heal", events=events, seconds={"setup": 1.5},
    )  # fmt: skip
    kept = evidence(one)
    assert kept["tag"] == "u003" and kept["lost"] == 7 and kept["settled"] and kept["seconds"] == {"setup": 1.5}
    assert kept["partition"] == 3.149  # from the cut being in place to the heal being in place
    one.verdict.unreadable = True
    assert evidence(one)["lost"] is None
