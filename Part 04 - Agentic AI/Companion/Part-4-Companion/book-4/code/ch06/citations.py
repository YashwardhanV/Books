from typing import Annotated, Literal

from pydantic import BaseModel, ConfigDict, Field


class Strict(BaseModel):
    model_config = ConfigDict(extra="forbid", strict=True)


class Citation(Strict):
    key: str
    start: int = Field(ge=0)
    end: int = Field(gt=0)
    quote: str = Field(min_length=1)


class Claim(Strict):
    text: str = Field(min_length=1)
    sources: list[Citation] = Field(min_length=1)


class Answer(Strict):
    status: Literal["answer"]
    claims: list[Claim] = Field(min_length=1)


class Decline(Strict):
    status: Literal["unknown", "conflict", "stale"]


class Result(Strict):
    result: Annotated[
        Answer | Decline, Field(discriminator="status")
    ]


def verify(raw: str, visible: dict[str, str]) -> list[str]:
    result = Result.model_validate_json(raw).result
    if isinstance(result, Decline):
        return [result.status]
    keys: list[str] = []
    for claim in result.claims:
        if not claim.text.strip():
            raise ValueError("empty claim")
        for c in claim.sources:
            text = visible.get(c.key)
            if text is None or not 0 <= c.start < c.end <= len(
                text
            ):
                raise ValueError("unknown source or invalid span")
            if (
                not c.quote.strip()
                or text[c.start : c.end] != c.quote
            ):
                raise ValueError("quotation mismatch")
            keys.append(c.key)
    return keys


if __name__ == "__main__":
    source = {"B": "Reserve 640 tokens for the answer."}
    raw = """
    {"result":{"status":"answer","claims":[{
      "text":"The example reserves 640 tokens.",
      "sources":[{"key":"B","start":8,"end":18,
                  "quote":"640 tokens"}]
    }]}}
    """
    print(verify(raw, source))
    print(verify('{"result":{"status":"unknown"}}', source))
