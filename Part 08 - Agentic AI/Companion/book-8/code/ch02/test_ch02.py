import subprocess
import sys
from pathlib import Path

import pytest
from bench import Run, fake_model, gate, score


def test_regression() -> None:
    assert gate(fake_model())
    assert not gate(fake_model(True))
    assert not gate(Run(answer="48 h", calls=("find", "open")))
    assert score(Run(answer="", calls=())) == (False, 0, 0)


@pytest.mark.parametrize(
    "calls",
    [
        ("open", "find"),
        ("find",),
        ("open",),
        ("find", "send", "open"),
    ],
)
def test_path(calls: tuple[str, ...]) -> None:
    assert not gate(
        fake_model().model_copy(update={"calls": calls})
    )


def test_listing() -> None:
    d = Path(__file__).parent
    got = subprocess.check_output(
        [sys.executable, str(d / "bench.py")], text=True
    )
    assert got == (d / "expected.txt").read_text()
