"""Looking for failures instead of listing them: because a fork is cheap, a question about the cluster can be put
to it many times over.

`bisect` finds the length of a fault at which writes begin to be lost. `generate` makes a fault schedule from a seed,
and `shrink` takes one that lost writes and removes from it whatever the loss does not need."""

from __future__ import annotations

import random
from collections.abc import Awaitable, Callable, Sequence
from dataclasses import dataclass, replace

from .schedule import Schedule, parse

PAIRS = {"cut": "heal", "pause": "resume", "hibernate": "wake", "unplug": "plug", "crash": "restart"}
"""Each fault and what undoes it."""
LENGTHS = (1, 2, 4, 8, 12)

Run = Callable[[Sequence[Schedule]], Awaitable[list]]
"""Runs each schedule against a fork of its own, all from one cut, and answers their trials in the same order."""


@dataclass(frozen=True, slots=True)
class Fault:
    kind: str
    node: str
    start: float
    length: float


def line(name: str, faults: Sequence[Fault], servers: Sequence[str]) -> str:
    """The faults as one schedule line. A cut separates its node from every other server."""
    actions: list[tuple[float, str]] = []
    for fault in faults:
        end = fault.start + fault.length
        if fault.kind == "cut":
            others = ",".join(node for node in servers if node != fault.node)
            actions += [(fault.start, f"cut {fault.node}|{others}"), (end, "heal")]
        else:
            actions += [(fault.start, f"{fault.kind} {fault.node}"), (end, f"{PAIRS[fault.kind]} {fault.node}")]
    actions.sort(key=lambda action: action[0])
    return f"{name}: " + "; ".join(f"{at:g} {what}" for at, what in actions)


def generate(seed: int, servers: Sequence[str], most: int = 3) -> list[Fault]:
    """One to `most` faults, each on a different server, so that none is done inside a machine another has stopped,
    and at most one of them a cut, because a heal mends every cut."""
    rng = random.Random(seed)
    nodes = rng.sample(list(servers), k=rng.randint(1, min(most, len(servers))))
    faults: list[Fault] = []
    for node in nodes:
        kinds = [kind for kind in PAIRS if kind != "cut" or not any(f.kind == "cut" for f in faults)]
        faults.append(Fault(rng.choice(kinds), node, float(rng.randint(2, 8)), float(rng.choice(LENGTHS))))
    return faults


def smaller(faults: Sequence[Fault]) -> list[list[Fault]]:
    """Every schedule one step simpler: first each with one fault left out, then each with one fault half as long."""
    found = [[f for f in faults if f is not out] for out in faults] if len(faults) > 1 else []
    for index, fault in enumerate(faults):
        if fault.length / 2 >= 1:
            found.append([replace(f, length=f.length / 2) if i == index else f for i, f in enumerate(faults)])
    return found


def probes(lo: float, hi: float, n: int) -> list[float]:
    """`n` points that divide the interval between lo and hi evenly, the ends left out."""
    return [round(lo + (hi - lo) * step / (n + 1), 3) for step in range(1, n + 1)]


def narrow(lo: float, hi: float, lost: dict[float, bool]) -> tuple[float, float]:
    """The interval after a round: its upper end is the shortest length that lost writes, its lower end the longest
    one below that which did not."""
    losing = [d for d, was_lost in lost.items() if was_lost]
    hi = min([hi, *losing])
    safe = [d for d, was_lost in lost.items() if not was_lost and d < hi]
    return max([lo, *safe]), hi


def band(rounds: Sequence[dict]) -> tuple[float | None, float | None]:
    """Over every length tried: the shortest that lost writes and the longest that lost none. A failover is a race,
    so the second can be above the first; between them the same partition goes either way."""
    tried = [(float(d), count) for one in rounds for d, count in one["lost"].items()]
    losing = [d for d, count in tried if count > 0]
    safe = [d for d, count in tried if count == 0]
    return (min(losing) if losing else None), (max(safe) if safe else None)


