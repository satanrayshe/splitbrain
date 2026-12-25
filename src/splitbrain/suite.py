"""Runs many schedules, each against a universe of its own."""

from __future__ import annotations

import asyncio
import time
from collections.abc import Callable, Sequence

from .group import Cluster, Cut, cut, destroy, forget, fork, keep
from .lab import Now, Sleep, Trial, build, clock, clock_offsets, run_trial
from .platform import Boot, Platform
from .schedule import Schedule, parse, sweep
from .targets.redis_sentinel import RedisSentinel

Progress = Callable[[Trial], None]


def default_suite(target: RedisSentinel) -> list[Schedule]:
    """A control, then each fault against the primary at a few lengths. Every schedule starts 3 s after the fork."""
    nodes = target.nodes
    primary, second, third = target.servers
    others = f"{second},{third}"
    lines = [
        "control:",
        f"isolate-replica-10s: 3 cut {second}|{primary},{third}; 13 heal",
        f"unplug-primary-10s: 3 unplug {primary}; 13 plug {primary}",
        f"hibernate-primary-10s: 3 hibernate {primary}; 13 wake {primary}",
        f"crash-primary-restart-1s: 3 crash {primary}; 4 restart {primary}",
        f"crash-primary-restart-10s: 3 crash {primary}; 13 restart {primary}",
    ]
    suite = [parse(line, nodes) for line in lines]
    suite += sweep(
        f"isolate-primary-{{d}}s: 3 cut {primary}|{others}; {{end}} heal",
        nodes,
        d=[1, 2, 4, 6, 10, 15],
        end=lambda d: 3 + d,
    )
    suite += sweep(
        f"pause-primary-{{d}}s: 3 pause {primary}; {{end}} resume {primary}", nodes, d=[2, 6, 12], end=lambda d: 3 + d
    )
    # The same crash twice. The second time the replicas' machines were stalled for 3 s just before it, as a host
    # does when it snapshots or moves them: their clocks step, and their sentinels trust nothing for 30 s.
    crash = f"7 crash {primary}; 45 restart {primary}"
    stall = f"3 pause {second}; 3 pause {third}; 6 resume {second}; 6 resume {third}"
    suite += [
        parse(f"crash-primary: {crash}", nodes),
        parse(f"stall-replicas-3s-crash-primary: {stall}; {crash}", nodes),
    ]
    return suite


def _broken(schedule: Schedule, tag: str, error: BaseException, setup: float) -> Trial:
    return Trial(
        schedule=schedule.line(),
        tag=tag,
        verdict=None,
        settled=False,
        primary_after=None,
        lost_window=None,
        seconds={"setup": round(setup, 3)},
        error=f"{type(error).__name__}: {error}",
    )


async def _each(jobs, parallel: int) -> list[Trial]:
    gate = asyncio.Semaphore(parallel)

    async def gated(job):
        async with gate:
            return await job()

    return list(await asyncio.gather(*(gated(job) for job in jobs)))


async def run_forked(
    platform: Platform,
    target: RedisSentinel,
    base: Cluster,
    schedules: Sequence[Schedule],
    parallel: int = 4,
    repeats: int = 1,
    progress: Progress | None = None,
    now: Now = time.monotonic,
    sleep: Sleep = asyncio.sleep,
) -> list[Trial]:
    """Each schedule against a fork of the running base cluster, `parallel` universes at a time.

    Every batch starts from a cut of its own, taken the moment before it is forked: the universes of a batch all
    carry on from the same instant, and their clocks step by the fraction of a second the fork took, not by the
    age of an old point. One cut is taken and thrown away first: a machine's first capture writes all of its
    memory and takes seconds, the later ones write what changed. The base cluster runs on throughout. Universes
    and cuts are always removed."""
    todo = [(schedule, f"u{index:03d}") for index, schedule in enumerate(s for s in schedules for _ in range(repeats))]
    trials: list[Trial] = []

    async def one(schedule: Schedule, tag: str, taken: Cut, lived: dict[str, float]) -> Trial:
        began = now()
        try:
            universe = await fork(platform, taken, tag)
        except Exception as error:  # noqa: BLE001 - one universe that cannot be made must not end the suite
            trial = _broken(schedule, tag, error, now() - began)
        else:
            setup = now() - began
            try:
                now_ahead = await clock_offsets(platform, universe)
                steps = {node: round(now_ahead[node] - lived[node], 3) for node in now_ahead}
                forked_at = await clock(platform, universe, target)
                trial = await run_trial(platform, universe, target, schedule, forked_at=forked_at, now=now, sleep=sleep)
                trial.seconds["setup"] = round(setup, 3)
                trial.steps = steps
                trial.seconds["step"] = max(steps.values())
            except Exception as error:  # noqa: BLE001
                trial = _broken(schedule, tag, error, setup)
            finally:
                await destroy(platform, universe)
        if progress:
            progress(trial)
        return trial

    try:  # see keep: the first capture of a machine is the slow one, so it is spent on a cut nobody forks
        first = await cut(platform, base, f"{base.tag}-first")
        try:
            await keep(platform, first)
        finally:
            await forget(platform, first)
    except Exception:  # noqa: BLE001, S110 - if it cannot be taken, the first batch's own cut says why
        pass
    for start in range(0, len(todo), parallel):
        batch = todo[start : start + parallel]
        began = now()
        try:
            lived = await clock_offsets(platform, base)
            taken = await cut(platform, base, f"{base.tag}-{start // parallel:03d}")
        except Exception as error:  # noqa: BLE001
            broken = [_broken(schedule, tag, error, now() - began) for schedule, tag in batch]
            for trial in broken:
                if progress:
                    progress(trial)
            trials += broken
            continue
        cut_seconds = round(now() - began, 3)
        try:
            done = await asyncio.gather(*(one(schedule, tag, taken, lived) for schedule, tag in batch))
        finally:
            await forget(platform, taken)
        for trial in done:
            trial.seconds["cut"] = cut_seconds
        trials += done
    return trials


async def run_cold(
    platform: Platform,
    target: RedisSentinel,
    golden: Boot,
    schedules: Sequence[Schedule],
    parallel: int = 1,
    warm: float = 5.0,
    progress: Progress | None = None,
    now: Now = time.monotonic,
    sleep: Sleep = asyncio.sleep,
) -> list[Trial]:
    """The same trials the way they are run without points: a new cluster is built for each schedule."""

    def job(schedule: Schedule, tag: str):
        async def run() -> Trial:
            began = now()
            try:
                cluster = await build(platform, target, golden, tag, warm=warm, sleep=sleep)
            except Exception as error:  # noqa: BLE001
                trial = _broken(schedule, tag, error, now() - began)
            else:
                setup = now() - began
                try:
                    trial = await run_trial(platform, cluster, target, schedule, now=now, sleep=sleep)
                    trial.seconds["setup"] = round(setup, 3)
                except Exception as error:  # noqa: BLE001
                    trial = _broken(schedule, tag, error, setup)
                finally:
                    await destroy(platform, cluster)
            if progress:
                progress(trial)
            return trial

        return run

    return await _each([job(schedule, f"c{index:03d}") for index, schedule in enumerate(schedules)], parallel)
