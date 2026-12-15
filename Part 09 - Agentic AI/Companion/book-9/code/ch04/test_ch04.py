import sys
from pathlib import Path
from subprocess import check_output
from paired import fake, compare, Case
from pydantic import ValidationError
import pytest


def test_printed_listing() -> None:
    here = Path(__file__).resolve().parent
    result = check_output(
        [sys.executable, "paired.py"], cwd=here, text=True
    )
    assert result == (here / "expected.txt").read_text()


def test_duplicates() -> None:
    with pytest.raises(ValueError):
        compare(fake() * 2)


def test_empty() -> None:
    with pytest.raises(ValueError):
        compare([])


def test_string() -> None:
    with pytest.raises(ValidationError):
        Case.model_validate(
            dict(name="a", kind="direct", base="false", trial=True)
        )
