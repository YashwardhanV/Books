import asyncio
import subprocess
import sys
from pathlib import Path

import pytest
from pydantic import ValidationError

from ch01.demo import Find, check, read


def test_choice() -> None:
    check([], "auto")
    with pytest.raises(ValueError):
        check([], "required")
    with pytest.raises(ValueError):
        check([{"id": "a"}, {"id": "a"}], "auto")


@pytest.mark.parametrize("value", [0, 4, "2", True])
def test_limit(value: object) -> None:
    with pytest.raises(ValidationError):
        Find.model_validate({"term": "x", "limit": value})


def test_unknown() -> None:
    with pytest.raises(ValueError):
        asyncio.run(read({"function": {"name": "delete"}}))


def test_listing() -> None:
    here = Path(__file__).parent
    out = subprocess.check_output(
        [sys.executable, str(here / "demo.py")], text=True
    )
    assert out == (here / "expected.txt").read_text()
