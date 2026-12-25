"""splitbrain on the command line.

splitbrain run     build one cluster, cut it, run every schedule against a fork of its own, report
splitbrain bench   measure a fork against a cold build, and what a universe costs in memory
splitbrain clean   remove what earlier runs left on the cluster
"""

from __future__ import annotations

import argparse
import asyncio
import json
import os
import platform as host
import statistics
import sys
import time
from contextlib import asynccontextmanager
from pathlib import Path
from typing import Self

from . import __version__
from .group import cut, destroy, fork
from .lab import bake, build
from .platform import VirtaxPlatform
from .report import by_schedule, markdown, one_line, summary
from .schedule import Schedule, parse
from .search import band, bisect, evidence, generate, profile, shrink, span, usable
from .search import line as schedule_line
from .suite import default_suite, run_cold, run_forked
from .targets import TARGETS


def say(text: str = "") -> None:
    print(text, flush=True)


class timed:
    """Prints how long a stage took, and keeps it."""

    def __init__(self, name: str, into: dict[str, float]) -> None:
        self.name, self.into = name, into

    def __enter__(self) -> Self:
        self.began = time.perf_counter()
        return self

    def __exit__(self, kind, *_) -> None:
        took = time.perf_counter() - self.began
        self.into[self.name] = round(took, 3)
        say(f"[{took:8.3f} s] {self.name}{' FAILED' if kind else ''}")


@asynccontextmanager
async def cluster_of(run: str):
    import virtax

    async with virtax.AsyncClient() as client:
        yield VirtaxPlatform(client, run)


def facts() -> dict:
    found = {
        "splitbrain": __version__,
        "kernel": host.release(),
        "machine": host.machine(),
        "processors": os.cpu_count(),
    }
    try:
        from importlib.metadata import version

        found["virtax_sdk"] = version("virtax")
    except Exception:  # noqa: BLE001
        pass
    try:
        with open("/proc/meminfo") as meminfo:
            found["memory_gib"] = round(int(meminfo.readline().split()[1]) / 1048576, 1)
        with open("/proc/cpuinfo") as cpuinfo:
            found["cpu"] = next(
                (line.split(":", 1)[1].strip() for line in cpuinfo if line.startswith("model name")), None
            )
    except OSError:
        pass
    return found


def available_mib() -> float | None:
    """What the host could still give out; only meaningful when this runs on the virtax host itself."""
    try:
        with open("/proc/meminfo") as meminfo:
            for line in meminfo:
                if line.startswith("MemAvailable:"):
                    return int(line.split()[1]) / 1024
    except OSError:
        pass
    return None


def write(out: Path, name: str, text: str) -> None:
    out.mkdir(parents=True, exist_ok=True)
    (out / name).write_text(text, encoding="utf-8", newline="\n")


async def run(args: argparse.Namespace) -> int:
    target = TARGETS[args.target](variant=args.variant, memory_mib=args.memory_mib)
    schedules = [parse(line, target.nodes) for line in args.schedule] if args.schedule else default_suite(target)
    run_id = args.run or time.strftime("%m%d-%H%M%S")
    stages: dict[str, float] = {}
    out = Path(args.out)
    say(
        f"splitbrain {__version__}: {target.name} ({target.variant}), {len(schedules)} schedules x {args.repeats}, "
        f"{args.parallel} universes at a time, run {run_id}"
    )

    base_notes: dict = {}
    seen: list = []
    seen_cold: list = []

    def heard(into: list):
        def progress(trial) -> None:
            into.append(trial)
            say(one_line(trial))

        return progress

    def save(trials, cold, removed, left) -> int:
        return report(args, run_id, target, stages, out, trials, cold, removed, left, base_notes)

    async with cluster_of(run_id) as platform:
        try:
            with timed("bake the golden disk", stages):
                golden = await bake(platform, target, run_id)
            with timed(f"build the base cluster ({', '.join(target.nodes)}) and warm it", stages):
                base = await build(platform, target, golden, "base", warm=args.warm)
            try:
                versions = await platform.sh(base.machines[target.client], target.versions(), timeout=15)
                base_notes["guest"] = versions.output.strip().splitlines()
            except Exception:  # noqa: BLE001, S110 - a record, not something the run depends on
                pass
            say()
            began = time.perf_counter()
            trials = await run_forked(
                platform,
                target,
                base,
                schedules,
                parallel=args.parallel,
                repeats=args.repeats,
                progress=heard(seen),
                notes=base_notes,
            )
            stages["all forked trials"] = round(time.perf_counter() - began, 3)
            cold = []
            if args.cold:
                say(f"\nthe same without points: a new cluster built for each of the first {args.cold} schedules")
                began = time.perf_counter()
                cold = await run_cold(
                    platform,
                    target,
                    golden,
                    schedules[: args.cold],
                    warm=args.warm,
                    progress=heard(seen_cold),
                )
                stages["all cold trials"] = round(time.perf_counter() - began, 3)
            save(trials, cold, None, None)  # before the cleanup: a cleanup that hangs must not cost the results
        except BaseException:
            save(seen, seen_cold, None, None)  # a run that dies keeps the trials it finished
            raise
        finally:
            removed, left = await clean_up(platform)
    return save(trials, cold, removed, left)


