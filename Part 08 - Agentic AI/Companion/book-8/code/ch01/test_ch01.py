import subprocess
import sys
from pathlib import Path

from research import cards, research


def test_paths() -> None:
    data = cards()
    q = "How long is a voice checkpoint kept?"
    assert research("Hello", {}) == "Hello!"
    assert "Which" in research("How long?", {})
    assert research(q, {}) == "Missing link"
    assert "48 hours" in research(q, data)
    data["V2"] = data["T2"]
    assert research(q, data) == "No verified rule"


def test_listing() -> None:
    d = Path(__file__).parent
    got = subprocess.check_output(
        [sys.executable, str(d / "research.py")], text=True
    )
    assert got == (d / "expected.txt").read_text()
