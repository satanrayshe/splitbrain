"""The few things splitbrain asks of virtax, behind one narrow interface.

Everything above this file talks to `Platform`; only `VirtaxPlatform` imports the SDK. The tests run the layers
above against a fake, and the integration tests run them against a real cluster.
"""

from __future__ import annotations

import asyncio
import functools
import inspect
from collections.abc import Sequence
from dataclasses import dataclass
from datetime import timedelta
from typing import Any, Protocol

IDLE = ("tail", "-f", "/dev/null")
NET = "eth0"


@dataclass(frozen=True, slots=True)
class Ran:
    code: int
    output: str

    def ok(self, what: str = "command") -> str:
        if self.code != 0:
            raise RuntimeError(f"{what} ended with {self.code}: {self.output[-400:]}")
        return self.output


@dataclass(frozen=True, slots=True)
class Boot:
    """A boot disk and what its image says to run."""

    disk: str
    says: Any


class Platform(Protocol):
    async def network(self, name: str) -> str: ...
    async def remove_network(self, network: str) -> None: ...
    async def image(self, refs: Sequence[str]) -> Boot: ...
    async def copy(self, disk: str, name: str) -> str: ...
    async def boot(self, boot: Boot, name: str, network: str, memory_mib: int, cpus: int = 1) -> str: ...
    async def from_point(self, point: str, name: str, network: str) -> str: ...
    async def address(self, machine: str) -> str: ...
    async def sh(self, machine: str, script: str, timeout: float = 30.0) -> Ran: ...
    async def put(self, machine: str, path: str, data: bytes) -> None: ...
    async def pause(self, machine: str) -> None: ...
    async def resume(self, machine: str) -> None: ...
    async def hibernate(self, machine: str) -> None: ...
    async def wake(self, machine: str) -> None: ...
    async def unplug(self, machine: str) -> None: ...
    async def plug(self, machine: str, network: str) -> None: ...
    async def capture(self, machine: str, name: str) -> str: ...
    async def ready(self, point: str) -> None: ...
    async def retire(self, machine: str) -> None: ...
    async def remove(self, machine: str) -> None: ...
    async def remove_point(self, point: str) -> None: ...
    async def remove_disk(self, disk: str) -> None: ...


def bounded(seconds: float, slow: dict[str, float] | None = None):
    """Gives every public coroutine of a class a time to answer in. A platform call that never answers would hang
    a whole run with nothing to show; this way it fails and says which call it was."""

    def bound(cls):
        for name, method in list(vars(cls).items()):
            if name.startswith("_") or not inspect.iscoroutinefunction(method):
                continue

            def wrap(method, name, patience):
                @functools.wraps(method)
                async def call(self, *args, **kwargs):
                    try:
                        return await asyncio.wait_for(method(self, *args, **kwargs), patience)
                    except TimeoutError:
                        said = ", ".join(repr(a)[:60] for a in args)
                        raise TimeoutError(f"{name}({said}) did not answer in {patience:g} s") from None

                return call

            setattr(cls, name, wrap(method, name, (slow or {}).get(name, seconds)))
        return cls

    return bound


