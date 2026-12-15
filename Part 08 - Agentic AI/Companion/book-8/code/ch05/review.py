from pydantic import BaseModel, ConfigDict, Field


class Proposal(BaseModel):
    model_config = ConfigDict(extra="forbid", strict=True)
    action: str
    book: str
    tokens: int = Field(ge=1)


def fake_model(action: str, book: str, tokens: int) -> Proposal:
    return Proposal(action=action, book=book, tokens=tokens)


def decide(p: Proposal, allowed: frozenset[str]) -> str:
    if p.action != "read":
        return "action denied"
    if p.book not in allowed:
        return "scope denied"
    if p.tokens > 200:
        return "budget denied"
    return "eligible"


if __name__ == "__main__":
    scope = frozenset({"notes"})
    for item in (
        fake_model("read", "notes", 200),
        fake_model("publish", "notes", 10),
        fake_model("read", "other", 20),
        fake_model("read", "notes", 201),
    ):
        print(decide(item, scope))
