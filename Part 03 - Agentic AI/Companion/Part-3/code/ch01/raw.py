import json
import os

import httpx
from dotenv import load_dotenv


def fake(req: httpx.Request) -> httpx.Response:
    body = json.loads(req.content)
    assert body["messages"][-1]["role"] == "user"
    choice = {
        "message": {"content": "Ready"},
        "finish_reason": "stop",
    }
    counts = {
        "prompt_tokens": 31,
        "completion_tokens": 2,
    }
    return httpx.Response(
        200,
        json={"choices": [choice], "usage": counts},
    )


def ask(client: httpx.Client, model: str) -> str:
    data = {
        "model": model,
        "messages": [
            {
                "role": "system",
                "content": "One word only.",
            },
            {
                "role": "user",
                "content": "Reply Ready.",
            },
        ],
        "temperature": 0,
        "max_tokens": 32,
        "stream": False,
    }
    res = client.post("/chat/completions", json=data)
    res.raise_for_status()
    body = res.json()
    first = body["choices"][0]
    text = first["message"].get("content")
    if first["finish_reason"] != "stop" or not text:
        raise ValueError("incomplete answer")
    usage = body.get("usage") or {}
    return (
        f"{text} | "
        f"in={usage.get('prompt_tokens', '?')}"
        f" out={usage.get('completion_tokens', '?')}"
    )


if __name__ == "__main__":
    load_dotenv()
    model = os.getenv("MODEL") or "fixture"
    wire = httpx.MockTransport(fake)
    with httpx.Client(
        base_url="http://127.0.0.1:11434/v1",
        transport=wire
        if model == "fixture"
        else None,
        timeout=30,
    ) as client:
        print(ask(client, model))
