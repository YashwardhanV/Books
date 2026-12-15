import os

import httpx
from dotenv import load_dotenv
from plan import compile_plan

SCHEMA = """
Each reading row is one completed session for one book.
Allowed book names are Atlas and Relay.
Metric minutes means total reading time in minutes.
Metric sessions means number of rows.
Return JSON with metric, book, start, stop.
Use ISO dates. Start is included. Stop is excluded.
If ambiguous or unsupported return {"status":"clarify"}.
"""


def translate(client: httpx.Client, model: str, q: str) -> str:
    reply = client.post(
        "/v1/chat/completions",
        json={
            "model": model,
            "messages": [
                {"role": "system", "content": SCHEMA},
                {"role": "user", "content": q},
            ],
            "response_format": {"type": "json_object"},
            "stream": False,
        },
    )
    reply.raise_for_status()
    return reply.json()["choices"][0]["message"]["content"]


if __name__ == "__main__":
    load_dotenv()
    question = "Atlas minutes, 1 to 7 December 2026 inclusive?"
    with httpx.Client(
        base_url="http://127.0.0.1:11434",
        timeout=60,
        trust_env=False,
    ) as client:
        raw = translate(client, os.environ["CHAT_MODEL"], question)
    try:
        _, params = compile_plan(raw)
        print(*(str(p) for p in params))
    except ValueError:
        print("needs review")
