import asyncio

import pytest
from analyst import Report, query
from engine import Call, Decision, Memory, resume, run

from ch09 import live
from ch09.demo import fake_model


@pytest.mark.parametrize(
    "day,total", [(1, 60), (2, 48), (3, 28), (4, 0)]
)
def test_total(day: int, total: int) -> None:
    rows = query(Report(metric="minutes", first_day=day))
    assert sum(n for _, n in rows) == total


def test_limit_one() -> None:
    job = Report(metric="minutes", first_day=2, limit=1)
    assert query(job) == (("plans", 20),)


def test_decline() -> None:
    m = Memory()
    s = asyncio.run(run("a", "q", fake_model, m))
    assert s.pending
    assert (
        resume(s, m, "a", "no", s.pending.until - 1) == "declined"
    )
    assert not m.saved


def test_occupied() -> None:
    m = Memory(saved={("a", "review"): "old"})
    s = asyncio.run(run("a", "q", fake_model, m))
    assert s.pending
    assert (
        resume(s, m, "a", "yes", s.pending.until - 1) == "occupied"
    )
    assert m.saved["a", "review"] == "old"


def test_no_clock() -> None:
    m = Memory()
    s = asyncio.run(run("a", "q", fake_model, m, seconds=0))
    assert s.status == "timeout"
    assert not m.last


def test_memory() -> None:
    m = Memory()
    asyncio.run(run("a", "q", fake_model, m))

    async def observe(history: tuple[str, ...]) -> Decision:
        assert history[2] == "minutes"
        return Call("report", '{"metric":"sessions","first_day":1}')

    asyncio.run(run("a", "q", observe, m, steps=1))
    assert m.last == {"a": "sessions"}


@pytest.mark.parametrize(
    "msg",
    [
        {"content": "unknown"},
        {"tool_calls": [{}, {}]},
        {"content": "CLARIFY"},
    ],
)
def test_live_stop(
    monkeypatch: pytest.MonkeyPatch, msg: dict
) -> None:
    monkeypatch.setenv("OLLAMA_MODEL", "fake")
    monkeypatch.setattr(
        live, "post", lambda data: {"choices": [{"message": msg}]}
    )
    assert asyncio.run(live.local(("q",))) == "clarify"


def test_interactive(
    monkeypatch: pytest.MonkeyPatch,
    capsys: pytest.CaptureFixture[str],
) -> None:
    def stub(data: dict) -> dict:
        keep = "minutes from day" in data["messages"][1]["content"]
        name = "keep" if keep else "report"
        args = (
            '{"label":"review"}'
            if keep
            else '{"first_day":1,"metric":"minutes"}'
        )
        fn = {"name": name, "arguments": args}
        return {
            "choices": [
                {"message": {"tool_calls": [{"function": fn}]}}
            ]
        }

    answers = iter(["Show minutes and keep for review", "yes"])
    monkeypatch.setenv("OLLAMA_MODEL", "fake")
    monkeypatch.setattr(live, "post", stub)
    monkeypatch.setattr("builtins.input", lambda _: next(answers))
    asyncio.run(live.main())
    output = capsys.readouterr().out
    assert "loops 30" in output
    assert output.strip().endswith("saved")