async def clean_up(platform) -> tuple[dict, dict | None]:
    """Removes what the run made and says what is left. It reports a failure of its own and does not raise it."""
    try:
        removed = await platform.sweep()
    except Exception as error:  # noqa: BLE001
        removed = {"failed": [str(error)]}
    try:
        left = await platform.leftovers()
    except Exception:  # noqa: BLE001
        left = None
    return removed, left


def report(args, run_id, target, stages, out, trials, cold, removed, left, base=None) -> int:
    """Writes the results. Before the cleanup (removed is None) it only writes; after it, it also says them."""
    counts = summary(trials)
    setups = [t.seconds["setup"] for t in trials if t.verdict is not None]
    cold_setups = [t.seconds["setup"] for t in cold if t.verdict is not None]
    result = {
        "run": run_id,
        "target": target.name,
        "variant": target.variant,
        "host": facts(),
        "stages": stages,
        "parallel": args.parallel,
        "repeats": args.repeats,
        "summary": counts,
        "setup_seconds": {
            "fork_median": statistics.median(setups) if setups else None,
            "fork_max": max(setups, default=None),
            "cold_median": statistics.median(cold_setups) if cold_setups else None,
        },
        "trials": [t.to_json() for t in trials],
        "cold_trials": [t.to_json() for t in cold],
        "base": base or {},
        "removed": removed,
        "left_behind": left,
    }
    write(out, "results.json", json.dumps(result, indent=1) + "\n")
    table = markdown(trials)
    write(
        out,
        "RESULTS.md",
        f"# {target.name} ({target.variant}), run {run_id}\n\n## By schedule\n\n{by_schedule(trials)}"
        f"\n## Every trial\n\n{table}"
        + (f"\n## Cold (a new cluster per schedule)\n\n{markdown(cold)}" if cold else ""),
    )
    if removed is None:
        return 0
    say()
    say(by_schedule(trials) if args.repeats > 1 else table)
    say(
        f"{counts['trials']} trials: {counts['passed']} lost nothing, {counts['lost_writes']} acknowledged writes lost "
        f"in the rest, {counts['errors']} broken, {counts['unsettled']} unsettled"
    )
    if setups:
        say(
            f"a universe took {statistics.median(setups):.2f} s to fork (median of {len(setups)})"
            + (f"; a cold cluster took {statistics.median(cold_setups):.1f} s to build" if cold_setups else "")
        )
    say(f"removed {removed}; results in {out}")
    if left is None or any(left.values()) or removed.get("failed"):
        say(f"LEFT BEHIND: {left if left is not None else 'the cluster did not say'}")
        return 3
    return 2 if counts["errors"] or counts["unsettled"] else 0


