import asyncio
import json
import runpy
import sqlite3
import sys
from collections.abc import Iterator
from contextlib import closing
from pathlib import Path

import httpx
import httpx2
import pymupdf
import pytest
from openai import AsyncOpenAI, OpenAI
from pydantic import ValidationError

ROOT = Path(__file__).parent
for chapter in ROOT.glob("ch??"):
    sys.path.insert(0, str(chapter))

import batch
import contract
import cost
import events
import grade
import live
import once
import pack
import pages
import prompt
import raw
import receipt
import relay
import retry
import rotate
import suite
import switch
import vision
import voice

OUTPUTS = {
    "01/raw": "Ready | in=31 out=2",
    "02/events": "['Re', 'ady']",
    "03/retry": "OK",
    "03/once": "1 1",
    "04/cost": "0.0036 108.00\n190 280 2400",
    "04/batch": "['A', 'B']",
    "05/prompt": (
        "04715643\n"
        "<passage>S2: x &lt; y &amp; z</passage>\n"
        "<question>Where is x?</question>"
    ),
    "05/grade": "(1, 0)\n(1, 3)",
    "06/contract": "Ready ['S2']",
    "06/receipt": "10525",
    "07/pack": "['S2', 'S3', 'S4']",
    "07/rotate": "[1, 0, 0]\n[0, 0, 1]",
    "08/pages": (
        "TOTAL INR 105.25 data:image/png;base64"
    ),
    "09/suite": "['absent', 'direct', 'other']",
}


