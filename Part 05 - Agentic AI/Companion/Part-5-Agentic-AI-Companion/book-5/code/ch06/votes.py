import sqlite3


def vote(
    db: sqlite3.Connection,
    actor: str,
    turn: str,
    value: int,
) -> None:
    with db:
        db.execute(
            """INSERT INTO votes VALUES (?, ?, ?)
            ON CONFLICT(actor, turn)
            DO UPDATE SET score = excluded.score""",
            (actor, turn, value),
        )


def connect(path: str) -> sqlite3.Connection:
    db = sqlite3.connect(path)
    db.execute("""CREATE TABLE IF NOT EXISTS votes(
        actor TEXT NOT NULL, turn TEXT NOT NULL,
        score INTEGER NOT NULL CHECK (score IN (0,1)),
        PRIMARY KEY(actor, turn))""")
    return db


if __name__ == "__main__":
    db = connect(":memory:")
    for value in (1, 1, 0):
        vote(db, "reader", "t7", value)
    print(
        db.execute("SELECT * FROM votes").fetchall()
    )
    db.close()