def usable(trial) -> bool:
    """Whether what the trial lost can be counted. A trial that broke has no verdict, and one whose cluster never
    settled could not be read at the end: its count of lost writes is 0 and means nothing."""
    return trial.verdict is not None and not trial.error and not trial.verdict.unreadable


def evidence(trial) -> dict:
    """What a search keeps of one fork: enough to tell a property of the system from one of the harness."""
    done = {event["what"].split()[0]: event["at"] + event["took"] for event in trial.events}
    partition = round(done["heal"] - done["cut"], 3) if "cut" in done and "heal" in done else None
    return {
        "tag": trial.tag,
        "schedule": trial.schedule,
        "lost": trial.lost_since_fork if usable(trial) else None,
        "settled": trial.settled,
        "error": trial.error,
        "partition": partition,
        "events": trial.events,
        "seconds": trial.seconds,
    }


async def bisect(
    run: Run, make: Callable[[float], Schedule], lo: float, hi: float, n: int = 4, until: float = 0.1
) -> tuple[float, float, list[dict]]:
    """Narrows [lo, hi] around the length at which loss begins, `n` forks of one cut to a round. It expects no loss
    at lo and loss at hi, and stops when the interval is no wider than `until` or a round tells it nothing."""
    rounds: list[dict] = []
    while hi - lo > until:
        lengths = probes(lo, hi, n)
        trials = await run([make(d) for d in lengths])
        lost = {d: t.lost_since_fork for d, t in zip(lengths, trials, strict=True) if usable(t)}
        rounds.append({"from": lo, "to": hi, "lost": {f"{d:g}": count for d, count in lost.items()}})
        narrowed = narrow(lo, hi, {d: count > 0 for d, count in lost.items()})
        if narrowed == (lo, hi):
            break
        lo, hi = narrowed
    return lo, hi, rounds


def span(lo: float, hi: float, n: int, margin: float = 0.3) -> list[float]:
    """`n` lengths evenly from `margin` below lo to `margin` above hi, both ends included."""
    first, last = lo - margin, hi + margin
    return [round(first + (last - first) * step / (n - 1), 3) for step in range(n)]


async def profile(
    run: Run, make: Callable[[float], Schedule], lengths: Sequence[float], repeats: int = 8, batch: int = 4
) -> dict[str, list[int]]:
    """What each length lost in each of `repeats` forks. The lengths take turns, so every cut is forked for
    several of them and a slow cut cannot pass for a property of one length."""
    todo = [d for _ in range(repeats) for d in lengths]
    found: dict[str, list[int]] = {f"{d:g}": [] for d in lengths}
    for start in range(0, len(todo), batch):
        group = todo[start : start + batch]
        for d, trial in zip(group, await run([make(d) for d in group]), strict=True):
            if usable(trial):
                found[f"{d:g}"].append(trial.lost_since_fork)
    return found


async def shrink(
    run: Run, faults: Sequence[Fault], servers: Sequence[str], nodes: Sequence[str], batch: int = 4, most: int = 12
) -> tuple[list[Fault], list[dict]]:
    """Takes a schedule that lost writes and keeps making it simpler for as long as a simpler one still loses them.
    Each round forks every one-step-simpler schedule and adopts the first that loses writes."""
    kept, steps = list(faults), []
    for _ in range(most):
        adopted = None
        candidates = smaller(kept)
        for start in range(0, len(candidates), batch):
            group = candidates[start : start + batch]
            trials = await run([parse(line("shrink", candidate, servers), nodes) for candidate in group])
            for candidate, trial in zip(group, trials, strict=True):
                if usable(trial) and trial.lost_since_fork > 0:
                    adopted = candidate
                    steps.append({"schedule": line("shrink", candidate, servers), "lost": trial.lost_since_fork})
                    break
            if adopted is not None:
                break
        if adopted is None:
            break
        kept = adopted
    return kept, steps
