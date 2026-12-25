"""Says what the trials found: a line as each ends, a table and a count at the end."""

from __future__ import annotations

from collections.abc import Sequence

from .lab import Trial


def _name(trial: Trial) -> str:
    return trial.schedule.partition(":")[0]


def _faults(trial: Trial) -> str:
    return trial.schedule.partition(":")[2].strip() or "none"


def _finding(trial: Trial) -> str:
    verdict = trial.verdict
    if trial.error or verdict is None:
        return "BROKEN"
    if verdict.unreadable:
        return "UNSETTLED"
    if verdict.lost:
        return f"LOST {len(verdict.lost)} of {verdict.acknowledged}"
    if verdict.phantom:
        return f"PHANTOM {len(verdict.phantom)}"
    return f"ok {verdict.acknowledged}"


def one_line(trial: Trial) -> str:
    setup = trial.seconds.get("setup")
    parts = [f"{trial.tag:5}", f"{_name(trial):28}", f"{_finding(trial):22}"]
    if trial.error:
        parts.append(trial.error[:120])
    else:
        if trial.primary_after:
            parts.append(f"primary {trial.primary_after}")
        if trial.lost_window:
            parts.append(f"lost between {trial.lost_window[0]:.1f} s and {trial.lost_window[1]:.1f} s")
        if setup is not None:
            parts.append(f"setup {setup:.2f} s")
    return "  ".join(parts)


def markdown(trials: Sequence[Trial]) -> str:
    rows = [
        "| schedule | faults (seconds after the fork) | acknowledged | lost | lost window (s) | no answer "
        "| primary after | setup (s) |",
        "|---|---|---:|---:|---|---:|---|---:|",
    ]
    for trial in trials:
        verdict = trial.verdict
        setup = trial.seconds.get("setup")
        setup_text = f"{setup:.2f}" if setup is not None else ""
        if trial.error or verdict is None:
            rows.append(f"| {_name(trial)} | {_faults(trial)} | | broken: {trial.error} | | | | {setup_text} |")
            continue
        lost = "unsettled" if verdict.unreadable else f"{len(verdict.lost)} of {verdict.acknowledged}"
        window = f"{trial.lost_window[0]:.1f} to {trial.lost_window[1]:.1f}" if trial.lost_window else ""
        rows.append(
            f"| {_name(trial)} | {_faults(trial)} | {verdict.acknowledged} | {lost} | {window} | {verdict.unanswered}"
            f" | {trial.primary_after or ''} | {setup_text} |"
        )
    return "\n".join(rows) + "\n"


def summary(trials: Sequence[Trial]) -> dict[str, int]:
    judged = [t for t in trials if t.verdict is not None]
    return {
        "trials": len(trials),
        "passed": sum(1 for t in judged if t.verdict.passed),
        "lost_writes": sum(len(t.verdict.lost) for t in judged),
        "errors": sum(1 for t in trials if t.verdict is None),
        "unsettled": sum(1 for t in judged if t.verdict.unreadable),
    }
