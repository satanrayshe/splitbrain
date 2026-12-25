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
