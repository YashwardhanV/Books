import sqlite3
from typing import Literal

from pydantic import BaseModel, ConfigDict


class Vote(BaseModel):
    model_config = ConfigDict(extra="forbid", strict=True)
    event: int
    consent: bool
    topic: Literal["voice", "text"]


def accept(db: sqlite3.Connection, vote: Vote) -> None:
    topic = vote.topic if vote.consent else "withheld"
    with db:
        db.execute(
            "INSERT INTO cases VALUES (?, ?, 'pending') "
            "ON CONFLICT(id) DO NOTHING",
            (vote.event, topic),
        )


def fake_model(release: int) -> str:
    return "48 h" if release == 2 else "7 d"


def queue() -> sqlite3.Connection:
    db = sqlite3.connect(":memory:")
    db.execute(
        "CREATE TABLE cases("
        "id INTEGER PRIMARY KEY, topic TEXT, state TEXT)"
    )
    return db


def demo() -> None:
    db = queue()
    for n, allowed in [(1, True), (1, True), (2, False)]:
        accept(db, Vote(event=n, consent=allowed, topic="voice"))
    for row in db.execute("SELECT * FROM cases ORDER BY id"):
        print(*row)
    expected = "48 h"
    for version in (1, 2):
        print(version, fake_model(version) == expected)
    db.close()


if __name__ == "__main__":
    demo()
