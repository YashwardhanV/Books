from collections.abc import Callable
from typing import Literal, Self

from pydantic import (
    BaseModel,
    ConfigDict,
    Field,
    ValidationError,
    model_validator,
)


class Answer(BaseModel):
    model_config = ConfigDict(
        strict=True, extra="forbid"
    )
    answer: str = Field(min_length=1, max_length=600)
    confidence: Literal["supported", "uncertain"]
    sections_used: list[str] = Field(max_length=4)

    @model_validator(mode="after")
    def coherent(self) -> Self:
        refs = self.sections_used
        if (
            len(set(refs)) != len(refs)
            or not self.answer.strip()
        ):
            raise ValueError(
                "blank answer or duplicate"
            )
        if self.confidence == "supported":
            if not refs:
                raise ValueError("missing evidence")
        elif refs or self.answer != "UNKNOWN":
            raise ValueError("bad abstention")
        return self


def decode(
    call: Callable[[str], str], allowed: set[str]
) -> Answer:
    feedback = ""
    for _ in range(2):
        raw = call(feedback)
        try:
            item = Answer.model_validate_json(raw)
        except ValidationError:
            feedback = (
                "Follow the supplied answer schema."
            )
            continue
        if set(item.sections_used) <= allowed:
            return item
        feedback = (
            "Use only supplied IDs or return UNKNOWN."
        )
    raise ValueError("no valid answer")


if __name__ == "__main__":
    values = iter(
        [
            '{"answer":"Ready"}',
            (
                '{"answer":"Ready",'
                '"confidence":"supported",'
                '"sections_used":["S2"]}'
            ),
        ]
    )
    result = decode(lambda hint: next(values), {"S2"})
    print(result.answer, result.sections_used)
