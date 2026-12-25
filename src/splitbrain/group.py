"""A set of machines treated as one thing: captured together, forked together, removed together.

virtax's point is one machine at one instant. A cluster needs every member at the same instant, or the copies
disagree about what was sent and what was received. `cut` holds every member still first, captures them all, and
only then lets them run on: nothing can cross between two members while the points are taken.
"""

from __future__ import annotations

import asyncio
import time
from collections.abc import Collection
from dataclasses import dataclass, field

from .overlay import Overlay
from .platform import Platform

Pair = frozenset  # two node names


@dataclass(slots=True)
class Cluster:
    """Machines on one virtax network, talking to each other over the overlay."""

    tag: str
    network: str
    machines: dict[str, str]
    overlay: Overlay
    cuts: set[Pair] = field(default_factory=set)
    """The pairs that cannot talk now."""
    unstitched: float = 0.0
    """After a fork: seconds from the first machine being confirmed started until every machine knew where its
    peers are. In that time the members could not reach each other."""
    dark: set[str] = field(default_factory=set)
    """Nodes nothing can be run in now: paused, hibernated or unplugged from the network."""


@dataclass(frozen=True, slots=True)
class Cut:
    """Every member of a cluster at one instant."""

    name: str
    nodes: tuple[str, ...]
    points: dict[str, str]
    still: float = 0.0
    """Seconds the cluster stood still: from the first pause asked to the last resume answered."""


async def _all(coroutines) -> list:
    """Runs them together; when any fails, waits for the rest and then raises the first failure."""
    results = await asyncio.gather(*coroutines, return_exceptions=True)
    for result in results:
        if isinstance(result, BaseException):
            raise result
    return results


async def stitch(
    platform: Platform, cluster: Cluster, cuts: Collection[Pair] | None = None, skip: Collection[str] = ()
) -> dict[str, str]:
    """Tells every node where its peers are now and which of them it is cut from. A node in `skip`, or one the
    cluster holds as dark, is not told: nothing can be run in it."""
    if cuts is not None:
        cluster.cuts = set(cuts)
    quiet = set(skip) | cluster.dark
    real = {}
    for name, machine in cluster.machines.items():
        try:
            real[name] = await platform.address(machine)
        except LookupError:
            pass  # unplugged: its peers forget it until it is back

    async def tell(name: str) -> None:
        apart = {peer for pair in cluster.cuts if name in pair for peer in pair if peer != name}
        result = await platform.sh(cluster.machines[name], cluster.overlay.stitch(name, real, cut=apart))
        result.ok(f"stitching {name}")

    await _all(tell(name) for name in cluster.machines if name not in quiet)
    return real


async def cut(platform: Platform, cluster: Cluster, name: str) -> Cut:
    """One point of every member, all of the same instant. The members are let run on whatever happens; if any
    point cannot be taken, the others are removed and the failure is raised.

    The cut can be forked at once on the worker its machines are on. `keep` waits until it is whole in the pool."""
    machines = cluster.machines
    points: dict[str, str] = {}
    failure: BaseException | None = None
    began = time.perf_counter()
    try:
        await _all(platform.pause(machine) for machine in machines.values())
        for node, machine in machines.items():
            points[node] = await platform.capture(machine, f"{name}-{node}")
    except BaseException as error:  # noqa: BLE001 - the members must run on before anything is raised
        failure = error
    finally:
        resumed = await asyncio.gather(*(platform.resume(m) for m in machines.values()), return_exceptions=True)
    if failure is None:
        failure = next((r for r in resumed if isinstance(r, BaseException)), None)
    taken = Cut(name=name, nodes=tuple(machines), points=points, still=round(time.perf_counter() - began, 3))
    if failure is not None:
        await forget(platform, taken)
        raise failure
    return taken


async def keep(platform: Platform, taken: Cut) -> None:
    """Waits until every point of the cut is whole in the pool: from then on it outlives the worker it was taken on
    and any worker can fork it."""
    await _all(platform.ready(point) for point in taken.points.values())


async def forget(platform: Platform, taken: Cut) -> list[str]:
    """Removes the cut's points; answers the ones that could not be removed."""
    removed = await asyncio.gather(*(platform.remove_point(p) for p in taken.points.values()), return_exceptions=True)
    return [
        f"{point}: {result}"
        for point, result in zip(taken.points.values(), removed, strict=True)
        if isinstance(result, BaseException)
    ]


async def fork(platform: Platform, taken: Cut, tag: str) -> Cluster:
    """A copy of the whole cluster as it was at the cut, on a network of its own, each member carrying on with the
    inner address it had. What it made is removed again if any member cannot be started."""
    overlay = Overlay(taken.nodes)
    network = await platform.network(f"splitbrain-{tag}")
    started: list[float] = []

    async def start(node: str) -> str:
        machine = await platform.from_point(taken.points[node], f"{node}-{tag}", network)
        started.append(time.perf_counter())
        return machine

    made = await asyncio.gather(*(start(node) for node in taken.nodes), return_exceptions=True)
    machines = {node: m for node, m in zip(taken.nodes, made, strict=True) if not isinstance(m, BaseException)}
    cluster = Cluster(tag=tag, network=network, machines=machines, overlay=overlay)
    failure = next((m for m in made if isinstance(m, BaseException)), None)
    if failure is None:
        try:
            await stitch(platform, cluster)
            cluster.unstitched = round(time.perf_counter() - min(started), 3)
        except BaseException as error:  # noqa: BLE001
            failure = error
    if failure is not None:
        await destroy(platform, cluster)
        raise failure
    return cluster


async def destroy(platform: Platform, cluster: Cluster) -> list[str]:
    """Removes the cluster's machines with their disks, then its network. Goes on past what cannot be removed and
    answers what that was."""
    problems = []
    removed = await asyncio.gather(*(platform.remove(m) for m in cluster.machines.values()), return_exceptions=True)
    for node, result in zip(cluster.machines, removed, strict=True):
        if isinstance(result, BaseException):
            problems.append(f"{node} ({cluster.machines[node]}): {result}")
    if not problems:
        try:
            await platform.remove_network(cluster.network)
        except Exception as error:  # noqa: BLE001
            problems.append(f"network {cluster.network}: {error}")
    return problems
