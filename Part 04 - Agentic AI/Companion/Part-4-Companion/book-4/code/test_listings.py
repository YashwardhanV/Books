import json
import os
import re
import runpy
import sys
from pathlib import Path
from types import SimpleNamespace
from typing import Any

import httpx
import numpy as np
import psycopg
import pytest
from dotenv import load_dotenv
from openpyxl import Workbook

from ch01.summary import Event, Snapshot, roll
from ch01.window import Turn, fake_count, pack
from ch02.cosine import search, unit
from ch02.languages import FakeEncoder
from ch04.fusion import fuse
from ch05.slices import windows
from ch06.citations import verify
from ch08.plan import SAMPLE, compile_plan
from ch08.sheet import import_file

ROOT = Path(__file__).parent.resolve()
load_dotenv(ROOT / ".env")
EXPECTED = json.loads((ROOT / "expected.json").read_text("utf-8"))
DB = {
    "distance",
    "isolation",
    "indexes",
    "journal",
    "lexical",
    "sqlread",
}
LISTINGS = sorted(ROOT.glob("ch*/[a-z]*.py"))
QUOTE = {"key": "B", "start": 0, "end": 10, "quote": "640 tokens"}


class PairModel:
    def __init__(self, path: str, **kwargs: Any) -> None:
        assert Path(path).is_dir()
        assert kwargs["local_files_only"]
        assert not kwargs["trust_remote_code"]

    def predict(self, pairs: list[tuple[str, str]]) -> list[float]:
        return [float("reply" in text) for _, text in pairs]


def response(citation: dict[str, Any]) -> str:
    claim = {"text": "640 tokens", "sources": [citation]}
    return json.dumps(
        {"result": {"status": "answer", "claims": [claim]}}
    )


def fake_http(request: httpx.Request) -> httpx.Response:
    body = json.loads(request.content)
    assert request.url.host == "127.0.0.1"
    assert body["model"] == "test"
    if request.url.path == "/v1/embeddings":
        vectors = FakeEncoder().encode(body["input"])
        items = [
            {"index": i, "embedding": v.tolist()}
            for i, v in enumerate(vectors)
        ]
        return httpx.Response(200, json={"data": items[::-1]})
    assert request.url.path == "/v1/chat/completions"
    task = body["messages"][0]["content"]
    content = SAMPLE if "reading row" in task else response(QUOTE)
    result = {"choices": [{"message": {"content": content}}]}
    return httpx.Response(200, json=result)


def need_db() -> None:
    if not os.getenv("LAB_DSN"):
        pytest.skip("requires disposable LAB_DSN")


@pytest.mark.parametrize("script", LISTINGS, ids=lambda p: p.stem)
def test_listing(
    script: Path,
    monkeypatch: pytest.MonkeyPatch,
    capsys: pytest.CaptureFixture[str],
) -> None:
    name = script.stem
    if name in DB:
        need_db()
    monkeypatch.setattr(sys, "argv", [str(script)])
    monkeypatch.syspath_prepend(str(script.parent))
    for key in ("CHAT_MODEL", "EMBED_MODEL"):
        monkeypatch.setenv(key, "test")
    monkeypatch.setenv("RERANK_DIR", str(ROOT))
    monkeypatch.setitem(
        sys.modules,
        "sentence_transformers",
        SimpleNamespace(CrossEncoder=PairModel),
    )
    original = httpx.Client

    def factory(**kwargs: Any) -> httpx.Client:
        return original(
            transport=httpx.MockTransport(fake_http), **kwargs
        )

    monkeypatch.setattr(httpx, "Client", factory)
    runpy.run_path(str(script), run_name="__main__")
    output = capsys.readouterr().out.strip()
    if name == "indexes":
        lines = output.splitlines()
        assert len(lines) == 2
        for kind, line in zip(
            ["hnsw", "ivfflat"], lines, strict=True
        ):
            match = re.fullmatch(
                kind + r" (?:True|False) (\d+)/100 [\d.]+ ms", line
            )
            assert match and 0 <= int(match[1]) <= 100
    else:
        assert output == EXPECTED[name]


