import os

import psycopg
from dotenv import load_dotenv

SETUP = """
CREATE ROLE lab4_viewer NOLOGIN NOBYPASSRLS;
CREATE SCHEMA lab4;
GRANT USAGE ON SCHEMA lab4 TO lab4_viewer;
CREATE TABLE lab4.pages (
  id int PRIMARY KEY, owner_id int NOT NULL,
  edition int NOT NULL, v vector(2) NOT NULL
);
INSERT INTO lab4.pages VALUES
  (1, 7, 2, '[1,2]'), (2, 8, 2, '[1,2]'),
  (3, 7, 1, '[1,3]');
ALTER TABLE lab4.pages ENABLE ROW LEVEL SECURITY;
ALTER TABLE lab4.pages FORCE ROW LEVEL SECURITY;
CREATE POLICY mine ON lab4.pages FOR SELECT TO lab4_viewer
USING (owner_id = nullif(
    current_setting('lab4.owner', true), ''
)::int);
GRANT SELECT ON lab4.pages TO lab4_viewer;
SET LOCAL ROLE lab4_viewer;
"""


def check(db: psycopg.Connection) -> None:
    db.execute(SETUP)
    sql = """
    SELECT id FROM lab4.pages WHERE edition = %s
    ORDER BY v <=> %s::vector LIMIT 3
    """
    for uid in (None, "7", "8"):
        if uid:
            db.execute(
                "SELECT set_config('lab4.owner', %s, true)",
                (uid,),
            )
        print(db.execute(sql, (2, "[1,2]")).fetchall())


if __name__ == "__main__":
    load_dotenv()
    with psycopg.connect(os.environ["LAB_DSN"]) as db:
        with db.transaction(force_rollback=True):
            check(db)
