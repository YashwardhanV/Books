import sqlite3
from contextlib import closing
from pathlib import Path
from tempfile import TemporaryDirectory

PAGES = ("A", "B", "C")


class FakeModel:
    def label(self, page: str) -> str:
        return "note-" + page


def process(db: Path, job: str, crash: bool = False) -> list[str]:
    with closing(sqlite3.connect(db, timeout=3)) as con:
        con.execute(
            "CREATE TABLE IF NOT EXISTS notes("
            "job TEXT, i INTEGER, value TEXT,"
            "PRIMARY KEY(job,i))"
        )
        for i, page in enumerate(PAGES):
            key = (job, i)
            seen = con.execute(
                "SELECT 1 FROM notes WHERE job=? AND i=?", key
            ).fetchone()
            if seen:
                continue
            value = FakeModel().label(page)
            with con:
                con.execute(
                    "INSERT OR IGNORE INTO notes VALUES(?,?,?)",
                    (*key, value),
                )
            if crash and i == 0:
                raise InterruptedError("after commit")
        rows = con.execute(
            "SELECT value FROM notes WHERE job=? ORDER BY i",
            (job,),
        )
        return [r[0] for r in rows]


if __name__ == "__main__":
    with TemporaryDirectory() as tmp:
        db = Path(tmp) / "work.db"
        try:
            process(db, "J7", crash=True)
        except InterruptedError as error:
            print(error)
        print(process(db, "J7"))
        print(process(db, "J7"))