def test_no_missing_listings() -> None:
    assert {s.stem for s in LISTINGS} == set(EXPECTED)


def test_turn_boundary() -> None:
    turns = [Turn(user="x", reply="y")]
    assert pack(turns, 16, fake_count) == turns
    assert pack(turns, 15, fake_count) == []
    with pytest.raises(ValueError):
        pack(turns, 11, fake_count)


def test_gap() -> None:
    with pytest.raises(ValueError):
        roll(
            Snapshot(through=0, choices={}),
            [Event(seq=2, book="X", edition=1)],
        )


@pytest.mark.parametrize("value", [0.0, float("inf"), float("nan")])
def test_bad_vector(value: float) -> None:
    with pytest.raises(ValueError):
        unit(np.array([[value, 0.0]]))


def test_tie() -> None:
    assert search(np.ones((3, 2)), np.ones(2), 2) == [0, 1]
    assert fuse([["B", "B", "A"], ["A", "B"]]) == ["A", "B"]


@pytest.mark.parametrize(
    "size,overlap", [(1, 0), (2, 1), (8, 3), (3, 2)]
)
def test_offsets(size: int, overlap: int) -> None:
    text = "  one   two\nतीन  four five  "
    rows = list(windows(text, size, overlap))
    assert rows[-1][1] == len(text.rstrip())
    assert all(text[a:b] == v for a, b, v in rows)
    assert len(set(a for a, _, _ in rows)) == len(rows)


def test_no_stride() -> None:
    with pytest.raises(ValueError):
        list(windows("abc", 1, 1))


@pytest.mark.parametrize(
    "bad",
    [
        {"key": "outside"},
        {"start": -1},
        {"end": 11},
        {"quote": "320 tokens"},
        {"start": 10},
        {"url": "invented"},
    ],
)
def test_bad_citation(bad: dict[str, Any]) -> None:
    with pytest.raises(ValueError):
        verify(response(QUOTE | bad), {"B": "640 tokens"})


@pytest.mark.parametrize(
    "bad",
    [
        {"book": "Other"},
        {"metric": "median"},
        {"stop": "2026-12-01"},
        {"start": "2025-12-01"},
        {"extra": "text"},
        {"start": "yesterday"},
    ],
)
def test_invalid_plan(bad: dict[str, str]) -> None:
    with pytest.raises(ValueError):
        compile_plan(json.dumps(json.loads(SAMPLE) | bad))


def test_pinned_query() -> None:
    sql, args = compile_plan(SAMPLE)
    assert "sum(minutes)" in sql and args[0] not in sql
    sql, _ = compile_plan(SAMPLE.replace("minutes", "sessions"))
    assert sql.count("count(*)") == 2


@pytest.mark.parametrize("case", ["formula", "duplicate", "date"])
def test_sheet_rejects(tmp_path: Path, case: str) -> None:
    book = Workbook()
    sheet = book.active
    sheet.title = "Sessions"
    sheet.append(["session_id", "book", "day", "minutes"])
    sheet.append([1, "Atlas", "2026-12-01", 30])
    sheet.append(
        [
            1 if case == "duplicate" else 2,
            "Atlas",
            "01/12/2026" if case == "date" else "2026-12-02",
            "=1+1" if case == "formula" else 12,
        ]
    )
    path = tmp_path / "bad.xlsx"
    book.save(path)
    with pytest.raises(ValueError):
        import_file(path)


def test_privileges(monkeypatch: pytest.MonkeyPatch) -> None:
    need_db()
    monkeypatch.syspath_prepend(str(ROOT / "ch08"))
    from ch08.sqlread import SETUP

    with psycopg.connect(os.environ["LAB_DSN"]) as db:
        with db.transaction(force_rollback=True):
            db.execute(SETUP)
            db.execute("SET LOCAL ROLE lab8_reader")
            for name, verb, expected in [
                ("reading", "SELECT", True),
                ("reading", "UPDATE", False),
                ("log", "SELECT", False),
                ("log", "INSERT", False),
            ]:
                row = db.execute(
                    "SELECT has_table_privilege(%s, %s)",
                    ("lab8." + name, verb),
                ).fetchone()
                assert row == (expected,)
