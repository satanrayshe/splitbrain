import pytest

from splitbrain.cli import arguments, main


def refused(argv, monkeypatch, capsys):
    monkeypatch.setenv("VIRTAX_API", "127.0.0.1")
    monkeypatch.setenv("VIRTAX_API_KEY", "x")
    with pytest.raises(SystemExit) as stop:
        main(argv)
    assert stop.value.code == 2
    return capsys.readouterr().err


def test_a_schedule_that_cannot_be_run_is_refused_before_anything_is_built(monkeypatch, capsys):
    assert "no node 'r9'" in refused(["run", "--schedule", "x: 1 pause r9"], monkeypatch, capsys)


def test_a_variant_the_target_does_not_have_is_refused(monkeypatch, capsys):
    assert "no variant" in refused(["run", "--variant", "imaginary"], monkeypatch, capsys)


def test_no_universes_at_a_time_is_refused(monkeypatch, capsys):
    assert "at least 1" in refused(["run", "--parallel", "0"], monkeypatch, capsys)


def test_without_a_cluster_to_talk_to_it_says_which_variable_is_missing(monkeypatch, capsys):
    monkeypatch.delenv("VIRTAX_API", raising=False)
    monkeypatch.delenv("VIRTAX_API_KEY", raising=False)
    with pytest.raises(SystemExit):
        main(["run"])
    assert "VIRTAX_API is not set" in capsys.readouterr().err


def test_run_takes_the_memory_of_a_machine():
    assert arguments().parse_args(["run", "--memory-mib", "128"]).memory_mib == 128


def test_too_little_memory_is_refused(monkeypatch, capsys):
    assert "at least 64 MiB" in refused(["run", "--memory-mib", "16"], monkeypatch, capsys)


@pytest.mark.parametrize(
    "argv",
    [["bench", "--cold", "0"], ["bench", "--universes", "0"], ["run", "--cold", "-1"], ["run", "--warm", "-1"]],
)
def test_counts_that_would_break_a_run_after_minutes_of_work_are_refused_at_once(argv, monkeypatch, capsys):
    assert "at least" in refused(argv, monkeypatch, capsys)


def test_a_cleanup_that_fails_is_reported_and_does_not_lose_the_results():
    import asyncio

    from splitbrain.cli import clean_up

    class Stuck:
        async def sweep(self):
            raise TimeoutError("sweep() did not answer in 600 s")

        async def leftovers(self):
            return {"machines": ["m1"]}

    removed, left = asyncio.run(clean_up(Stuck()))
    assert removed == {"failed": ["sweep() did not answer in 600 s"]}
    assert left == {"machines": ["m1"]}


def test_a_search_that_cannot_narrow_anything_is_refused(monkeypatch, capsys):
    assert "--lo is above 0 and below --hi" in refused(["search", "--lo", "5", "--hi", "2"], monkeypatch, capsys)


def test_a_run_that_dies_between_trials_keeps_the_trials_it_finished(monkeypatch, tmp_path):
    import asyncio
    import json
    from contextlib import asynccontextmanager

    import pytest

    from splitbrain import cli
    from splitbrain.schedule import parse
    from splitbrain.suite import _broken
    from splitbrain.targets.redis_sentinel import RedisSentinel

    from fakes import FakePlatform

    @asynccontextmanager
    async def cluster_of(run):
        yield FakePlatform()

    async def nothing(*a, **kw):
        return None

    async def build(platform, target, golden, tag, warm):
        return type("Base", (), {"machines": dict.fromkeys(target.nodes, "m")})()

    async def run_forked(platform, target, base, schedules, progress=None, **kw):
        progress(_broken(schedules[0], "u000", RuntimeError("one trial's own trouble"), 1.0))
        raise TimeoutError("the base did not answer")

    for name, fake in (("cluster_of", cluster_of), ("bake", nothing), ("build", build), ("run_forked", run_forked)):
        monkeypatch.setattr(cli, name, fake)
    monkeypatch.setenv("VIRTAX_API", "x")
    monkeypatch.setenv("VIRTAX_API_KEY", "x")
    args = cli.arguments().parse_args(["run", "--out", str(tmp_path), "--schedule", "control:"])
    assert parse("control:", RedisSentinel.nodes)
    with pytest.raises(TimeoutError):
        asyncio.run(cli.run(args))
    kept = json.loads((tmp_path / "results.json").read_text())
    assert [t["tag"] for t in kept["trials"]] == ["u000"]


