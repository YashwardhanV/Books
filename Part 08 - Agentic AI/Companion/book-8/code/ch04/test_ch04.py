import subprocess
import sys
from pathlib import Path

from recover import Breaker, read


def test_deadline() -> None:
    for delay in range(400):
        assert read(0, (delay, delay), Breaker())[1] <= 250
    assert read(0, (151, 70), Breaker()) == ("verified", 250)


def test_probe() -> None:
    b = Breaker()
    for t in (0, 300):
        read(t, (400, 400), b)
    assert read(1049, (1,), b) == ("open", 0)
    assert read(1050, (1,), b) == ("verified", 1)
    assert not b.failures


def test_listing() -> None:
    d = Path(__file__).parent
    got = subprocess.check_output(
        [sys.executable, str(d / "recover.py")], text=True
    )
    assert got == (d / "expected.txt").read_text()
