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
