import sys
from pathlib import Path
from subprocess import check_output
import pytest
import compare
from pydantic import ValidationError


def test_printed_listing() -> None:
    here = Path(__file__).resolve().parent
    result = check_output(
        [sys.executable, "compare.py"], cwd=here, text=True
    )
    assert result == (here / "expected.txt").read_text()


def test_equal() -> None:
    q = "voice"
    assert compare.hand(q) == compare.graph(q) == compare.light(q)


def test_malformed(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(compare, "fake", lambda: {"back": "hi"})
    for run in (compare.hand, compare.graph):
        with pytest.raises(ValidationError):
            run("q")
    from pydantic_ai.exceptions import UnexpectedModelBehavior

    with pytest.raises(UnexpectedModelBehavior):
        compare.light("q")


def test_unsupported() -> None:
    assert (
        compare.Card(front="Voice?", back="7 days").back == "7 days"
    )
