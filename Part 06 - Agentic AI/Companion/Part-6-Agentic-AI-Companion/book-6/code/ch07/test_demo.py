import subprocess
import sys
from pathlib import Path

from ch07.demo import Ticket, supervise


def test_wrong() -> None:
    job = Ticket(topic="loop", source="C5")
    assert supervise([job], 2) == ["review assignment"]


def test_missing() -> None:
    assert supervise([], 2) == ["incomplete"]


def test_listing() -> None:
    here = Path(__file__).parent
    out = subprocess.check_output(
        [sys.executable, str(here / "demo.py")], text=True
    )
    assert out == (here / "expected.txt").read_text()


def test_handoff() -> None:
    here = Path(__file__).parent
    out = subprocess.check_output(
        [sys.executable, str(here / "handoff.py")], text=True
    )
    assert out == (here / "handoff.txt").read_text()
