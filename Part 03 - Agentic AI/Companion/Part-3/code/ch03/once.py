import sqlite3


def save(
    db: sqlite3.Connection, key: str, note: str
) -> int:
    with db:
        db.execute(
            "INSERT INTO notes(k, body) VALUES "
            "(?, ?) "
            "ON CONFLICT(k) DO NOTHING",
            (key, note),
        )
        row = db.execute(
            "SELECT id, body FROM notes WHERE k = ?",
            (key,),
        ).fetchone()
        if row[1] != note:
            raise ValueError("key already bound")
        return int(row[0])


if __name__ == "__main__":
    db = sqlite3.connect(":memory:")
    db.execute(
        "CREATE TABLE notes(id INTEGER PRIMARY KEY, "
        "k TEXT UNIQUE NOT NULL, body TEXT NOT NULL)"
    )
    print(
        save(db, "r7", "Ready"),
        save(db, "r7", "Ready"),
    )
    db.close()
