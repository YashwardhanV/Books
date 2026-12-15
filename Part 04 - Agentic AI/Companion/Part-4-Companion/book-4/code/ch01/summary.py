from typing import Literal

from pydantic import BaseModel, ConfigDict


class Event(BaseModel):
    model_config = ConfigDict(extra="forbid")
    seq: int
    book: str
    edition: Literal[1, 2] | None


class Snapshot(BaseModel):
    through: int
    choices: dict[str, int]


def roll(old: Snapshot, events: list[Event]) -> Snapshot:
    data = old.choices.copy()
    cursor = old.through
    for event in events:
        if event.seq != cursor + 1:
            raise ValueError("check the event range")
        if event.edition is None:
            data.pop(event.book, None)
        else:
            data[event.book] = event.edition
        cursor = event.seq
    return Snapshot(through=cursor, choices=data)


if __name__ == "__main__":
    old = Snapshot(through=4, choices={"Atlas": 1})
    changes = [
        Event(seq=5, book="Atlas", edition=2),
        Event(seq=6, book="Notes", edition=1),
        Event(seq=7, book="Notes", edition=None),
    ]
    new = roll(old, changes)
    print(new.through, new.choices)
    print(old.through, old.choices)
