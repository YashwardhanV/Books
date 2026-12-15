import os

import psycopg
from dotenv import load_dotenv
from plan import SAMPLE, compile_plan

SETUP = """
CREATE ROLE lab8_reader NOLOGIN NOBYPASSRLS;
CREATE SCHEMA lab8;
CREATE TABLE lab8.log (
    session_id int PRIMARY KEY,
    book text NOT NULL,
    day date NOT NULL,
    minutes int NOT NULL CHECK (minutes >= 0)
);
INSERT INTO lab8.log VALUES
    (1, 'Atlas', '2026-12-01', 25),
    (2, 'Atlas', '2026-12-07', 35),
    (3, 'Relay', '2026-12-02', 50),
    (4, 'Atlas', '2026-12-08', 90);
CREATE VIEW lab8.reading AS
    SELECT book, day, minutes FROM lab8.log;
GRANT USAGE ON SCHEMA lab8 TO lab8_reader;
GRANT SELECT ON lab8.reading TO lab8_reader;
"""

CLEANUP = """
DROP VIEW lab8.reading;
DROP TABLE lab8.log;
DROP SCHEMA lab8;
DROP ROLE lab8_reader;
"""


def report(db: psycopg.Connection, raw: str) -> str:
    sql, args = compile_plan(raw)
    with db.transaction():
        db.execute("SET TRANSACTION READ ONLY")
        db.execute("SET LOCAL ROLE lab8_reader")
        db.execute("SET LOCAL statement_timeout = '1500ms'")
        db.execute("SET LOCAL search_path = pg_catalog")
        count, result = db.execute(sql, args).fetchone()
        if not count:
            return "no matching rows"
        return f"{count} rows, result {result}"


if __name__ == "__main__":
    load_dotenv()
    with psycopg.connect(
        os.environ["LAB_DSN"], autocommit=True
    ) as db:
        with db.transaction():
            db.execute(SETUP)
        try:
            print(report(db, SAMPLE))
            print(report(db, SAMPLE.replace("12-", "11-")))
        finally:
            with db.transaction():
                db.execute(CLEANUP)
