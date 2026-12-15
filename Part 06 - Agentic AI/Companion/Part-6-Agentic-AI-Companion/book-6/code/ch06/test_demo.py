import subprocess
import sys
from pathlib import Path

from ch06.demo import Episode, Store


def test_no_consent() -> None:
    s = Store()
    s.remember("u", "Remember: short answers.", False)
    assert not s.facts


def test_days() -> None:
    s = Store(log={"a": [Episode(1, 1), Episode(4, 2)]})
    assert s.context("a", 8) == "default [4]"
    s.forget("a")
    assert not s.log


def test_listing() -> None:
    here = Path(__file__).parent
    out = subprocess.check_output(
        [sys.executable, str(here / "demo.py")], text=True
    )
    assert out == (here / "expected.txt").read_text()
