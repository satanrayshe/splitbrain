import asyncio

import pytest

from splitbrain.platform import bounded


@bounded(seconds=0.05, slow={"image": 0.2})
class Slow:
    async def capture(self, machine):
        await asyncio.sleep(30)

    async def image(self, refs):
        await asyncio.sleep(0.1)
        return "disk"

    async def _private(self):
        await asyncio.sleep(0.1)
        return "left alone"


def test_a_call_to_the_platform_that_never_answers_fails_and_says_which_it_was():
    with pytest.raises(TimeoutError, match="capture.*'m1'.*did not answer"):
        asyncio.run(Slow().capture("m1"))


def test_calls_known_to_be_slow_get_longer_and_private_ones_are_left_alone():
    assert asyncio.run(Slow().image(["r"])) == "disk"
    assert asyncio.run(Slow()._private()) == "left alone"


def test_a_removal_that_never_answers_does_not_stop_the_sweep():
    from types import SimpleNamespace

    from splitbrain.platform import VirtaxPlatform

    removed = []

    async def leftovers():
        return {"machines": ["m1", "m2"], "points": ["p1"], "disks": [], "networks": ["n1"]}

    async def remove(one):
        if one == "m1":
            raise TimeoutError("remove(m1) did not answer in 90 s")
        removed.append(one)

    stub = SimpleNamespace(
        leftovers=leftovers, remove=remove, remove_point=remove, remove_disk=remove, remove_network=remove
    )
    result = asyncio.run(VirtaxPlatform.sweep(stub))
    assert removed == ["m2", "p1", "n1"]
    assert result["machines"] == 1 and result["networks"] == 1
    assert result["failed"] == ["machines m1: remove(m1) did not answer in 90 s"]


def test_a_removal_refused_because_the_thing_is_already_gone_is_not_a_failure():
    # Removing a machine takes its disk with it; removing that disk afterwards answers "no such disk".
    from types import SimpleNamespace

    from splitbrain.platform import VirtaxPlatform

    there = {"machines": ["m1"], "points": [], "disks": ["d1"], "networks": []}

    async def leftovers():
        return {kind: list(ids) for kind, ids in there.items()}

    async def remove(one):
        there["machines"].remove(one)
        there["disks"].remove("d1")

    async def remove_disk(one):
        raise RuntimeError("no such disk")

    stub = SimpleNamespace(
        leftovers=leftovers, remove=remove, remove_point=remove, remove_disk=remove_disk, remove_network=remove
    )
    assert asyncio.run(VirtaxPlatform.sweep(stub))["failed"] == []