async def search(args: argparse.Namespace) -> int:
    """Bisects the partition length at which loss begins, then runs schedules made from seeds and shrinks the ones
    that lost writes."""
    target = TARGETS[args.target](variant=args.variant, memory_mib=args.memory_mib)
    run_id = args.run or time.strftime("s%m%d-%H%M%S")
    out = Path(args.out)
    primary, *others = target.servers
    result: dict = {"run": run_id, "target": target.name, "variant": target.variant, "host": facts()}
    result |= {"down_after_ms": target.down_after_ms, "thresholds": [], "profile": {}, "seeds": [], "shrunk": []}
    result |= {"trials": [], "cuts": []}

    def make(d: float) -> Schedule:
        text = f"isolate-primary-{d:g}s: 3 cut {primary}|{','.join(others)}; {3 + d:g} heal"
        return parse(text, target.nodes)

    async with cluster_of(run_id) as platform:
        try:
            golden = await bake(platform, target, run_id)
            base = await build(platform, target, golden, "base", warm=args.warm)
            try:
                versions = await platform.sh(base.machines[target.client], target.versions(), timeout=15)
                result["guest"] = versions.output.strip().splitlines()
            except Exception:  # noqa: BLE001, S110 - a record, not something the search depends on
                pass

            async def run_batch(schedules):
                show = lambda t: say(one_line(t))  # noqa: E731
                notes: dict = {}
                trials = await run_forked(
                    platform, target, base, schedules, parallel=len(schedules), progress=show, notes=notes
                )
                cut_at = len(result["cuts"])
                result["cuts"].append(
                    {key: notes.get(key) for key in ("base_wall_lag", "base_said", "base_tilt_waits")}
                )
                result["trials"] += [evidence(trial) | {"cut": cut_at} for trial in trials]
                return trials

            for _ in range(args.times):
                lo, hi, rounds = await bisect(run_batch, make, args.lo, args.hi, n=args.parallel, until=args.until)
                first, last = band(rounds)
                found = {"safe": lo, "loses": hi, "shortest_that_lost": first, "longest_that_did_not": last}
                result["thresholds"].append(found | {"rounds": rounds})
                say(f"loss begins between {lo:g} s and {hi:g} s of partition ({len(rounds)} rounds)\n")
                write(out, "search.json", json.dumps(result, indent=1) + "\n")
            firsts = [t["shortest_that_lost"] for t in result["thresholds"] if t["shortest_that_lost"] is not None]
            lasts = [t["longest_that_did_not"] for t in result["thresholds"] if t["longest_that_did_not"] is not None]
            if args.profile and firsts and lasts:
                low = min(firsts)
                lengths = span(low, max(low, *lasts), args.lengths)
                lost = await profile(run_batch, make, lengths, repeats=args.profile, batch=args.parallel)
                result["profile"] = {"lengths": lengths, "lost": lost}
                write(out, "search.json", json.dumps(result, indent=1) + "\n")
            made = [(seed, generate(seed, target.servers)) for seed in range(args.seed, args.seed + args.seeds)]
            losing = []
            for start in range(0, len(made), args.parallel):
                group = made[start : start + args.parallel]
                names = [
                    parse(schedule_line(f"seed-{seed}", faults, target.servers), target.nodes) for seed, faults in group
                ]
                for (seed, faults), trial in zip(group, await run_batch(names), strict=True):
                    lost = trial.lost_since_fork if usable(trial) else None
                    entry = {
                        "seed": seed,
                        "schedule": schedule_line(f"seed-{seed}", faults, target.servers),
                        "lost": lost,
                    }
                    result["seeds"].append(entry | {"error": trial.error, "by": trial.lost_by_server})
                    if lost:
                        losing.append((seed, faults, lost))
                write(out, "search.json", json.dumps(result, indent=1) + "\n")
            for seed, faults, lost in losing[: args.shrink]:
                kept, steps = await shrink(run_batch, faults, target.servers, target.nodes, batch=args.parallel)
                found = {"seed": seed, "from": schedule_line(f"seed-{seed}", faults, target.servers), "lost": lost}
                found |= {"to": schedule_line(f"seed-{seed}-shrunk", kept, target.servers), "steps": steps}
                result["shrunk"].append(found)
                say(f"seed {seed}: {found['from']}\n   shrunk to {found['to']}\n")
                write(out, "search.json", json.dumps(result, indent=1) + "\n")
        finally:
            removed, left = await clean_up(platform)
    result |= {"removed": removed, "left_behind": left}
    write(out, "search.json", json.dumps(result, indent=1) + "\n")
    rows = ["## Where loss begins", ""]
    rows += ["Each run narrows an interval with forks of one cut. A failover is a race, so near the threshold a longer"]
    rows += ["partition can lose nothing where a shorter one lost writes: the last two columns are over every length"]
    rows += ["the run tried.", ""]
    rows += ["| run | narrowed to | rounds | forks | shortest that lost writes | longest that lost none |"]
    rows += ["|---|---|---:|---:|---:|---:|"]

    def length(value: float | None) -> str:
        return "none" if value is None else f"{value:g} s"

    for index, found in enumerate(result["thresholds"]):
        forks = sum(len(one["lost"]) for one in found["rounds"])
        narrowed = f"{found['safe']:g} to {found['loses']:g} s"
        ends = f"{length(found['shortest_that_lost'])} | {length(found['longest_that_did_not'])}"
        rows.append(f"| {index + 1} | {narrowed} | {len(found['rounds'])} | {forks} | {ends} |")

    if result["profile"]:
        rows += ["", "## The edge, length by length", ""]
        rows += [
            "Every length forked the same number of times, the lengths taking turns so each cut serves several.",
            "",
        ]
        rows += ["| partition | forks | lost writes in | lost when it lost (median) |", "|---:|---:|---:|---:|"]
        for d, counts in result["profile"]["lost"].items():
            losing = [count for count in counts if count > 0]
            typical = f"{statistics.median(losing):,.0f}" if losing else ""
            rows.append(f"| {d} s | {len(counts)} | {len(losing)} | {typical} |")

    def cell(text: str) -> str:
        return text.split(": ", 1)[1].replace("|", chr(92) + "|")

    rows += ["", "## Schedules made from seeds", "", "| seed | schedule | lost since the fork |", "|---|---|---:|"]
    for made_one in result["seeds"]:
        lost = "broken" if made_one["lost"] is None else made_one["lost"]
        rows.append(f"| {made_one['seed']} | {cell(made_one['schedule'])} | {lost} |")
    rows += ["", "## Shrunk", ""]
    rows += ["| seed | lost | as generated | smallest that still lost writes | steps |", "|---|---:|---|---|---:|"]
    for one in result["shrunk"]:
        rows.append(
            f"| {one['seed']} | {one['lost']} | {cell(one['from'])} | {cell(one['to'])} | {len(one['steps'])} |"
        )
    text = f"# splitbrain search: {target.name} ({target.variant}), run {run_id}\n\n" + "\n".join(rows) + "\n"
    write(out, "SEARCH.md", text)
    say(text)
    if left is None or any(left.values()) or removed.get("failed"):
        return 3
    return 0


