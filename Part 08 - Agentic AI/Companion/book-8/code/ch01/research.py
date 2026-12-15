from pydantic import BaseModel, ConfigDict


class Card(BaseModel):
    model_config = ConfigDict(frozen=True)
    key: str
    line: str
    follows: str | None = None


def fake_model(question: str) -> str:
    if question == "Hello":
        return "greet"
    if question == "How long is a voice checkpoint kept?":
        return "voice"
    return "clarify"


def research(q: str, index: dict[str, Card]) -> str:
    plan = fake_model(q)
    if plan == "greet":
        return "Hello!"
    if plan != "voice":
        return "Which record do you mean?"
    first = index.get(plan)
    if not first or first.key != plan or not first.follows:
        return "Missing link"
    rule = index.get(first.follows)
    if not rule or rule.key != first.follows:
        return "No verified rule"
    if rule.key != "V2" or not rule.line.strip():
        return "No verified rule"
    return f"{rule.line} [{first.key}, {rule.key}]"


def cards() -> dict[str, Card]:
    return {
        "voice": Card(key="voice", line="See V2.", follows="V2"),
        "V2": Card(key="V2", line="Keep for 48 hours."),
        "T2": Card(key="T2", line="Keep for 7 days."),
    }


if __name__ == "__main__":
    data = cards()
    question = "How long is a voice checkpoint kept?"
    print(research("Hello", data))
    print(research(question, data))
    del data["V2"]
    print(research(question, data))
