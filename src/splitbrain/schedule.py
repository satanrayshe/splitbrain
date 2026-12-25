"""What is done to one universe, and when.

A schedule is one line:

    isolate-primary: 3 cut r1|r2,r3; 18 heal

a name, then actions as `SECONDS KIND [NODE[|PEER,PEER]]`. Seconds count from the start of the
trial: when the copy has been forked and is fit to be given a fault.
"""

from __future__ import annotations

import re
from collections.abc import Callable, Sequence
from dataclasses import dataclass

NODE_FAULTS = {
    "pause": "the platform holds the machine still (virtax pause)",
    "resume": "the platform lets a paused machine run on",
    "hibernate": "the platform writes the machine's memory out and stops it (virtax hibernate)",
    "wake": "the platform brings a hibernated machine back",
    "unplug": "the platform takes the machine's net away (virtax unplug)",
    "plug": "the platform gives the machine a net again",
    "crash": "the service inside is killed with SIGKILL",
    "restart": "the service inside is started again",
}
_UNDONE_BY = {"pause": "resume", "hibernate": "wake", "unplug": "plug", "crash": "restart"}
_STATE = {"pause": "paused", "hibernate": "hibernated", "unplug": "unplugged", "crash": "crashed"}
_NAME = re.compile(r"[A-Za-z0-9][A-Za-z0-9._-]*")


@dataclass(frozen=True, slots=True)
class Action:
    at: float
    kind: str
    node: str | None = None
    peers: tuple[str, ...] = ()

    def words(self) -> str:
        at = f"{self.at:g}"
        if self.kind == "heal":
            return f"{at} heal"
        if self.kind == "cut":
            return f"{at} cut {self.node}|{','.join(self.peers)}"
        return f"{at} {self.kind} {self.node}"


@dataclass(frozen=True, slots=True)
class Schedule:
    name: str
    actions: tuple[Action, ...] = ()

    @property
    def length(self) -> float:
        return self.actions[-1].at if self.actions else 0.0

    def line(self) -> str:
        return f"{self.name}: {'; '.join(action.words() for action in self.actions)}".rstrip()

    def left_broken(self) -> dict[str, tuple[str, ...] | bool]:
        """What the schedule leaves undone, so that whoever runs it can undo it before the final read."""
        held: dict[str, list[str]] = {state: [] for state in _STATE.values()}
        cut = False
        for action in self.actions:
            if action.kind == "cut":
                cut = True
            elif action.kind == "heal":
                cut = False
            elif action.kind in _STATE:
                if action.node not in held[_STATE[action.kind]]:
                    held[_STATE[action.kind]].append(action.node)
            else:
                for fault, undo in _UNDONE_BY.items():
                    if action.kind == undo and action.node in held[_STATE[fault]]:
                        held[_STATE[fault]].remove(action.node)
        return {**{state: tuple(nodes) for state, nodes in held.items()}, "cut": cut}


def _action(text: str, nodes: Sequence[str], where: str) -> Action:
    words = text.split()
    if len(words) < 2:
        raise ValueError(f"{where}: '{text}' is not 'SECONDS KIND [NODE]'")
    try:
        at = float(words[0])
    except ValueError:
        raise ValueError(f"{where}: '{words[0]}' is not a number of seconds") from None
    if not at >= 0:
        raise ValueError(f"{where}: {words[0]} is before the start")
    kind, rest = words[1], words[2:]

    if kind == "heal":
        if rest:
            raise ValueError(f"{where}: heal mends every cut and takes no node")
        return Action(at=at, kind="heal")
    if len(rest) != 1:
        raise ValueError(f"{where}: {kind} names one node")

    def known(name: str) -> str:
        if name not in nodes:
            raise ValueError(f"{where}: no node '{name}' (there are {', '.join(nodes)})")
        return name

    if kind == "cut":
        node, bar, others = rest[0].partition("|")
        peers = tuple(known(p) for p in others.split(",") if p)
        if not bar or not peers:
            raise ValueError(f"{where}: cut is written NODE|PEER,PEER")
        if known(node) in peers:
            raise ValueError(f"{where}: {node} cannot be cut from itself")
        return Action(at=at, kind="cut", node=node, peers=peers)
    if kind in NODE_FAULTS:
        return Action(at=at, kind=kind, node=known(rest[0]))
    raise ValueError(f"{where}: no fault '{kind}' (there are cut, heal, {', '.join(NODE_FAULTS)})")


def parse(line: str, nodes: Sequence[str]) -> Schedule:
    name, colon, body = line.partition(":")
    name = name.strip()
    if not colon:
        raise ValueError(f"schedule '{line}' has no name: write NAME: ACTION; ACTION")
    if not _NAME.fullmatch(name):
        raise ValueError(f"schedule name '{name}' must be letters, digits, '.', '_' or '-'")
    actions = [_action(part.strip(), nodes, f"schedule {name}") for part in body.split(";") if part.strip()]
    actions.sort(key=lambda action: action.at)
    stopped: dict[str, str] = {}
    for action in actions:
        if action.kind in ("pause", "hibernate", "unplug"):
            stopped[action.node] = _STATE[action.kind]
        elif action.kind in ("resume", "wake", "plug"):
            stopped.pop(action.node, None)
        elif action.kind in ("crash", "restart") and action.node in stopped:
            raise ValueError(
                f"schedule {name}: '{action.words()}' is done inside {action.node}, which is {stopped[action.node]}"
                " and not running then"
            )
    return Schedule(name=name, actions=tuple(actions))


def sweep(template: str, nodes: Sequence[str], **values: Sequence[float] | Callable[[float], float]) -> list[Schedule]:
    """One schedule for each value of the one swept name; the other names are worked out from it.

    sweep("pause-{d}s: 3 pause r1; {end} resume r1", nodes, d=[2, 10], end=lambda d: 3 + d)
    """
    swept = {name: given for name, given in values.items() if not callable(given)}
    if len(swept) != 1:
        raise ValueError("a sweep varies exactly one name")
    ((name, points),) = swept.items()
    made = []
    for point in points:
        filled = {name: point} | {other: fn(point) for other, fn in values.items() if callable(fn)}
        made.append(parse(template.format(**filled), nodes))
    return made
