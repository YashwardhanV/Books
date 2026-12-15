import json
from pathlib import Path
from typing import Any
from io import BytesIO
import pytest
import blind
import teacher
import local
from records import read
from rank import fit

DATA = Path(__file__).with_name("cards.jsonl")


def test_rank() -> None:
    w = fit([((0.6, 1.0), (0.9, 0.0)), ((0.5, 1.0), (0.8, 0.0))])
    assert [round(v, 3) for v in w] == [0.455, 1.817]
    assert 0.55 * w[0] + w[1] > 0.95 * w[0]


def test_groups(tmp_path: Path) -> None:
    rows = read(DATA)
    rows[-1].group = rows[0].group
    f = tmp_path / "bad.jsonl"
    f.write_text("\n".join(r.model_dump_json() for r in rows))
    with pytest.raises(ValueError):
        read(f)


def test_blind(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.setattr(blind, "choice", lambda x: True)
    f = tmp_path / "pairs"
    f.write_text(
        "\n".join(
            json.dumps(dict(key=r.key, base="A", trial="B"))
            for r in read(DATA)
            if r.split == "test"
        )
    )
    out = tmp_path / "sheet"
    blind.prepare(DATA, f, out, "test")
    review = out / "review.json"
    raw = json.loads(review.read_text())
    with pytest.raises(ValueError):
        blind.score(out)
    raw[0].update(
        left_mark="pass",
        right_mark="critical",
        reason="lost exception",
    )
    raw[1].update(
        left_mark="fail", right_mark="pass", reason="more specific"
    )
    review.write_text(json.dumps(raw))
    result = blind.score(out)
    assert (
        result["wins"]
        == result["losses"]
        == result["new_critical"]
        == 1
    )
    raw[1]["left"] = "changed"
    review.write_text(json.dumps(raw))
    with pytest.raises(ValueError):
        blind.score(out)


def test_teacher(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.setenv("LOCAL_MODEL", "fake")
    monkeypatch.setattr(
        teacher,
        "call",
        lambda url, model, prompt: {"answer": prompt},
    )
    out = tmp_path / "out"
    teacher.propose(DATA, out)
    assert [
        json.loads(line)["key"]
        for line in out.read_text().splitlines()
    ] == [r.key for r in read(DATA) if r.split == "train"]


def test_loopback(monkeypatch: pytest.MonkeyPatch) -> None:
    class Fake:
        def open(self, request: Any, timeout: int) -> BytesIO:
            assert json.loads(request.data)["model"] == "fake"
            text = json.dumps(dict(front="q", back="a"))
            return BytesIO(
                json.dumps(
                    {"choices": [{"message": {"content": text}}]}
                ).encode()
            )

    monkeypatch.setattr(local, "build_opener", lambda proxy: Fake())
    assert local.call("http://127.0.0.1:8000/v1", "fake", "text")[
        "valid_shape"
    ]
    with pytest.raises(ValueError):
        local.call("https://example.org", "fake", "x")
