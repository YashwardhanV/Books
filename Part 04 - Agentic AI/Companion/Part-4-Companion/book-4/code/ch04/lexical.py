import os

import psycopg
from dotenv import load_dotenv

DDL = """
CREATE TEMP TABLE notes (
    id int PRIMARY KEY, title text, body text,
    words tsvector GENERATED ALWAYS AS (
        setweight(to_tsvector('english', title), 'A') ||
        setweight(to_tsvector('english', body), 'D')
    ) STORED
);
INSERT INTO notes VALUES
    (1,'Retry budget','Reserve response tokens'),
    (2,'Overview','Retries consume a budget'),
    (3,'Budget','Measure storage');
CREATE INDEX words_gin ON notes USING gin(words);
"""

SQL = """
WITH request AS (SELECT websearch_to_tsquery(
    'english', %s
) AS q)
SELECT id FROM notes, request
WHERE words @@ q
ORDER BY ts_rank_cd(words, q) DESC, id LIMIT 5
"""

if __name__ == "__main__":
    load_dotenv()
    with psycopg.connect(os.environ["LAB_DSN"]) as db:
        db.execute(DDL)
        print(db.execute(SQL, ("retry budget",)).fetchall())
