from html import escape
from typing import Literal

from pydantic import BaseModel, ConfigDict, ValidationError


class Choice(BaseModel):
    model_config = ConfigDict(extra="forbid", strict=True)
    action: Literal["quote"]
    key: str


def fake_model(name: str) -> dict[str, str]:
    return {"action": "quote", "key": name}


def render(
    proposal: dict[str, str],
    visible: dict[str, str],
) -> tuple[str, str]:
    try:
        pick = Choice.model_validate(proposal)
    except ValidationError:
        return "invalid", ""
    if pick.key not in visible:
        return "denied", ""
    excerpt = visible[pick.key]
    if not 1 <= len(excerpt) <= 120:
        return "size", ""
    return "ok", escape(excerpt)


if __name__ == "__main__":
    rows = {"V2": "Keep <48h> & review."}
    for request in (
        fake_model("V2"),
        fake_model("private"),
        {"action": "send", "key": "V2"},
    ):
        status, text = render(request, rows)
        print(status, text or "-")