def test_a_clock_of_the_base_that_cannot_be_read_does_not_end_the_suite():
    # What is read off the base around a cut is a record; the trials do not depend on it.
    import asyncio

    from test_suite import setup

    from splitbrain.platform import Ran
    from splitbrain.schedule import parse
    from splitbrain.suite import run_forked

    platform, target, base, clock = setup()
    real, asked = platform.sh, []

    async def sh(machine, script, timeout=30.0):
        if "time.time()" in script and machine in base.machines.values():
            asked.append(machine)
            if len(asked) > 2 * len(base.machines):  # the reads before the cut are answered; the ones after are not
                return Ran(code=1, output="exec: the machine did not answer")
        return await real(machine, script, timeout)

    platform.sh = sh
    notes: dict = {}
    schedules = [parse("control:", target.nodes)]
    trials = asyncio.run(run_forked(platform, target, base, schedules, notes=notes, now=clock.now, sleep=clock.sleep))
    assert len(trials) == 1 and not trials[0].error


def test_a_run_with_a_cluster_that_never_settled_does_not_exit_clean(tmp_path):
    from types import SimpleNamespace

    from splitbrain import cli
    from splitbrain.check import check
    from splitbrain.lab import Trial
    from splitbrain.targets import RedisSentinel

    unsettled = Trial(
        schedule="control:", tag="u000", verdict=check([], None), settled=False, primary_after=None, lost_window=None
    )
    unsettled.seconds["setup"] = 1.0
    args = SimpleNamespace(parallel=1, repeats=1)
    nothing = {"machines": [], "points": [], "disks": [], "networks": []}
    code = cli.report(args, "r", RedisSentinel(), [], tmp_path, [unsettled], [], {"failed": []}, nothing)
    assert code == 2


def test_a_search_writes_down_every_fork_it_made_and_the_cut_it_came_from(monkeypatch, tmp_path):
    import asyncio
    import json
    from contextlib import asynccontextmanager
    from types import SimpleNamespace

    from splitbrain import cli

    from fakes import FakePlatform

    @asynccontextmanager
    async def cluster_of(run):
        platform = FakePlatform()
        platform.sweep = lambda: nothing()
        platform.leftovers = lambda: nothing()
        yield platform

    async def nothing(*a, **kw):
        return {}

    async def build(platform, target, golden, tag, warm):
        return type("Base", (), {"machines": dict.fromkeys(target.nodes, "m")})()

    made = []

    async def run_forked(platform, target, base, schedules, progress=None, notes=None, **kw):
        notes["base_tilt_waits"] = []
        trials = []
        for schedule in schedules:
            length = schedule.actions[-1].at - 3 if schedule.actions else 0
            made.append(length)
            trials.append(
                SimpleNamespace(
                    verdict=SimpleNamespace(unreadable=False),
                    error=None,
                    lost_since_fork=9 if length > 3.3 else 0,
                    tag=f"u{len(made):03d}",
                    settled=True,
                    schedule=schedule.line(),
                    events=[],
                    seconds={},
                    lost_by_server={},
                )  # fmt: skip
            )
        return trials

    for name, fake in (("cluster_of", cluster_of), ("bake", nothing), ("build", build), ("run_forked", run_forked)):
        monkeypatch.setattr(cli, name, fake)
    monkeypatch.setattr(cli, "one_line", lambda trial: trial.tag)
    monkeypatch.setenv("VIRTAX_API", "x")
    monkeypatch.setenv("VIRTAX_API_KEY", "x")
    words = ["search", "--out", str(tmp_path), "--times", "1", "--profile", "0", "--seeds", "0", "--shrink", "0"]
    asyncio.run(cli.search(cli.arguments().parse_args(words)))
    kept = json.loads((tmp_path / "search.json").read_text())
    assert len(kept["trials"]) == len(made) > 0
    assert {t["cut"] for t in kept["trials"]} == set(range(len(kept["cuts"])))
    assert kept["thresholds"][0]["safe"] < 3.3 < kept["thresholds"][0]["loses"]
