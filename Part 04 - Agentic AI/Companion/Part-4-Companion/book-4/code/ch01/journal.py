import os

import psycopg
from dotenv import load_dotenv

DDL = """
CREATE TEMP TABLE sessions (
  owner_id int, sid text, last_seq int DEFAULT 0,
  PRIMARY KEY (owner_id, sid)
);
CREATE TEMP TABLE turns (
  owner_id int, sid text, seq int,
  request_id text NOT NULL, prompt text NOT NULL,
  reply text NOT NULL,
  PRIMARY KEY (owner_id, sid, seq),
  UNIQUE (owner_id, sid, request_id),
  FOREIGN KEY (owner_id, sid)
    REFERENCES sessions (owner_id, sid)
);
"""


def append(
    db: psycopg.Connection,
    key: tuple[int, str],
    rid: str,
    prompt: str,
    reply: str,
) -> int:
    with db.transaction():
        db.execute(
            "INSERT INTO sessions(owner_id,sid) VALUES(%s,%s) "
            "ON CONFLICT DO NOTHING",
            key,
        )
        where = " WHERE owner_id=%s AND sid=%s"
        db.execute(
            "SELECT 1 FROM sessions" + where + " FOR UPDATE",
            key,
        )
        row = db.execute(
            "SELECT seq,prompt FROM turns"
            + where
            + " AND request_id=%s",
            (*key, rid),
        ).fetchone()
        if row:
            if row[1] != prompt:
                raise ValueError("request ID reused")
            return row[0]
        seq = db.execute(
            "UPDATE sessions SET last_seq=last_seq+1"
            + where
            + " RETURNING last_seq",
            key,
        ).fetchone()[0]
        db.execute(
            "INSERT INTO turns VALUES(%s,%s,%s,%s,%s,%s)",
            (*key, seq, rid, prompt, reply),
        )
        return seq


if __name__ == "__main__":
    load_dotenv()
    with psycopg.connect(os.environ["LAB_DSN"]) as db:
        db.execute(DDL)
        db.commit()
        for rid in ("a", "a", "b"):
            print(append(db, (7, "study"), rid, "Why?", "X"))
