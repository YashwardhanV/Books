import asyncio
import json
from typing import Literal

from pydantic import BaseModel, ConfigDict, Field


class Find(BaseModel):
    model_config = ConfigDict(extra="forbid", strict=True)
    term: str = Field(min_length=1, max_length=40)
    limit: int = Field(default=2, ge=1, le=3)


def describe() -> dict:
    return {
        "type": "function",
        "function": {
            "name": "find_topics",
            "description": "Find chapter IDs by exact topic.",
            "parameters": Find.model_json_schema(),
        },
    }


def fake_model(history: list[dict], tool: dict) -> dict:
    if history[-1]["role"] == "tool":
        return {
            "role": "assistant",
            "content": " / ".join(
                row["content"]
                for row in history
                if row["role"] == "tool"
            ),
        }
    name = tool["function"]["name"]
    calls = [
        {
            "id": key,
            "type": "function",
            "function": {
                "name": name,
                "arguments": json.dumps({"term": word}),
            },
        }
        for key, word in [("a", "loops"), ("b", "plans")]
    ]
    return {"role": "assistant", "tool_calls": calls}


async def read(call: dict) -> dict:
    fn = call["function"]
    if fn["name"] != "find_topics":
        raise ValueError("unknown tool")
    args = Find.model_validate_json(fn["arguments"])
    await asyncio.sleep(0)
    index = {"loops": ["C2", "C5"], "plans": ["C5"]}
    hits = index.get(args.term, [])[: args.limit]
    return {
        "role": "tool",
        "tool_call_id": call["id"],
        "content": ",".join(hits) or "no matches",
    }


def check(
    calls: list[dict],
    mode: Literal["auto", "required", "find_topics"],
) -> None:
    if not calls and mode != "auto":
        raise ValueError("missing call")
    ids = [c["id"] for c in calls]
    if len(set(ids)) != len(ids) or len(ids) > 3:
        raise ValueError("invalid batch")
    if mode == "find_topics" and any(
        c["function"]["name"] != mode for c in calls
    ):
        raise ValueError("wrong tool")


async def main() -> None:
    history = [{"role": "user", "content": "loops and plans?"}]
    tool = describe()
    print(tool["function"]["parameters"]["required"])
    request = fake_model(history, tool)
    calls = request["tool_calls"]
    check(calls, "required")
    history.append(request)
    results = await asyncio.gather(*(read(c) for c in calls))
    history.extend(results)
    for row in results:
        print(row["tool_call_id"], row["content"])
    print(fake_model(history, tool)["content"])


if __name__ == "__main__":
    asyncio.run(main())
