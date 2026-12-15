import subprocess
import sys
from pathlib import Path

from meter import Meter, ask


def test_scope() -> None:
    m = Meter()
    for u, r, c in [
        ("a", "1", 100),
        ("a", "1", 0),
        ("b", "1", 100),
        ("b", "2", 100),
    ]:
        assert ask(m, u, r, "duration")[1] == c
    assert m.left == 600


def test_spend() -> None:
    m = Meter(399)
    assert ask(m, "a", "2", "compare") == ("limit", 100)
    assert m.left == 299 and not m.cache


def test_listing() -> None:
    d = Path(__file__).parent
    got = subprocess.check_output(
        [sys.executable, str(d / "meter.py")], text=True
    )
    assert got == (d / "expected.txt").read_text()
