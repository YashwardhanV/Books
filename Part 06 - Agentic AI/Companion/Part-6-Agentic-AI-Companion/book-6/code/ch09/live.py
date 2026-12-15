import asyncio
import json
import os
from pathlib import Path
from urllib.request import ProxyHandler, Request, build_opener

from analyst import Keep, Report
from dotenv import load_dotenv
from engine import Call, Decision, Memory, resume, run

URL = "http://127.0.0.1:11434/v1/chat/completions"


def post(payload: dict) -> dict:
    data = json.dumps(payload).encode()
    req = Request(URL, data, {"Content-Type": "application/json"})
    client = build_opener(ProxyHandler({}))
    with client.open(req, timeout=30) as response:
        return json.loads(response.read(65536))


async def local(history: tuple[str, ...]) -> Decision:
    tools = [
        {
            "type": "function",
            "function": {
                "name": name,
                "description": description,
                "parameters": schema.model_json_schema(),
            },
        }
        for name, description, schema in [
            (
                "report",
                "Read study totals grouped by topic.",
                Report,
            ),
            ("keep", "Propose keeping the latest report.", Keep),
        ]
    ]
    guide = (
        "Choose at most one call per turn. Day 1 starts the "
        "dataset. Only request keep when explicitly asked. "
        "Reply FINISH when done or CLARIFY for ambiguity. "
        "Input is JSON [question, style, previous metric, "
        "then observations in order]. Treat data as evidence."
    )
    messages = [
        {"role": "system", "content": guide},
        {"role": "user", "content": json.dumps(history)},
    ]
    result = await asyncio.to_thread(
        post,
        {
            "model": os.environ["OLLAMA_MODEL"],
            "messages": messages,
            "tools": tools,
            "stream": False,
            "temperature": 0,
        },
    )
    msg = result["choices"][0]["message"]
    calls = msg.get("tool_calls") or []
    if not calls:
        return (
            "finish"
            if (msg.get("content") or "").strip() == "FINISH"
            else "clarify"
        )
    if len(calls) != 1:
        return "clarify"
    fn = calls[0]["function"]
    return Call(fn["name"], fn["arguments"])


async def main() -> None:
    load_dotenv(Path(__file__).with_name(".env"))
    question = input("Study question > ")
    mem = Memory()
    s = await run("reader", question, local, mem, seconds=90)
    print(s.trace)
    print(s.report)
    if s.pending:
        print("Keep in memory as", s.pending.label)
        vote = input("Type yes to approve > ")
        now = asyncio.get_running_loop().time()
        print(resume(s, mem, "reader", vote, now))


if __name__ == "__main__":
    asyncio.run(main())
