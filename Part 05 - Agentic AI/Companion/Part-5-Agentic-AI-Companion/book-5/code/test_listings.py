import asyncio
import json
import os
import sqlite3
import subprocess
import sys
from pathlib import Path

import httpx
import jwt
import pytest
import yaml
from fastapi.testclient import TestClient
from pydantic import ValidationError
from streamlit.testing.v1 import AppTest

root = Path(__file__).resolve().parent
expected = json.loads(
    (root / "expected.json").read_text()
)
for folder in sorted(root.glob("ch??")):
    sys.path.insert(0, str(folder))


@pytest.mark.parametrize("path", list(expected))
def test_listing(path: str) -> None:
    result = subprocess.run(
        [sys.executable, str(root / path)],
        text=True,
        capture_output=True,
        timeout=30,
        check=True,
        env={**os.environ, "LAB_RELEASE": "dev"},
    )
    assert result.stdout.strip() == expected[path]


def test_listing_coverage() -> None:
    files = {
        str(p.relative_to(root))
        for p in root.glob("ch??/*.py")
    }
    assert files == set(expected) | {
        "ch06/chat.py",
        "ch03/local.py",
    }


def test_contract() -> None:
    from contract import Reply

    with pytest.raises(ValidationError):
        Reply.model_validate(
            dict(state="answer", text="x", refs=[1])
        )


@pytest.mark.parametrize(
    "text", ["114 days.", "14 days extra", "₹14"]
)
def test_bad_text(
    text: str, monkeypatch: pytest.MonkeyPatch
) -> None:
    import test_golden

    def fake(q: str) -> dict[str, object]:
        return dict(
            state="answer", text=text, refs=["a2"]
        )

    monkeypatch.setattr(test_golden, "fake", fake)
    with pytest.raises(AssertionError):
        test_golden.test_case(
            "Atlas loan?", "answer", ["a2"]
        )


def test_math() -> None:
    from metrics import wilson
    from paired import exact

    assert exact(0, 0) == 1
    assert exact(0, 6) == 0.03125
    assert wilson(0, 10)[1] == pytest.approx(
        0.27754, abs=1e-4
    )
    with pytest.raises(ValueError):
        wilson(0, 0)


def test_local(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    import local

    def fake(
        url: str,
        timeout: int,
        json: dict[str, object],
    ) -> httpx.Response:
        assert url.startswith(
            "http://127.0.0.1:11434/"
        )
        assert json["model"] == "demo"
        msg = {
            "content": '{"label":"pass","quote":"14 days"}'
        }
        return httpx.Response(
            200,
            json={"choices": [{"message": msg}]},
            request=httpx.Request("POST", url),
        )

    monkeypatch.setattr(httpx, "post", fake)
    monkeypatch.setenv("OLLAMA_MODEL", "demo")
    assert (
        local.grade(
            "14 days", "Two weeks", local.local
        )
        == "pass"
    )


def test_bad_judge() -> None:
    from judge import grade

    with pytest.raises(ValidationError):
        grade("14 days", "x", lambda a, b: "{}")


def test_rank() -> None:
    from ranks import scores

    assert scores({"a", "b"}, ["a", "a", "b"], 2) == (
        0.5,
        1.0,
    )
    with pytest.raises(ValueError):
        scores(set(), [], 3)


def test_expiry() -> None:
    import auth

    data = dict(
        iss=auth.issuer,
        aud=auth.audience,
        sub="x",
        iat=1,
        exp=2,
    )
    token = jwt.encode(
        data, auth.key, algorithm="HS256"
    )
    with pytest.raises(jwt.ExpiredSignatureError):
        auth.principal("Bearer " + token)


def test_deadline() -> None:
    import events

    async def collect() -> list[str]:
        return [
            s async for s in events.stream("slow")
        ]

    assert asyncio.run(collect()) == [
        events.frame("error", "timeout")
    ]


def test_wire() -> None:
    import events
    from consume import consume

    events.last.clear()
    with TestClient(events.app) as c:
        r = c.post(
            "/read",
            json={"question": "Loan?"},
            headers={
                "Authorization": "Bearer "
                + events.issue()
            },
        )
        assert r.status_code == 200
        assert consume(r.iter_lines()) == (
            "14 days",
            ["a2"],
            "complete",
        )
    assert consume(
        events.frame("error", "timeout").splitlines()
    ) == ("", [], "failed")


def test_ui(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    path = tmp_path / "vote.db"
    monkeypatch.setenv("VOTE_DB", str(path))
    page = AppTest.from_file(
        str(root / "ch06/chat.py"), default_timeout=15
    ).run()
    page.chat_input[0].set_value("Atlas loan?").run()
    assert not page.exception
    assert (
        page.session_state["turns"][0][2]
        == "14 days."
    )
    assert "a2" in page.caption[0].value
    page.run()
    assert len(page.session_state["turns"]) == 1
    page.chat_input[0].set_value("Price?").run()
    assert (
        page.session_state["turns"][1][2]
        == "No evidence."
    )
    assert not page.exception


def test_votes() -> None:
    from votes import connect, vote

    db = connect(":memory:")
    with pytest.raises(sqlite3.IntegrityError):
        vote(db, "reader", "t", 2)
    db.close()


def test_compose() -> None:
    spec = yaml.safe_load(
        (root / "ch07/compose.yaml").read_text()
    )
    services = spec["services"]
    assert set(services) == {"db", "app", "model"}
    assert all(
        "healthcheck" in s for s in services.values()
    )
    assert all(
        "ports" not in services[s]
        for s in ["model", "db"]
    )


def test_workflow() -> None:
    spec = yaml.safe_load(
        (root / "ch08/deploy.yaml").read_text()
    )
    assert (
        spec["jobs"]["request"]["needs"] == "verify"
    )
    assert spec["permissions"] == {"contents": "read"}


def test_release() -> None:
    from release import Report, decision

    with pytest.raises(ValueError):
        decision(
            Report(
                total=5,
                passed=6,
                leaks=0,
                unresolved=0,
            )
        )
    assert (
        decision(
            Report(
                total=50,
                passed=49,
                leaks=0,
                unresolved=1,
            )
        )
        == "hold"
    )
