import sys
from pathlib import Path
from subprocess import check_output
import pytest
from review import build, Command


def test_printed_listing() -> None:
    here = Path(__file__).resolve().parent
    result = check_output(
        [sys.executable, "review.py"], cwd=here, text=True
    )
    assert result == (here / "expected.txt").read_text()


@pytest.mark.parametrize(
    ("reply", "expected"),
    [
        (True, "ready"),
        (False, "held"),
        ("false", "held"),
        (1, "held"),
    ],
)
def test_pause(reply: object, expected: str) -> None:
    g = build()
    cfg = {"configurable": {"thread_id": "fixture"}}
    pending = g.invoke({"passage": "48 hours [V2]"}, cfg)
    assert (
        pending["__interrupt__"][0]
        .value["preview"]
        .endswith("[V2]")
    )
    assert "result" not in pending
    assert (
        g.invoke(Command(resume=reply), cfg)["result"] == expected
    )


def test_skip() -> None:
    cfg = {"configurable": {"thread_id": "empty"}}
    state = build().invoke({"passage": ""}, cfg)
    assert state["result"] == "held"
    assert not state.get("__interrupt__")
