import sqlite3
from pathlib import Path

import pytest
from checkpoint import process


def test_commit(tmp_path: Path) -> None:
    db = tmp_path / "test.db"
    with pytest.raises(InterruptedError):
        process(db, "A", True)
    con = sqlite3.connect(db)
    assert con.execute("select count(*) from notes").fetchone() == (
        1,
    )
    assert process(db, "A") == process(db, "A") == process(db, "B")
    assert con.execute("select count(*) from notes").fetchone() == (
        6,
    )
    con.close()
