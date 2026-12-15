import asyncio

from reader import read


def test_miss() -> None:
    assert asyncio.run(read("oranges")) == "no usable result"
