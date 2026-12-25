"""A platform that remembers what it was asked, in order, and can be told to fail."""

from __future__ import annotations

import itertools

from splitbrain.platform import Boot, Ran


class FakePlatform:
    def __init__(self) -> None:
        self.calls: list[tuple] = []
        self.fail_on: dict[str, Exception] = {}
        self.outputs: dict[str, str] = {}
        self._ids = itertools.count(1)
        self._addresses = itertools.count(2)
        self.addresses: dict[str, str] = {}
        self.networks: set[str] = set()
        self.machines: set[str] = set()
        self.points: set[str] = set()
        self.disks: set[str] = set()
        self.files: dict[tuple[str, str], bytes] = {}

    def _did(self, *call) -> None:
        self.calls.append(call)
        wrong = self.fail_on.get(call[0]) or self.fail_on.get(" ".join(str(part) for part in call[:2]))
        if wrong is not None:
            raise wrong

    def kinds(self) -> list[str]:
        return [call[0] for call in self.calls]

    def scripts(self, machine: str | None = None) -> list[str]:
        return [call[2] for call in self.calls if call[0] == "sh" and (machine is None or call[1] == machine)]

    async def network(self, name: str) -> str:
        self._did("network", name)
        made = f"net_{next(self._ids)}"
        self.networks.add(made)
        return made

    async def remove_network(self, network: str) -> None:
        self._did("remove_network", network)
        self.networks.discard(network)

    async def image(self, refs) -> Boot:
        self._did("image", tuple(refs))
        return Boot(disk="dsk_image", says=None)

    async def copy(self, disk: str, name: str) -> str:
        self._did("copy", disk, name)
        made = f"dsk_{next(self._ids)}"
        self.disks.add(made)
        return made

    def _machine(self, name: str) -> str:
        made = f"mch_{name}_{next(self._ids)}"
        self.machines.add(made)
        self.addresses[made] = f"10.64.0.{next(self._addresses)}"
        return made

    async def boot(self, boot: Boot, name: str, network: str, memory_mib: int, cpus: int = 1) -> str:
        self._did("boot", name, network)
        return self._machine(name)

    async def from_point(self, point: str, name: str, network: str) -> str:
        self._did("from_point", point, name, network)
        return self._machine(name)

    async def address(self, machine: str) -> str:
        return self.addresses[machine]

    async def sh(self, machine: str, script: str, timeout: float = 30.0) -> Ran:
        self._did("sh", machine, script)
        for marker, output in self.outputs.items():
            if marker in script:
                return Ran(code=0, output=output)
        if "last-ok-ping-reply" in script:  # every sentinel has just heard from all five of its peers
            return Ran(code=0, output="100\n" * 15)
        if "info sentinel" in script:  # every sentinel answers, and none is in TILT
            return Ran(code=0, output="sentinel_tilt:0\n" * script.count("info sentinel"))
        return Ran(code=0, output="")

    async def put(self, machine: str, path: str, data: bytes) -> None:
        self._did("put", machine, path)
        self.files[(machine, path)] = data

    async def pause(self, machine: str) -> None:
        self._did("pause", machine)

    async def resume(self, machine: str) -> None:
        self._did("resume", machine)

    async def hibernate(self, machine: str) -> None:
        self._did("hibernate", machine)

    async def wake(self, machine: str) -> None:
        self._did("wake", machine)

    async def unplug(self, machine: str) -> None:
        self._did("unplug", machine)
        self.addresses.pop(machine, None)

    async def plug(self, machine: str, network: str) -> None:
        self._did("plug", machine, network)
        self.addresses[machine] = f"10.64.0.{next(self._addresses)}"

    async def capture(self, machine: str, name: str) -> str:
        self._did("capture", machine)
        made = f"pnt_{next(self._ids)}"
        self.points.add(made)
        return made

    async def ready(self, point: str) -> None:
        self._did("ready", point)

    async def retire(self, machine: str) -> None:
        self._did("retire", machine)
        self.machines.discard(machine)

    async def remove(self, machine: str) -> None:
        self._did("remove", machine)
        self.machines.discard(machine)

    async def remove_point(self, point: str) -> None:
        self._did("remove_point", point)
        self.points.discard(point)

    async def remove_disk(self, disk: str) -> None:
        self._did("remove_disk", disk)
        self.disks.discard(disk)
