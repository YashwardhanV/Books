import os

import psycopg
from dotenv import load_dotenv

SQL = """
WITH docs(id, v) AS (
  VALUES (1, '[3,4]'::vector), (2, '[8,0]'::vector),
         (3, '[0,1]'::vector)
)
SELECT id, v <-> q, v <#> q, v <=> q
FROM docs CROSS JOIN (SELECT %s::vector AS q) AS input
ORDER BY v <=> q, id
"""


if __name__ == "__main__":
    load_dotenv()
    with psycopg.connect(os.environ["LAB_DSN"]) as db:
        for key, l2, neg, cos in db.execute(SQL, ("[1,2]",)):
            print(key, round(l2, 3), int(neg), round(cos, 3))
