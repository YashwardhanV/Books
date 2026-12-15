import asyncio
import subprocess
import sys
from pathlib import Path

import pytest

from ch04 import demo


def test_unknown() -> None:
    assert asyncio.run(demo.workflow("plan versus x")) == [
        "clarify"
    ]


def test_bad_source(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(
        demo, "fake_model", lambda *_: demo.Draft("ok", "C5")
    )
    with pytest.raises(ValueError):
        asyncio.run(demo.worker("loop"))


def test_listing() -> None:
    here = Path(__file__).parent
    out = subprocess.check_output(
        [sys.executable, str(here / "demo.py")], text=True
    )
    assert out == (here / "expected.txt").read_text()
