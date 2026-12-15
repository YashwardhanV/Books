import sys
from pathlib import Path
from subprocess import check_output
from math import log
from preference import fake, loss
import pytest


def test_printed_listing() -> None:
    here = Path(__file__).resolve().parent
    result = check_output(
        [sys.executable, "preference.py"], cwd=here, text=True
    )
    assert result == (here / "expected.txt").read_text()


def test_neutral() -> None:
    assert loss((-1, -3), fake(), 0.1) == pytest.approx(log(2))


def test_extreme() -> None:
    assert loss((-10000, 0), fake(), 1) == 10002
    assert loss((0, -10000), fake(), 1) == 0


def test_beta() -> None:
    with pytest.raises(ValueError):
        loss(fake(), fake(), 0)
