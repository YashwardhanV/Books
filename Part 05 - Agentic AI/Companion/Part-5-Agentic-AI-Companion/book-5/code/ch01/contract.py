from typing import Literal

from pydantic import BaseModel, ConfigDict, Field


class Reply(BaseModel):
    model_config = ConfigDict(
        strict=True, extra="forbid"
    )
    state: Literal["answer", "unknown"]
    text: str = Field(min_length=1, max_length=500)
    refs: list[str]


def fake(question: str) -> dict[str, object]:
    if question == "Atlas loan?":
        return dict(
            state="answer",
            text="14 days.",
            refs=["a2"],
        )
    return dict(
        state="unknown", text="No evidence.", refs=[]
    )


if __name__ == "__main__":
    reply = Reply.model_validate(fake("Atlas loan?"))
    print(reply.model_dump_json())