async def bench(args: argparse.Namespace) -> int:
    target = TARGETS[args.target](memory_mib=args.memory_mib)
    run_id = args.run or time.strftime("b%m%d-%H%M%S")
    stages: dict[str, float] = {}
    out = Path(args.out)
    async with cluster_of(run_id) as platform:
        try:
            with timed("bake", stages):
                golden = await bake(platform, target, run_id)
            cold = []
            clusters = []
            for index in range(args.cold):
                began = time.perf_counter()
                clusters.append(await build(platform, target, golden, f"cold{index}", warm=0.0))
                cold.append(round(time.perf_counter() - began, 3))
                say(f"cold build {index}: {cold[-1]:.2f} s")
            for extra in clusters[1:]:
                await destroy(platform, extra)
            base = clusters[0]
            await asyncio.sleep(args.warm)
            with timed("cut", stages):
                taken = await cut(platform, base, f"bench-{run_id}")
            await asyncio.sleep(2)
            before = available_mib()
            forks, universes = [], []
            for index in range(args.universes):
                began = time.perf_counter()
                universes.append(await fork(platform, taken, f"b{index:02d}"))
                forks.append(round(time.perf_counter() - began, 3))
                say(f"fork {index}: {forks[-1]:.3f} s")
            await asyncio.sleep(5)
            after = available_mib()
        finally:
            removed = await platform.sweep()
    per = round((before - after) / args.universes, 1) if before is not None and after is not None else None
    nominal = target.memory_mib * len(target.nodes)
    result = {
        "run": run_id,
        "host": facts(),
        "machines_per_universe": len(target.nodes),
        "cold_build_seconds": cold,
        "fork_seconds": forks,
        "stages": stages,
        "fork_median": statistics.median(forks),
        "cold_median": statistics.median(cold),
        "universes_alive": args.universes,
        "host_memory_per_universe_mib": per,
        "nominal_memory_per_universe_mib": nominal,
        "removed": removed,
    }
    write(out, "bench.json", json.dumps(result, indent=1) + "\n")
    say(
        f"\ncold build: median {result['cold_median']:.2f} s of {len(cold)};"
        f" fork: median {result['fork_median']:.3f} s "
        f"of {len(forks)} (min {min(forks):.3f}, max {max(forks):.3f})"
    )
    if per is not None:
        say(
            f"{args.universes} universes alive took {before - after:.0f} MiB of the host: {per} MiB each, "
            f"against {nominal} MiB of guest memory each"
        )
    return 0


async def clean(args: argparse.Namespace) -> int:
    import virtax

    async with virtax.AsyncClient() as client:
        runs = (
            {args.run}
            if args.run
            else {
                thing.labels["splitbrain"]
                for listing in (client.machine, client.point, client.disk, client.network)
                for thing in await listing.list()
                if "splitbrain" in thing.labels
            }
        )
        for run_id in sorted(runs):
            say(f"run {run_id}: removed {await VirtaxPlatform(client, run_id).sweep()}")
        if not runs:
            say("nothing of splitbrain's is on the cluster")
    return 0


