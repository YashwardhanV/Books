from pydantic import BaseModel, ConfigDict


class Record(BaseModel):
    model_config = ConfigDict(
        frozen=True, strict=True, extra="forbid"
    )


class Evidence(Record):
    key: str
    quote: str
    active: bool


class FakeModel:
    def __init__(self, choice: str) -> None:
        self.choice = choice

    def select(self, cards: list[Evidence]) -> str:
        return self.choice


def answer(cards: list[Evidence], model: FakeModel) -> str:
    current = [c for c in cards if c.active]
    if len(current) != 1:
        return "refer"
    card = current[0]
    if model.select(current) != card.key:
        return "refer"
    return f"{card.quote} [{card.key}]"


def main() -> None:
    cards = [Evidence(key="R4", quote="14 days", active=True)]
    for choice in ("R4", "OLD"):
        print(answer(cards, FakeModel(choice)))
    print(answer(cards + cards, FakeModel("R4")))


if __name__ == "__main__":
    main()
