"""Says what the trials found: a line as each ends, a table and a count at the end."""

from __future__ import annotations

import statistics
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
        return (
            f"LOST {len(verdict.lost)} of {verdict.acknowledged}"
            f" ({trial.lost_since_fork} of {trial.acknowledged_since_fork} since the fork)"
        )
    if verdict.phantom:
        return f"PHANTOM {len(verdict.phantom)}"
    return f"ok {verdict.acknowledged}"


def _seconds(trial: Trial, name: str, places: int = 2) -> str:
    return f"{trial.seconds[name]:.{places}f}" if name in trial.seconds else ""


def one_line(trial: Trial) -> str:
    setup = trial.seconds.get("setup")
    parts = [f"{trial.tag:5}", f"{_name(trial):32}", f"{_finding(trial):50}"]
    if trial.error:
        parts.append(trial.error[:120])
    else:
        if trial.primary_after:
            parts.append(f"primary {trial.primary_after}")
        if trial.lost_window:
            parts.append(f"lost between {trial.lost_window[0]:.1f} s and {trial.lost_window[1]:.1f} s")
        if setup is not None:
            parts.append(f"setup {setup:.2f} s")
        if trial.silence is not None:
            parts.append(f"silent {trial.silence:.1f} s")
        if "step" in trial.seconds:
            parts.append(f"clock stepped {trial.seconds['step']:.2f} s")
        if trial.seconds.get("thaw", 0) >= 1:
            parts.append(f"waited {trial.seconds['thaw']:.0f} s for TILT")
    return "  ".join(parts)


def markdown(trials: Sequence[Trial]) -> str:
    rows = [
        "| schedule | faults (seconds after the fork) | acknowledged since the fork | lost of those "
        "| lost from before the fork | lost window (s) | longest silence (s) | primary after | fork (s) "
        "| clock step (s) | TILT wait (s) |",
        "|---|---|---:|---:|---:|---|---:|---|---:|---:|---:|",
    ]
    for trial in trials:
        verdict = trial.verdict
        setup = trial.seconds.get("setup")
        setup_text = f"{setup:.2f}" if setup is not None else ""
        if trial.error or verdict is None:
            faults = _faults(trial).replace("|", chr(92) + "|")
            rows.append(f"| {_name(trial)} | {faults} | | broken: {trial.error} | | | | | {setup_text} | | |")
            continue
        lost = "unsettled" if verdict.unreadable else str(trial.lost_since_fork)
        before = "" if verdict.unreadable else str(len(verdict.lost) - trial.lost_since_fork)
        window = f"{trial.lost_window[0]:.1f} to {trial.lost_window[1]:.1f}" if trial.lost_window else ""
        silence = "" if trial.silence is None else f"{trial.silence:.1f}"
        faults = _faults(trial).replace("|", "\\|")
        rows.append(
            f"| {_name(trial)} | {faults} | {trial.acknowledged_since_fork} | {lost} | {before} | {window}"
            f" | {silence} | {trial.primary_after or ''} | {setup_text} | {_seconds(trial, 'step')}"
            f" | {_seconds(trial, 'thaw', 1)} |"
        )
    return "\n".join(rows) + "\n"


def _spread(values: Sequence[float], places: int) -> str:
    if not values:
        return ""
    middle, low, high = statistics.median(values), min(values), max(values)
    return f"{middle:.{places}f} ({low:.{places}f} to {high:.{places}f})"


def by_schedule(trials: Sequence[Trial]) -> str:
    """One row for each schedule over all its runs: how often it lost writes, and the median and range of what it
    lost and of how long the clients went unanswered."""
    rows = [
        "| schedule | faults (seconds after the fork) | runs | runs that lost writes | lost since the fork: median "
        "(range) | acknowledged since the fork (median) | longest silence in s: median (range) | primary after "
        "| of the lost, begun after the fault was mended (median) | lost writes were acknowledged by |",
        "|---|---|---:|---:|---:|---:|---:|---|---:|---|",
    ]
    groups: dict[str, list[Trial]] = {}
    for trial in trials:
        groups.setdefault(trial.schedule, []).append(trial)
    for runs in groups.values():
        good = [t for t in runs if t.verdict is not None and not t.error and not t.verdict.unreadable]
        broken = len(runs) - len(good)
        primaries: dict[str, int] = {}
        for trial in good:
            primaries[trial.primary_after or "none"] = primaries.get(trial.primary_after or "none", 0) + 1
        counted = f"{len(good)}" + (f" ({broken} broken)" if broken else "")
        acknowledged = f"{statistics.median(t.acknowledged_since_fork for t in good):.0f}" if good else ""
        losers = [t for t in good if t.lost_since_fork and t.lost_after_mend is not None]
        after = f"{statistics.median(t.lost_after_mend for t in losers):.0f}" if losers else ""
        servers: dict[str, int] = {}
        for trial in good:
            for node, count in trial.lost_by_server.items():
                servers[node] = servers.get(node, 0) + count
        rows.append(
            f"| {_name(runs[0])} | {_faults(runs[0]).replace('|', chr(92) + '|')} | {counted}"
            f" | {sum(1 for t in good if t.lost_since_fork)} of {len(good)}"
            f" | {_spread([t.lost_since_fork for t in good], 0)} | {acknowledged}"
            f" | {_spread([t.silence for t in good if t.silence is not None], 1)}"
            f" | {', '.join(f'{node} {count}' for node, count in sorted(primaries.items()))}"
            f" | {after} | {', '.join(f'{node} {count}' for node, count in sorted(servers.items()))} |"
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