def arguments() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="splitbrain", description=__doc__.split("\n")[0])
    parser.add_argument("--version", action="version", version=__version__)
    commands = parser.add_subparsers(dest="command", required=True)

    def common(sub: argparse.ArgumentParser, out: str) -> None:
        sub.add_argument("--target", choices=sorted(TARGETS), default="redis-sentinel")
        sub.add_argument("--run", help="a name for this run; everything it makes is labelled with it")
        sub.add_argument("--out", default=out, help=f"where the results are written ({out})")
        sub.add_argument("--warm", type=float, default=5.0, help="seconds the client writes before the cut (5)")
        sub.add_argument("--memory-mib", type=int, default=128, help="memory of each machine in MiB (128)")

    r = commands.add_parser("run", help="cut one cluster and run every schedule against a fork of it")
    common(r, "results/latest")
    r.add_argument("--variant", default="default", help="the target's settings: default, guarded or sentinel-defaults")
    r.add_argument(
        "--schedule",
        action="append",
        metavar="LINE",
        help="a schedule such as 'mine: 3 cut r1|r2,r3; 9 heal'; give it once for each (the default suite)",
    )
    r.add_argument("--parallel", type=int, default=4, help="universes alive at once (4)")
    r.add_argument("--repeats", type=int, default=1, help="times each schedule is run (1)")
    r.add_argument(
        "--cold",
        type=int,
        default=0,
        metavar="N",
        help="also run the first N schedules the cold way, a new cluster for each (0)",
    )
    r.set_defaults(go=run)

    b = commands.add_parser("bench", help="time a fork against a cold build and measure a universe's memory")
    common(b, "results/bench")
    b.add_argument("--universes", type=int, default=8, help="forks to make and keep alive together (8)")
    b.add_argument("--cold", type=int, default=3, help="cold builds to time (3)")
    b.set_defaults(go=bench)

    s = commands.add_parser("search", help="bisect where loss begins, then make schedules from seeds and shrink them")
    common(s, "results/search")
    s.add_argument("--variant", default="default", help="the target's settings")
    s.add_argument("--parallel", type=int, default=4, help="forks of one cut to a round (4)")
    s.add_argument("--lo", type=float, default=1.0, help="a partition length in s that loses nothing (1)")
    s.add_argument("--hi", type=float, default=5.0, help="a partition length in s that loses writes (5)")
    s.add_argument("--until", type=float, default=0.1, help="stop when the interval is this narrow, in s (0.1)")
    s.add_argument("--times", type=int, default=3, help="times the bisection is done (3)")
    s.add_argument("--profile", type=int, default=8, help="forks of each length across the edge; 0 for none (8)")
    s.add_argument("--lengths", type=int, default=7, help="lengths across the edge (7)")
    s.add_argument("--seed", type=int, default=1, help="the first seed (1)")
    s.add_argument("--seeds", type=int, default=16, help="schedules to make from seeds (16)")
    s.add_argument("--shrink", type=int, default=3, help="losing schedules to shrink, at most (3)")
    s.set_defaults(go=search)

    c = commands.add_parser("clean", help="remove what earlier runs left on the cluster")
    c.add_argument("--run", help="only this run's leftovers (every run's)")
    c.set_defaults(go=clean)
    return parser


def main(argv: list[str] | None = None) -> int:
    parser = arguments()
    args = parser.parse_args(argv)
    if args.command == "search":
        if args.parallel < 1 or args.times < 0 or args.seeds < 0 or args.shrink < 0 or args.profile < 0:
            parser.error("--parallel is at least 1; --times, --seeds, --shrink and --profile are at least 0")
        if args.lengths < 2:
            parser.error("--lengths is at least 2")
        if not 0 < args.lo < args.hi or args.until <= 0:
            parser.error("--lo is above 0 and below --hi, and --until is above 0")
        try:
            TARGETS[args.target](variant=args.variant, memory_mib=args.memory_mib)
        except ValueError as error:
            parser.error(str(error))
    if args.command in ("run", "bench"):
        if getattr(args, "parallel", 1) < 1 or getattr(args, "repeats", 1) < 1:
            parser.error("--parallel and --repeats are at least 1")
        if args.command == "bench" and (args.cold < 1 or args.universes < 1):
            parser.error("--cold and --universes are at least 1 for bench")
        if args.cold < 0 or args.warm < 0:
            parser.error("--cold and --warm are at least 0")
        try:
            TARGETS[args.target](variant=getattr(args, "variant", "default"), memory_mib=args.memory_mib)
            for line in getattr(args, "schedule", None) or []:
                parse(line, TARGETS[args.target].nodes)
        except ValueError as error:
            parser.error(str(error))
    for name in ("VIRTAX_API", "VIRTAX_API_KEY"):
        if not os.environ.get(name):
            parser.error(f"{name} is not set: it says which virtax cluster to use, as vx reads it")
    return asyncio.run(args.go(args))


if __name__ == "__main__":
    sys.exit(main())
