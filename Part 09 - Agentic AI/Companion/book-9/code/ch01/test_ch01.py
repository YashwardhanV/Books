import sys
from pathlib import Path
from subprocess import check_output
import pytest
from boundary import fake, route


def test_printed_listing() -> None:
    here = Path(__file__).resolve().parent
    result = check_output(
        [sys.executable, "boundary.py"], cwd=here, text=True
    )
    assert result == (here / "expected.txt").read_text()


def test_recovery() -> None:
    attempts = []

    def flaky(q: str) -> str:
        attempts.append(q)
        if len(attempts) == 1:
            raise TimeoutError
        return fake(q)

    assert route("voice", flaky) == "V2"
    assert len(attempts) == 2


def test_stop() -> None:
    def offline(q: str) -> str:
        raise TimeoutError

    assert route("", offline) == "unavailable"


@pytest.mark.parametrize(
    "raw", ["bad", '{"track":"typed","x":1}', "{}"]
)
def test_bad(raw: str) -> None:
    assert route("", lambda q: raw) == "clarify"


def test_typed() -> None:
    assert route("", lambda q: '{"track":"typed"}') == "T2"
