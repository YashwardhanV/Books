import asyncio
import subprocess
import sys
from pathlib import Path

import pytest
from analyst import Report, query
from engine import Call, Decision, Memory, resume, run
from pydantic import ValidationError

from ch09 import live
from ch09.demo import fake_model


def test_dataset() -> None:
    assert query(Report(metric="sessions", first_day=1)) == (
        ("loops", 2),
        ("plans", 1),
        ("tools", 1),
    )
    assert not query(Report(metric="minutes", first_day=4))


@pytest.mark.parametrize(
    "extra",
    [
        {"sql": "anything"},
        {"limit": 0},
        {"first_day": True},
        {"metric": "average"},
        {"limit": 6},
    ],
)
def test_invalid(extra: dict) -> None:
    with pytest.raises(ValidationError):
        Report.model_validate(
            {"metric": "minutes", "first_day": 1} | extra
        )


def test_replay() -> None:
    mem = Memory()
    s = asyncio.run(run("u", "test", fake_model, mem))
    assert s.pending and not mem.saved
    t = s.pending.until - 1
    assert resume(s, mem, "v", "yes", t) == "forbidden"
    assert resume(s, mem, "u", "yes", t) == "saved"
    assert resume(s, mem, "u", "yes", t) == "closed"
    mem.forget("u")
    assert not mem.saved and not mem.last


def test_late() -> None:
    mem = Memory()
    s = asyncio.run(run("u", "test", fake_model, mem))
    assert s.pending
    assert resume(s, mem, "u", "yes", s.pending.until) == "expired"
    assert not mem.saved


@pytest.mark.parametrize(
    "value,expected",
    [
        ("finish", "no_result"),
        ("clarify", "clarify"),
        (Call("keep", "{}"), "blocked"),
        (Call("report", "{}"), "step_limit"),
        (
            Call("report", '{"metric":"minutes","first_day":1}'),
            "repeat",
        ),
    ],
)
def test_stops(value: Decision, expected: str) -> None:
    async def fixed(history: tuple[str, ...]) -> Decision:
        return value

    s = asyncio.run(run("u", "test", fixed, Memory()))
    assert s.status == expected


def test_post(monkeypatch: pytest.MonkeyPatch) -> None:
    def stub(payload: dict) -> dict:
        assert len(payload["tools"]) == 2
        args = '{"metric":"minutes","first_day":2}'
        fn = {"name": "report", "arguments": args}
        msg = {"tool_calls": [{"function": fn}]}
        if "from day 2" in payload["messages"][1]["content"]:
            msg = {"content": "FINISH"}
        return {"choices": [{"message": msg}]}

    monkeypatch.setenv("OLLAMA_MODEL", "fixture")
    monkeypatch.setattr(live, "post", stub)
    s = asyncio.run(run("u", "minutes", live.local, Memory()))
    assert s.status == "done"
    assert s.report.endswith("plans 20\nloops 18\ntools 10")


def test_listing() -> None:
    here = Path(__file__).parent
    out = subprocess.check_output(
        [sys.executable, str(here / "demo.py")], text=True
    )
    assert out == (here / "expected.txt").read_text()
