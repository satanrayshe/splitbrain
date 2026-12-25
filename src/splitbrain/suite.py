"""Runs many schedules, each against a universe of its own."""

from __future__ import annotations

import asyncio
import time
from collections.abc import Awaitable, Callable, Sequence

from .group import Cluster, Cut, cut, destroy, forget, fork, keep
from .lab import Now, Sleep, Trial, build, clock, clock_offsets, run_trial, thaw, wall_lag
from .platform import Boot, Platform
from .schedule import Schedule, parse, sweep
from .targets.redis_sentinel import RedisSentinel, parse_stalls

Progress = Callable[[Trial], None]


def default_suite(target: RedisSentinel) -> list[Schedule]:
    """A control, then each fault against the primary at a few lengths. Every schedule starts 3 s after the fork."""
    nodes = target.nodes
    primary, second, third = target.servers
    others = f"{second},{third}"
    stall = f"3 pause {second}; 3 pause {third}; 6 resume {second}; 6 resume {third}"
    if target.down_after_ms >= 30000:
        # Sentinel as it ships calls a primary down after 30 s, so the faults are longer and there are fewer.
        slow = [
            "control:",
            f"isolate-primary-20s: 3 cut {primary}|{others}; 23 heal",
            f"isolate-primary-45s: 3 cut {primary}|{others}; 48 heal",
            f"pause-primary-45s: 3 pause {primary}; 48 resume {primary}",
            f"crash-primary: 7 crash {primary}; 100 restart {primary}",
            f"stall-replicas-3s-crash-primary: {stall}; 7 crash {primary}; 100 restart {primary}",
        ]
        return [parse(line, nodes) for line in slow]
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
    # The same crash twice. The second time the replicas' machines were stalled for 3 s just before it: their
    # clocks step, and their sentinels trust nothing for 30 s.
    crash = f"7 crash {primary}; 45 restart {primary}"
    suite += [
        parse(f"crash-primary: {crash}", nodes),
        parse(f"stall-replicas-3s-crash-primary: {stall}; {crash}", nodes),
    ]
    return suite


async def _record(reading: Awaitable):
    """A reading kept for the record: one that cannot be taken is left out and ends nothing."""
    try:
        return await reading
    except Exception:  # noqa: BLE001
        return None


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
    notes: dict | None = None,
) -> list[Trial]:
    """Each schedule against a fork of the running base cluster, `parallel` universes at a time.

    Every batch starts from a cut of its own, taken the moment before it is forked: the universes of a batch all
    carry on from the same instant, and their clocks step by the fraction of a second the fork took, not by the
    age of an old point. One cut is taken and thrown away first: a machine's first capture writes all of its
    memory and takes seconds, the later ones write what changed. The base cluster runs on throughout. Universes
    and cuts are always removed."""
    todo = [(schedule, f"u{index:03d}") for index, schedule in enumerate(s for _ in range(repeats) for s in schedules)]
    trials: list[Trial] = []
    notes = {} if notes is None else notes
    notes.update(base_tilt_waits=[], base_steps=[], base_wall_lag=[], base_stalls={}, base_said={})

    async def one(schedule: Schedule, tag: str, taken: Cut, lived: dict[str, float]) -> Trial:
        began = now()
        patience = target.down_after_ms / 1000
        reforked = 0
        try:
            universe = await fork(platform, taken, tag)
            if universe.unstitched >= patience:  # its sentinels may already have acted: it is made once more
                await destroy(platform, universe)
                reforked = 1
                universe = await fork(platform, taken, f"{tag}b")
        except Exception as error:  # noqa: BLE001 - one universe that cannot be made must not end the suite
            trial = _broken(schedule, tag, error, now() - began)
        else:
            setup = now() - began
            try:
                if universe.unstitched >= patience:
                    raise RuntimeError(
                        f"its machines ran unstitched for {universe.unstitched:g} s, and the sentinels call a peer"
                        f" down after {patience:g} s: what they did before the fault cannot be told from the fault"
                    )
                now_ahead = await clock_offsets(platform, universe)
                steps = {node: round(now_ahead[node] - lived[node], 3) for node in now_ahead}
                forked_at = await clock(platform, universe, target)
                trial = await run_trial(platform, universe, target, schedule, forked_at=forked_at, now=now, sleep=sleep)
                trial.seconds["setup"] = round(setup, 3)
                trial.seconds["unstitched"] = universe.unstitched
                trial.seconds["reforked"] = reforked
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
            waited = await thaw(platform, base, target, now=now, sleep=sleep)  # never cut a cluster that is in TILT
            if waited >= 1:
                notes["base_tilt_waits"].append(round(waited, 3))
            lived, behind = await asyncio.gather(clock_offsets(platform, base), _record(wall_lag(platform, base)))
            taken = await cut(platform, base, f"{base.tag}-{start // parallel:03d}")
        except Exception as error:  # noqa: BLE001
            broken = [_broken(schedule, tag, error, now() - began) for schedule, tag in batch]
            for trial in broken:
                if progress:
                    progress(trial)
            trials += broken
            continue
        cut_seconds = taken.still
        cut_at = round(time.time(), 3)  # this host's wall clock, which the guests' are set to
        try:
            after, behind_after, *done = await asyncio.gather(
                _record(clock_offsets(platform, base)),
                _record(wall_lag(platform, base)),
                *(one(schedule, tag, taken, lived) for schedule, tag in batch),
            )
            notes["base_wall_lag"].append({"at": cut_at, "still": taken.still, "before": behind, "after": behind_after})
            if after is not None:
                notes["base_steps"].append({node: round(after[node] - lived[node], 3) for node in after})
        finally:
            await forget(platform, taken)
        for trial in done:
            trial.seconds["cut"] = cut_seconds
        trials += done
    logs = await asyncio.gather(
        *(platform.sh(base.machines[node], target.stalls(), timeout=15) for node in target.servers),
        return_exceptions=True,
    )
    words = await asyncio.gather(
        *(platform.sh(base.machines[node], target.said(), timeout=15) for node in target.servers),
        return_exceptions=True,
    )
    notes["base_said"] = {
        node: [line for line in said.output.splitlines() if "tilt" in line]
        for node, said in zip(target.servers, words, strict=True)
        if not isinstance(said, BaseException)
    }
    notes["base_stalls"] = {
        node: parse_stalls(log.output)
        for node, log in zip(target.servers, logs, strict=True)
        if not isinstance(log, BaseException)
    }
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
