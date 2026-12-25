from splitbrain.check import check
from splitbrain.lab import Trial
from splitbrain.report import by_schedule


def a_trial(schedule, lost, acknowledged=100, silence=1.0, primary="r1", error=None):
    return Trial(
        schedule=schedule,
        tag="u",
        verdict=None if error else check([], set()),
        settled=not error,
        primary_after=primary,
        lost_window=None,
        silence=silence,
        acknowledged_since_fork=acknowledged,
        lost_since_fork=lost,
        error=error,
    )


def test_repeats_of_a_schedule_are_told_in_one_row_with_their_spread():
    line = "cut-primary: 3 cut r1|r2,r3; 9 heal"
    trials = [
        a_trial(line, 0, silence=1.0),
        a_trial(line, 30, silence=3.0, primary="r2"),
        a_trial(line, 10, silence=2.0, primary="r2"),
    ]
    table = by_schedule(trials)
    assert (
        "| cut-primary | 3 cut r1\\|r2,r3; 9 heal | 3 | 2 of 3 | 10 (0 to 30) | 100 | 2.0 (1.0 to 3.0) | r1 1, r2 2 |"
        in table
    )


def test_schedules_keep_the_order_they_were_run_in_and_broken_runs_are_counted_apart():
    trials = [a_trial("b:", 0), a_trial("a:", 0), a_trial("b:", 0, error="RuntimeError: gone")]
    rows = by_schedule(trials).splitlines()[2:]
    assert rows[0].startswith("| b | none | 1 (1 broken) | 0 of 1 |") and rows[1].startswith("| a | none | 1 |")


def test_the_schedule_table_says_when_writes_were_lost_and_who_had_acknowledged_them():
    from splitbrain.report import by_schedule

    source = by_schedule.__code__.co_consts
    assert any("after the fault was mended" in str(c) for c in source)
    assert any("acknowledged by" in str(c) for c in source)
