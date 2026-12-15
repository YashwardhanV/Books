import subprocess
import sys
from pathlib import Path

import pytest

from ch05.demo import Search, solve


def test_limit() -> None:
    assert solve("steps", 1) == ["plan steps", "miss", "limit"]


def test_two_failures(monkeypatch: pytest.MonkeyPatch) -> None:
    def fail(self: Search, term: str) -> str:
        raise TimeoutError

    monkeypatch.setattr(Search, "read", fail)
    assert solve("loop") == [
        "plan loop",
        "retry read",
        "unavailable",
    ]


def test_listing() -> None:
    here = Path(__file__).parent
    out = subprocess.check_output(
        [sys.executable, str(here / "demo.py")], text=True
    )
    assert out == (here / "expected.txt").read_text()
