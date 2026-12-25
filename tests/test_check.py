from splitbrain.check import Op, check, longest_silence


def op(value, outcome, start=0.0, end=0.1):
    return Op(value=value, outcome=outcome, start=start, end=end)


def test_an_acknowledged_write_missing_from_the_final_read_is_lost():
    verdict = check([op(1, "ok"), op(2, "ok")], final={1})
    assert verdict.lost == (2,)
    assert not verdict.passed


def test_every_acknowledged_write_present_passes():
    verdict = check([op(1, "ok"), op(2, "ok")], final={1, 2})
    assert verdict.lost == ()
    assert verdict.passed


def test_a_refused_write_that_is_absent_is_not_a_loss():
    verdict = check([op(1, "ok"), op(2, "fail")], final={1})
    assert verdict.lost == ()
    assert verdict.passed


def test_a_write_with_no_answer_may_be_present_or_absent():
    present = check([op(1, "unknown")], final={1})
    absent = check([op(1, "unknown")], final=set())
    assert present.passed and absent.passed
    assert present.recovered == (1,)
    assert absent.recovered == ()


def test_a_refused_write_that_shows_up_is_reported_but_is_not_a_loss():
    verdict = check([op(1, "fail")], final={1})
    assert verdict.surfaced == (1,)
    assert verdict.lost == ()


def test_a_value_nobody_wrote_is_a_phantom_and_fails():
    verdict = check([op(1, "ok")], final={1, 99})
    assert verdict.phantom == (99,)
    assert not verdict.passed


def test_a_value_retried_until_acknowledged_counts_as_acknowledged():
    verdict = check([op(1, "unknown"), op(1, "ok")], final=set())
    assert verdict.lost == (1,)


def test_counts_and_the_window_of_loss():
    ops = [op(1, "ok", 0.0, 0.1), op(2, "ok", 5.0, 5.1), op(3, "ok", 9.0, 9.2), op(4, "fail", 10.0, 10.1)]
    verdict = check(ops, final={1})
    assert (verdict.attempted, verdict.acknowledged, verdict.refused, verdict.unanswered) == (4, 3, 1, 0)
    assert verdict.lost_window == (5.0, 9.2)


def test_no_loss_has_no_window():
    assert check([op(1, "ok")], final={1}).lost_window is None


def test_an_unreadable_final_state_cannot_pass():
    verdict = check([op(1, "ok")], final=None)
    assert not verdict.passed
    assert verdict.unreadable


def acked(value, end):
    return Op(value=value, outcome="ok", start=end - 0.1, end=end)


def test_with_nothing_written_there_is_no_silence():
    assert longest_silence([], since=0.0) == 0.0


def test_silence_is_the_longest_time_no_write_was_acknowledged():
    ops = [acked(1, 1.0), acked(2, 2.0), acked(3, 9.5), acked(4, 10.0)]
    assert longest_silence(ops, since=0.0) == 7.5


def test_writes_that_were_refused_or_unanswered_do_not_break_a_silence():
    ops = [acked(1, 1.0), Op(2, "unknown", 1.0, 4.0), Op(3, "fail", 4.0, 6.0), acked(4, 8.0)]
    assert longest_silence(ops, since=0.0) == 7.0


def test_a_silence_can_run_to_the_end_of_the_log():
    ops = [acked(1, 1.0), Op(2, "fail", 1.0, 12.0)]
    assert longest_silence(ops, since=0.0) == 11.0


def test_silence_is_counted_from_the_fork_not_from_the_history_before_it():
    ops = [acked(1, 1.0), acked(2, 50.0), acked(3, 51.0), acked(4, 53.0)]
    assert longest_silence(ops, since=50.0) == 2.0


def test_lost_writes_are_split_by_when_and_by_who_acknowledged_them():
    from splitbrain.check import split_lost

    ops = [
        Op(value=1, outcome="ok", start=10.0, end=10.1, server="10.99.0.1"),  # before the fork: not counted
        Op(value=2, outcome="ok", start=21.0, end=21.1, server="10.99.0.1"),  # lost while the fault was on
        Op(value=3, outcome="ok", start=31.0, end=31.1, server="10.99.0.1"),  # lost after it was mended
        Op(value=4, outcome="ok", start=32.0, end=32.1, server="10.99.0.2"),  # kept
        Op(value=5, outcome="unknown", start=33.0, end=33.1),
    ]
    after, by_server = split_lost(ops, lost={1, 2, 3}, since=20.0, mended=30.0)
    assert after == 1
    assert by_server == {"10.99.0.1": 2}
    assert split_lost(ops, lost={1, 2, 3}, since=20.0, mended=None) == (None, {"10.99.0.1": 2})
