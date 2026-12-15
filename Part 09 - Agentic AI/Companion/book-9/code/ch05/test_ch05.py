import sys
from pathlib import Path
from subprocess import check_output
from adapter import adapt, mask, fake
import pytest


def test_printed_listing() -> None:
    here = Path(__file__).resolve().parent
    result = check_output(
        [sys.executable, "adapter.py"], cwd=here, text=True
    )
    assert result == (here / "expected.txt").read_text()


def test_zero() -> None:
    x = [1, 3, 8]
    assert adapt(x, 0) == fake(x)


def test_nullspace() -> None:
    assert adapt([2, 8, 2], 5) == [2, 8]


def test_bad_shape() -> None:
    with pytest.raises(ValueError):
        adapt([1], 1)


def test_mask() -> None:
    assert mask([1], [2]) == [-100, 2]
    with pytest.raises(ValueError):
        mask([1], [])