@pytest.mark.parametrize("path", OUTPUTS)
def test_print(
    path: str,
    capsys: pytest.CaptureFixture[str],
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    monkeypatch.setenv("MODEL", "fixture")
    runpy.run_path(
        str(ROOT / f"ch{path}.py"),
        run_name="__main__",
    )
    assert (
        capsys.readouterr().out.strip()
        == OUTPUTS[path]
    )


def fake(req: httpx2.Request) -> httpx2.Response:
    assert req.url.path == "/v1/chat/completions"
    body = json.loads(req.content)
    content = body["messages"][-1]["content"]
    if isinstance(content, list):
        assert content[1]["image_url"][
            "url"
        ].startswith("data:")
        value = "TOTAL INR 105.25"
    elif len(body["messages"]) == 2:
        value = "S2"
    else:
        value = "Ready"
    item = {
        "index": 0,
        "finish_reason": "stop",
        "message": {
            "role": "assistant",
            "content": value,
        },
    }
    return httpx2.Response(
        200, json={"choices": [item]}
    )


@pytest.fixture
def client() -> Iterator[OpenAI]:
    with OpenAI(
        api_key="local",
        base_url="http://127.0.0.1:11434/v1/",
        http_client=httpx2.Client(
            transport=httpx2.MockTransport(fake)
        ),
    ) as obj:
        yield obj


def test_switch(client: OpenAI) -> None:
    assert (
        switch.read(switch.Chat(client, "fixture"))
        == "Ready"
    )


def test_raw_bad() -> None:
    with (
        httpx.Client(
            base_url="http://local.invalid/v1/",
            transport=httpx.MockTransport(
                lambda r: httpx.Response(503)
            ),
        ) as cli,
        pytest.raises(httpx.HTTPStatusError),
    ):
        raw.ask(cli, "x")


@pytest.mark.parametrize("done", [True, False])
def test_relay(done: bool) -> None:
    def wire(req: httpx2.Request) -> httpx2.Response:
        lines = events.frame("Ready", done)
        if done:
            lines += ["data: [DONE]", ""]
        return httpx2.Response(
            200,
            headers={
                "content-type": "text/event-stream"
            },
            content="\n".join(lines) + "\n",
        )

    async def check() -> list[str]:
        async with AsyncOpenAI(
            api_key="local",
            base_url="http://local.invalid/v1/",
            http_client=httpx2.AsyncClient(
                transport=httpx2.MockTransport(wire)
            ),
        ) as cli:
            return [
                s
                async for s in relay.feed(
                    cli, "fixture"
                )
            ]

    data = asyncio.run(check())
    assert data[0] == 'data: "Ready"\n\n'
    assert data[-1].startswith("event: done") == done
    assert b"EventSource" in relay.home().body
    assert (
        relay.demo().media_type == "text/event-stream"
    )


@pytest.mark.parametrize(
    "bad",
    [
        ["data: [DONE]", ""],
        events.frame("A", False),
        events.frame("A", True),
        ['data: {"error":{}}', ""],
    ],
)
def test_interrupted(bad: list[str]) -> None:
    with pytest.raises(ValueError):
        list(events.pieces(bad))


@pytest.mark.parametrize(
    "code,error",
    [
        (400, httpx.HTTPStatusError),
        (429, TimeoutError),
        (503, RuntimeError),
    ],
)
def test_budget(
    code: int, error: type[Exception]
) -> None:
    calls = []

    async def call() -> httpx.Response:
        calls.append(code)
        headers = (
            {"Retry-After": "50"}
            if code == 429
            else {}
        )
        return httpx.Response(
            code,
            request=httpx.Request(
                "POST", "http://test"
            ),
            headers=headers,
        )

    with pytest.raises(error):
        asyncio.run(retry.fetch(call, 2))
    assert len(calls) == (3 if code == 503 else 1)


def test_note() -> None:
    with closing(sqlite3.connect(":memory:")) as db:
        db.execute(
            "create table notes(id integer "
            "primary key,k text unique, body text)"
        )
        once.save(db, "one", "A")
        with pytest.raises(ValueError):
            once.save(db, "one", "B")
        assert db.execute(
            "select body from notes"
        ).fetchall() == [("A",)]


def test_units() -> None:
    with pytest.raises(ValueError):
        cost.price(1, 2, 3, (cost.D(1),) * 3)
    assert cost.p([5, 2, 3], 50) == 3
    with pytest.raises(ValueError):
        batch.join(["a"], [("a", "X"), ("a", "Y")])


def test_template() -> None:
    msg = prompt.prompt("</passage>", "ok")[-1][
        "content"
    ]
    assert msg.count("</passage>") == 1
    expected = iter(["S2", "UNKNOWN", "S3"])
    assert grade.score(
        lambda query: next(expected)
    ) == (3, 1)


def test_unknown() -> None:
    hints = []

    def bad(hint: str) -> str:
        hints.append(hint)
        return (
            '{"answer":"X","confidence":"supported",'
            '"sections_used":["S7"]}'
        )

    with pytest.raises(ValueError):
        contract.decode(bad, {"S1"})
    assert len(hints) == 2


def test_amount() -> None:
    for value in [2, "3", 3]:
        data = json.dumps(
            {
                "vendor": "K",
                "base_paise": 1,
                "tax_paise": 2,
                "total_paise": value,
                "evidence": "TOTAL INR 0.03",
            }
        )
        with pytest.raises(
            ValueError
            if value == 3
            else ValidationError
        ):
            receipt.check("TOTAL INR 0.30", data)


def test_context() -> None:
    with pytest.raises(ValueError):
        pack.select([], 500, 400, 200)
    assert rotate.probe(lambda row: "S2") == [1, 1, 1]


def test_image(
    client: OpenAI, tmp_path: Path
) -> None:
    image = tmp_path / "receipt.png"
    with pymupdf.open() as doc:
        page = doc.new_page(width=200, height=120)
        assert pages.inspect_page(page)[0] == ""
        page.get_pixmap().save(str(image))
    assert (
        vision.read(client, "fixture", image)
        == "TOTAL INR 105.25"
    )


def test_speech() -> None:
    class Stub:
        def transcribe(
            self, audio: str, *, fp16: bool
        ) -> dict:
            assert not fp16 and audio == "test.wav"
            return {"text": " Ready "}

    assert (
        voice.transcript(Stub(), "test.wav")
        == "Ready"
    )


def test_live(client: OpenAI) -> None:
    assert live.run(client, "fixture") == [
        "absent",
        "direct",
        "other",
    ]
    results = iter(
        ["S2", "UNKNOWN", "UNKNOWN", "S2", "S3"]
    )
    assert not suite.evaluate(
        lambda p, d: next(results), "v1.txt"
    )


def test_structured() -> None:
    import structured

    def handler(
        req: httpx2.Request,
    ) -> httpx2.Response:
        fmt = json.loads(req.content)[
            "response_format"
        ]
        assert fmt["type"] == "json_schema"
        assert (
            "sections_used"
            in fmt["json_schema"]["schema"][
                "required"
            ]
        )
        msg = {
            "role": "assistant",
            "content": json.dumps(
                {
                    "answer": "CPU",
                    "confidence": "supported",
                    "sections_used": ["S2"],
                }
            ),
        }
        choice = {
            "index": 0,
            "message": msg,
            "finish_reason": "stop",
        }
        return httpx2.Response(
            200, json={"choices": [choice]}
        )

    with OpenAI(
        api_key="local",
        base_url="http://local.invalid/v1/",
        http_client=httpx2.Client(
            transport=httpx2.MockTransport(handler)
        ),
    ) as cli:
        assert (
            structured.extract(cli, "fixture").answer
            == "CPU"
        )
