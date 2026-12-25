"""Judges one universe: what the clients were told against what the system holds at the end.

The workload adds unique integers to a set. A write that was acknowledged and is not in the final read is lost.
A write that got no answer may be there or not. A value nobody wrote is a phantom.
"""

from __future__ import annotations

from collections.abc import Iterable
from dataclasses import dataclass
from typing import Literal

Outcome = Literal["ok", "fail", "unknown"]


@dataclass(frozen=True, slots=True)
class Op:
    """One write as its client saw it. Times are seconds on the client's clock."""

    value: int
    outcome: Outcome
    start: float
    end: float
    server: str = ""
    """The address of the server that answered, when the client knew it."""


@dataclass(frozen=True, slots=True)
class Verdict:
    attempted: int
    acknowledged: int
    refused: int
    unanswered: int
    lost: tuple[int, ...]
    """Acknowledged, and not in the final read."""
    recovered: tuple[int, ...]
    """Never answered, and in the final read."""
    surfaced: tuple[int, ...]
    """Refused, and in the final read all the same."""
    phantom: tuple[int, ...]
    """In the final read, and never written."""
    lost_window: tuple[float, float] | None
    """From the start of the first lost write to the end of the last."""
    unreadable: bool
    """The final state could not be read, so nothing can be said."""

    @property
    def passed(self) -> bool:
        return not (self.lost or self.phantom or self.unreadable)


def check(ops: Iterable[Op], final: Iterable[int] | None) -> Verdict:
    """A value's strongest outcome decides it: acknowledged once is acknowledged, whatever its other tries said."""
    rank = {"fail": 0, "unknown": 1, "ok": 2}
    best: dict[int, Op] = {}
    for op in ops:
        held = best.get(op.value)
        if held is None or rank[op.outcome] > rank[held.outcome]:
            best[op.value] = op
    by = {"ok": [], "fail": [], "unknown": []}
    for value, op in best.items():
        by[op.outcome].append(value)

    unreadable = final is None
    there = set() if final is None else set(final)
    lost = tuple(sorted(v for v in by["ok"] if v not in there)) if not unreadable else ()
    window = (min(best[v].start for v in lost), max(best[v].end for v in lost)) if lost else None
    return Verdict(
        attempted=len(best),
        acknowledged=len(by["ok"]),
        refused=len(by["fail"]),
        unanswered=len(by["unknown"]),
        lost=lost,
        recovered=tuple(sorted(v for v in by["unknown"] if v in there)),
        surfaced=tuple(sorted(v for v in by["fail"] if v in there)),
        phantom=tuple(sorted(there - best.keys())),
        lost_window=window,
        unreadable=unreadable,
    )


def longest_silence(ops: Iterable[Op], since: float) -> float:
    """The longest time from `since` on in which no write was acknowledged: how long the clients saw the system
    as down. It is counted to the end of the log, so a system that never comes back is silent to the end."""
    ops = [op for op in ops if op.end >= since]
    if not ops:
        return 0.0
    answered = sorted(op.end for op in ops if op.outcome == "ok")
    marks = [since, *answered, max(op.end for op in ops)]
    return round(max(later - earlier for earlier, later in zip(marks, marks[1:], strict=False)), 3)


def split_lost(ops: list[Op], lost: set[int], since: float, mended: float | None) -> tuple[int | None, dict[str, int]]:
    """Of the acknowledged writes begun at or after `since` that were lost: how many were begun after the last fault
    was mended (None when the schedule mends nothing), and how many each server had acknowledged."""
    mine = [op for op in ops if op.outcome == "ok" and op.start >= since and op.value in lost]
    by_server: dict[str, int] = {}
    for op in mine:
        if op.server:
            by_server[op.server] = by_server.get(op.server, 0) + 1
    after = None if mended is None else sum(1 for op in mine if op.start >= mended)
    return after, by_server
