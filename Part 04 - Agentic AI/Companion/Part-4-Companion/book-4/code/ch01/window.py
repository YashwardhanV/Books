from collections.abc import Callable

from pydantic import BaseModel, ConfigDict


class Turn(BaseModel):
    model_config = ConfigDict(frozen=True)
    user: str
    reply: str


def pack(
    history: list[Turn],
    limit: int,
    cost: Callable[[list[Turn]], int],
) -> list[Turn]:
    kept: list[Turn] = []
    if cost(kept) > limit:
        raise ValueError("fixed input too large")
    for turn in reversed(history):
        candidate = [turn, *kept]
        if cost(candidate) > limit:
            break
        kept = candidate
    return kept


def fake_count(turns: list[Turn]) -> int:
    return 12 + sum(
        2 + len(t.user.split()) + len(t.reply.split())
        for t in turns
    )


if __name__ == "__main__":
    turns = [
        Turn(user="Pick edition", reply="First"),
        Turn(user="Actually use second", reply="OK"),
        Turn(user="Which chapter", reply="Four"),
    ]
    kept = pack(turns, 24, fake_count)
    print([t.user for t in kept])
    print(fake_count(kept))
