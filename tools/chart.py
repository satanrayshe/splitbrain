"""Draws docs/lost-writes.svg from the committed results: writes lost against how long the primary was cut off.

usage: python tools/chart.py results/<run>/default/results.json results/<run>/guarded/results.json docs/lost-writes.svg
"""

from __future__ import annotations

import json
import re
import statistics
import sys
from pathlib import Path

W, H = 760, 400
LEFT, RIGHT, TOP, BOTTOM = 64, 170, 56, 52
SERIES = {"default": ("#257de0", "#338ced"), "guarded": ("#f47230", "#e76624")}  # light, dark
TITLE = "Acknowledged writes lost after the primary is cut off from its replicas"
NAMES = {"default": "Redis defaults", "guarded": "min-replicas-to-write 1"}


def points(path: str) -> dict[int, list[int]]:
    found: dict[int, list[int]] = {}
    for trial in json.loads(Path(path).read_text())["trials"]:
        cut = re.match(r"isolate-primary-(\d+)s:", trial["schedule"])
        if cut and trial.get("verdict") and not trial.get("error"):
            found.setdefault(int(cut.group(1)), []).append(trial["lost_since_fork"])
    return dict(sorted(found.items()))


def step(top: float) -> int:
    for size in (100, 200, 500, 1000, 2000, 5000, 10000):
        if top / size <= 6:
            return size
    return 20000


def draw(series: dict[str, dict[int, list[int]]]) -> str:
    longest = max(d for runs in series.values() for d in runs)
    most = max(max(v) for runs in series.values() for v in runs.values()) or 1
    tick = step(most)
    top = tick * (int(most / tick) + 1)
    runs_each = min(len(v) for runs in series.values() for v in runs.values())

    def x(seconds: float) -> float:
        return LEFT + (W - LEFT - RIGHT) * seconds / longest

    def y(lost: float) -> float:
        return H - BOTTOM - (H - TOP - BOTTOM) * lost / top

    out = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" '
        f'aria-label="Acknowledged writes lost against seconds the primary was cut off">',
        "<style>",
        "text{font:13px system-ui,-apple-system,Segoe UI,sans-serif;fill:#57606a}",
        ".t{font-weight:600;font-size:15px;fill:#1f2328}.n{fill:#1f2328}.g{stroke:#d0d7de;stroke-width:1}",
        ".bg{fill:#ffffff}",
        *(f".s{i}{{stroke:{light};fill:{light}}}" for i, (light, _) in enumerate(SERIES.values())),
        "@media (prefers-color-scheme:dark){text{fill:#9198a1}.t,.n{fill:#f0f6fc}.g{stroke:#3d444d}.bg{fill:#0d1117}",
        *(f".s{i}{{stroke:{dark};fill:{dark}}}" for i, (_, dark) in enumerate(SERIES.values())),
        "}",
        "</style>",
        f'<rect class="bg" width="{W}" height="{H}" rx="6"/>',
        f'<text class="t" x="{LEFT}" y="24">{TITLE}</text>',
        f'<text x="{LEFT}" y="42">Redis 7, Sentinel down-after 3 s, three servers. Median of {runs_each} forked runs; '
        "bars show the lowest and highest run.</text>",
    ]
    for value in range(0, top + 1, tick):
        out.append(f'<line class="g" x1="{LEFT}" x2="{W - RIGHT}" y1="{y(value):.1f}" y2="{y(value):.1f}"/>')
        out.append(f'<text x="{LEFT - 8}" y="{y(value) + 4:.1f}" text-anchor="end">{value:,}</text>')
    for seconds in next(iter(series.values())):
        out.append(f'<text x="{x(seconds):.1f}" y="{H - BOTTOM + 20}" text-anchor="middle">{seconds} s</text>')
    out.append(
        f'<text x="{(LEFT + W - RIGHT) / 2:.1f}" y="{H - 10}" text-anchor="middle">time the primary was cut off</text>'
    )
    ends = []
    for index, (name, runs) in enumerate(series.items()):
        middle = {d: statistics.median(v) for d, v in runs.items()}
        for d, v in runs.items():
            out.append(
                f'<line class="s{index}" stroke-width="2" stroke-linecap="round" x1="{x(d):.1f}" x2="{x(d):.1f}" '
                f'y1="{y(min(v)):.1f}" y2="{y(max(v)):.1f}" opacity="0.45"/>'
            )
        path = " ".join(f"{'M' if i == 0 else 'L'}{x(d):.1f} {y(m):.1f}" for i, (d, m) in enumerate(middle.items()))
        out.append(f'<path class="s{index}" d="{path}" fill="none" style="fill:none" stroke-width="2"/>')
        for d, m in middle.items():
            tip = f"{name}, {d} s: {m:,.0f} lost"
            out.append(f'<circle class="s{index}" cx="{x(d):.1f}" cy="{y(m):.1f}" r="4"><title>{tip}</title></circle>')
        last = list(middle.items())[-1]
        ends.append((y(last[1]), index, name, last[1]))
    ends.sort()
    for place, (at, index, name, value) in enumerate(ends):
        at = max(at, ends[place - 1][0] + 36) if place and at - ends[place - 1][0] < 36 else at
        out.append(f'<circle class="s{index}" cx="{W - RIGHT + 14}" cy="{at - 4:.1f}" r="4"/>')
        out.append(f'<text class="n" x="{W - RIGHT + 24}" y="{at:.1f}">{NAMES.get(name, name)}</text>')
        out.append(f'<text x="{W - RIGHT + 24}" y="{at + 16:.1f}">{value:,.0f} lost at {last[0]} s</text>')
    out.append("</svg>")
    return "\n".join(out) + "\n"


def main(argv: list[str]) -> int:
    *sources, target = argv
    series = {json.loads(Path(p).read_text())["variant"]: points(p) for p in sources}
    Path(target).parent.mkdir(parents=True, exist_ok=True)
    Path(target).write_text(draw(series), encoding="utf-8", newline="\n")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
