from datetime import date

from pydantic import BaseModel


class Rule(BaseModel):
    key: str
    subject: str
    until: date
    tokens: int | None


def decide(rows: list[Rule], subject: str, day: date) -> str:
    matching = [r for r in rows if r.subject == subject]
    if not matching:
        return "unknown"
    fresh = [r for r in matching if r.until >= day]
    if not fresh:
        return "stale"
    known = [r for r in fresh if r.tokens is not None]
    values = {r.tokens for r in known}
    if len(values) > 1:
        return "conflict"
    if not known:
        return "unknown"
    return f"{known[0].tokens} tokens [{known[0].key}]"


if __name__ == "__main__":
    day = date(2026, 12, 14)
    a = Rule(key="A", subject="reply", until=day, tokens=640)
    b = Rule(key="B", subject="reply", until=day, tokens=320)
    for pool in ([], [a], [a, b]):
        print(decide(pool, "reply", day))
    print(decide([a], "reply", date(2026, 12, 15)))
