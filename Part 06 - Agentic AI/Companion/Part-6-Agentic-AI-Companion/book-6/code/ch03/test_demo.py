import subprocess
import sys
from pathlib import Path

from ch03.demo import Ledger, choose, fake_model


def test_isolation() -> None:
    ledger = Ledger()
    raw = fake_model()[1]
    assert ledger.submit("u", "a", raw) == "batch-1"
    assert ledger.submit("v", "a", raw) == "batch-2"
    assert ledger.submit("u", "a", raw) == "batch-1"


def test_no_grant() -> None:
    assert choose({"find"}, "commit") == []
    assert choose({"save"}, "unknown") == []


def test_listing() -> None:
    here = Path(__file__).parent
    out = subprocess.check_output(
        [sys.executable, str(here / "demo.py")], text=True
    )
    assert out == (here / "expected.txt").read_text()
