import pytest

from splitbrain.schedule import Action, parse, sweep

NODES = ("r1", "r2", "r3", "c1")


def test_a_line_names_a_schedule_and_lists_what_happens_when():
    schedule = parse("isolate-primary: 3 cut r1|r2,r3; 18 heal", NODES)
    assert schedule.name == "isolate-primary"
    assert schedule.actions == (
        Action(at=3.0, kind="cut", node="r1", peers=("r2", "r3")),
        Action(at=18.0, kind="heal"),
    )


def test_actions_come_out_in_time_order_whatever_order_they_were_written_in():
    schedule = parse("x: 9 resume r1; 2 pause r1", NODES)
    assert [a.kind for a in schedule.actions] == ["pause", "resume"]


def test_every_platform_fault_parses():
    text = "x: 1 pause r1; 2 resume r1; 3 hibernate r2; 4 wake r2; 5 unplug r3; 6 plug r3; 7 crash r1; 8 restart r1"
    assert [a.kind for a in parse(text, NODES).actions] == [
        "pause",
        "resume",
        "hibernate",
        "wake",
        "unplug",
        "plug",
        "crash",
        "restart",
    ]


def test_a_schedule_with_nothing_in_it_is_the_control():
    assert parse("control:", NODES).actions == ()


@pytest.mark.parametrize(
    "bad",
    [
        "x: 3 cut r9|r2",  # no such node
        "x: 3 cut r1|r1",  # cut from itself
        "x: 3 cut r1",  # cut from nobody
        "x: 3 explode r1",  # no such fault
        "x: -1 pause r1",  # before the start
        "x: soon pause r1",  # not a time
        "x: 3 pause",  # nobody named
        "x: 3 heal r1",  # heal takes no node
        "no colon here",
        ": 3 heal",  # no name
        "a b: 3 heal",  # name with a space
    ],
)
def test_what_cannot_be_run_is_refused_with_the_line_that_is_wrong(bad):
    with pytest.raises(ValueError) as error:
        parse(bad, NODES)
    assert bad.split(":")[0].strip() in str(error.value) or "schedule" in str(error.value)


def test_the_length_of_a_schedule_is_its_last_action():
    assert parse("x: 3 pause r1; 12.5 resume r1", NODES).length == 12.5
    assert parse("control:", NODES).length == 0.0


def test_what_is_still_broken_at_the_end_is_named_so_the_runner_can_undo_it():
    schedule = parse("x: 1 pause r1; 2 hibernate r2; 3 wake r2; 4 unplug r3; 5 cut r1|r2; 6 crash r2", NODES)
    assert schedule.left_broken() == {
        "paused": ("r1",),
        "hibernated": (),
        "unplugged": ("r3",),
        "crashed": ("r2",),
        "cut": True,
    }


def test_a_healed_schedule_leaves_nothing_broken():
    schedule = parse("x: 1 pause r1; 2 resume r1; 5 cut r1|r2; 6 heal", NODES)
    assert schedule.left_broken() == {"paused": (), "hibernated": (), "unplugged": (), "crashed": (), "cut": False}


def test_a_sweep_makes_one_schedule_for_each_value_named_after_it():
    schedules = sweep("pause-{d}s: 3 pause r1; {end} resume r1", NODES, d=[2, 10], end=lambda d: 3 + d)
    assert [s.name for s in schedules] == ["pause-2s", "pause-10s"]
    assert [s.actions[1].at for s in schedules] == [5.0, 13.0]


def test_a_schedule_writes_itself_back_as_the_line_it_was_read_from():
    line = "isolate-primary: 3 cut r1|r2,r3; 18 heal"
    assert parse(line, NODES).line() == line
    assert parse(parse(line, NODES).line(), NODES) == parse(line, NODES)


@pytest.mark.parametrize(
    "bad",
    [
        "x: 1 pause r1; 2 crash r1",  # a command cannot run inside a paused machine
        "x: 1 hibernate r1; 2 restart r1",
        "x: 1 unplug r1; 2 crash r1",
    ],
)
def test_a_fault_made_inside_a_machine_that_is_not_running_is_refused(bad):
    with pytest.raises(ValueError, match="not running"):
        parse(bad, NODES)


def test_a_stopped_machine_may_be_cut_off_once_it_runs_again():
    parse("x: 1 pause r2; 2 resume r2; 3 cut r1|r2,r3; 4 heal; 5 crash r2; 6 restart r2", NODES)