@bounded(seconds=90, slow={"image": 900, "sweep": 600, "leftovers": 120})
class VirtaxPlatform:
    """`Platform` on a virtax cluster, through the official Python SDK. Everything it makes carries the label
    splitbrain=RUN, so a run's leftovers can be found and removed."""

    def __init__(self, client: Any, run: str) -> None:
        import virtax  # kept here so the rest of the package imports without the SDK

        self._v = virtax
        self._c = client
        self.labels = {"splitbrain": run}

    async def network(self, name: str) -> str:
        return str((await self._c.network.create(name=name, labels=self.labels)).id)

    async def remove_network(self, network: str) -> None:
        await self._c.network.remove(network)

    async def image(self, refs: Sequence[str], patience: float = 60.0) -> Boot:
        """A boot disk from the first of REFS whose registry answers in time. Public registries turn shared
        addresses away at times, so the same image is asked of each mirror in turn."""
        said = []
        for ref in refs:
            disk = await self._c.disk.from_image(ref, name="splitbrain-image", labels=self.labels)
            waited = 0.0
            while not (disk.ready or disk.failed) and waited < patience:
                await asyncio.sleep(0.5)
                waited += 0.5
                disk = await self._c.disk.get(disk.id)
            if disk.ready:
                return Boot(disk=str(disk.id), says=disk.says)
            said.append(f"{ref}: {disk.failed or disk.waiting or 'not ready in time'}")
            try:
                await self._c.disk.remove(disk.id)
            except self._v.VirtaxError:
                pass
        raise RuntimeError("no registry gave the image: " + "; ".join(said))

    async def copy(self, disk: str, name: str) -> str:
        return str((await self._c.disk.copy(disk, name=name, labels=self.labels, wait=True)).id)

    def _net(self, network: str) -> Any:
        return self._v.NetDevice(network=network, name=NET)

    async def boot(self, boot: Boot, name: str, network: str, memory_mib: int, cpus: int = 1) -> str:
        arrival = await self._c.machine.create(
            self._v.FromOci(disk=boot.disk, says=boot.says),
            name=name,
            cpus=cpus,
            memory=memory_mib * self._v.MiB,
            command=list(IDLE),
            devices=[self._net(network)],
            labels=self.labels,
            wait=True,
        )
        return str(arrival.machine.id)

    async def _once_made(self, ask, patience: float = 20.0):
        """Asks again while the answer is NotReady. A point's disks are frozen at the capture but can be copied
        only once their layers are in the pool, a moment later; so can the point be started from."""
        waited = 0.0
        while True:
            try:
                return await ask()
            except self._v.Conflict as error:
                if type(error.failure).__name__ != "NotReady" or waited >= patience:
                    raise
            await asyncio.sleep(0.05)
            waited += 0.05

    async def from_point(self, point: str, name: str, network: str) -> str:
        """A machine that carries on from POINT, on NETWORK, with a copy of the point's boot disk as its own. It
        starts as soon as the point's disk can be copied: the sooner a copy starts, the smaller the step its clock
        takes."""
        taken = await self._c.point.get(point)
        if taken.failed is not None:
            raise RuntimeError(f"the point {point} could not be kept: {taken.failed}")
        boot = next(one.disk for one in taken.disks if one.name == "boot")
        disk = await self._once_made(lambda: self.copy(str(boot), f"{name}-boot"))
        try:
            arrival = await self._once_made(
                lambda: self._c.machine.create(
                    self._v.FromPoint(point=point, disk=disk),
                    name=name,
                    devices=[self._net(network)],
                    labels=self.labels,
                    wait=True,
                )
            )
        except BaseException:
            await self._c.disk.remove(disk)
            raise
        return str(arrival.machine.id)

    async def address(self, machine: str) -> str:
        shape = (await self._c.machine.get(machine)).shape
        for device in shape.devices:
            if getattr(device, "address", None):
                return str(device.address)
        raise LookupError(f"{machine} has no net with an address")

    async def sh(self, machine: str, script: str, timeout: float = 30.0) -> Ran:
        output, code = bytearray(), -1
        command = await self._c.inside.exec(machine, ["sh", "-c", script], timeout=timedelta(seconds=timeout))
        async with command:
            await command.end()
            async for written in command:
                if isinstance(written, (self._v.Output, self._v.Errors)):
                    output += written.bytes
                elif isinstance(written, self._v.Exited):
                    code = written.code
        return Ran(code=code, output=output.decode(errors="replace").strip())

    async def put(self, machine: str, path: str, data: bytes) -> None:
        await self._c.fs.write(machine, path, data)

    async def pause(self, machine: str) -> None:
        await self._c.machine.pause(machine, wait=True)

    async def resume(self, machine: str) -> None:
        await self._c.machine.resume(machine, wait=True)

    async def hibernate(self, machine: str) -> None:
        await self._c.machine.hibernate(machine, wait=True)

    async def wake(self, machine: str) -> None:
        await self._c.machine.wake(machine, wait=True)

    async def unplug(self, machine: str) -> None:
        await self._c.machine.unplug(machine, NET)

    async def plug(self, machine: str, network: str) -> None:
        await self._c.machine.plug(machine, self._net(network))

    async def capture(self, machine: str, name: str) -> str:
        return str((await self._c.machine.capture(machine, name=name, labels=self.labels)).id)

    async def ready(self, point: str) -> None:
        ready = await self._c.point.ready(point)
        if ready.failed is not None:
            raise RuntimeError(f"the point {point} could not be kept: {ready.failed}")

    async def _stopped(self, machine: str) -> None:
        try:
            await self._c.machine.stop(machine, force=True, wait=True)
        except self._v.Conflict:
            pass  # stopped or hibernated already: either can be removed as it is

    async def retire(self, machine: str) -> None:
        """Removes the machine and keeps its disks."""
        await self._stopped(machine)
        await self._c.machine.remove(machine)

    async def remove(self, machine: str) -> None:
        """Removes the machine and its disks."""
        await self._stopped(machine)
        await self._c.machine.remove(machine, disks="all")

    async def remove_point(self, point: str) -> None:
        await self._c.point.remove(point)

    async def remove_disk(self, disk: str) -> None:
        await self._c.disk.remove(disk)

    async def leftovers(self) -> dict[str, list[str]]:
        """Everything on the cluster that carries this run's label."""
        return {
            "machines": [str(m.id) for m in await self._c.machine.list(labels=self.labels)],
            "points": [str(p.id) for p in await self._c.point.list(labels=self.labels)],
            "disks": [str(d.id) for d in await self._c.disk.list(labels=self.labels)],
            "networks": [str(n.id) for n in await self._c.network.list(labels=self.labels)],
        }

    async def sweep(self) -> dict:
        """Removes this run's leftovers: machines first, then points, then disks, then networks. One that cannot be
        removed, or whose removal never answers, is listed under "failed" and the rest are still removed."""
        found = await self.leftovers()
        removed: dict = dict.fromkeys(found, 0)
        failed: list[tuple[str, str, str]] = []
        steps = (
            ("machines", self.remove),
            ("points", self.remove_point),
            ("disks", self.remove_disk),
            ("networks", self.remove_network),
        )
        for kind, remove in steps:
            for one in found[kind]:
                try:
                    await remove(one)
                    removed[kind] += 1
                except Exception as error:  # noqa: BLE001 - a timeout is not a VirtaxError, and must not end it
                    failed.append((kind, one, str(error)))
        if failed:  # a disk that went with its machine refuses to be removed again: only what is still there failed
            still = await self.leftovers()
            failed = [(kind, one, error) for kind, one, error in failed if one in still.get(kind, ())]
        removed["failed"] = [f"{kind} {one}: {error}" for kind, one, error in failed]
        return removed
