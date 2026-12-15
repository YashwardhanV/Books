import subprocess
import sys
from pathlib import Path

import pytest

from ch08.demo import Gate, Pending, fake_model


@pytest.mark.parametrize(
    "now,vote,status",
    [
        (20, "yes", "expired"),
        (19, "no", "declined"),
        (19, "yes", "saved"),
    ],
)
def test_close(now: int, vote: str, status: str) -> None:
    gate = Gate()
    item = Pending("u", fake_model(), 20)
    gate.pause("p", item)
    assert gate.resume("p", "u", now, vote) == status
    assert len(gate.saved) == int(status == "saved")
    with pytest.raises(ValueError):
        gate.pause("p", item)


def test_listing() -> None:
    here = Path(__file__).parent
    out = subprocess.check_output(
        [sys.executable, str(here / "demo.py")], text=True
    )
    assert out == (here / "expected.txt").read_text()


def test_modes() -> None:
    here = Path(__file__).parent
    out = subprocess.check_output(
        [sys.executable, str(here / "modes.py")], text=True
    )
    assert out == (here / "modes.txt").read_text()
