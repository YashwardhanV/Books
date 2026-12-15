import asyncio
import subprocess
import sys
from pathlib import Path

from ch02.demo import fake_model, run


def test_last_step() -> None:
    s = asyncio.run(run(fake_model, 1))
    assert s.observations and not s.answer
    assert s.status == "step_limit"


def test_real_wait() -> None:
    async def slow(seen: tuple[str, ...]) -> str:
        await asyncio.sleep(1)
        return "late"

    assert asyncio.run(run(slow, seconds=0.01)).status == "timeout"


def test_empty() -> None:
    async def empty(seen: tuple[str, ...]) -> str:
        return " "

    assert asyncio.run(run(empty)).status == "empty"


def test_listing() -> None:
    here = Path(__file__).parent
    out = subprocess.check_output(
        [sys.executable, str(here / "demo.py")], text=True
    )
    assert out == (here / "expected.txt").read_text()
