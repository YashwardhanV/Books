from collections.abc import Callable
from typing import Literal

from pydantic import (
    BaseModel,
    ConfigDict,
    ValidationError,
)


class Plan(BaseModel):
    model_config = ConfigDict(extra="forbid")
    track: Literal["voice", "typed"]


def fake(question: str) -> str:
    if "voice" in question:
        return '{"track":"voice"}'
    return '{"track":"unknown"}'


def route(
    text: str, call: Callable[[str], str]
) -> str:
    for attempt in (1, 2):
        try:
            raw = call(text)
        except TimeoutError:
            print("timeout", attempt)
            continue
        try:
            plan = Plan.model_validate_json(raw)
        except ValidationError:
            return "clarify"
        return {"voice": "V2", "typed": "T2"}[
            plan.track
        ]
    return "unavailable"


if __name__ == "__main__":
    print(route("voice checkpoint", fake))
    print(route("checkpoint", fake))
