from splitbrain.check import Op, check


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
