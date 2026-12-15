import subprocess
import sys
from pathlib import Path

import pytest
from pydantic import ValidationError
from review import decide, fake_model


def test_exposure() -> None:
    p = fake_model("read", "B", 200)
    assert decide(p, frozenset()) == "scope denied"
    assert decide(p, frozenset({"B"})) == "eligible"
    with pytest.raises(ValidationError):
        fake_model("read", "B", 0)


def test_listing() -> None:
    d = Path(__file__).parent
    got = subprocess.check_output(
        [sys.executable, str(d / "review.py")], text=True
    )
    assert got == (d / "expected.txt").read_text()
