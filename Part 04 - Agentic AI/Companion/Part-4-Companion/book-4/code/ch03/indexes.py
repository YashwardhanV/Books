import os
from random import Random
from time import perf_counter

import psycopg
from dotenv import load_dotenv

SQL = """
SELECT id FROM points WHERE segment = 1
ORDER BY v <=> %s::vector LIMIT 5
"""


def experiment(db: psycopg.Connection) -> None:
    rng = Random(91)

    def point() -> str:
        return str([rng.random() for _ in range(8)])

    db.execute(
        "CREATE TEMP TABLE points(id int, segment int, v vector(8))"
    )
    with db.cursor() as cur:
        cur.executemany(
            "INSERT INTO points VALUES(%s,%s,%s::vector)",
            [(i, i % 4, point()) for i in range(2000)],
        )
    db.execute("ANALYZE points")
    queries = [point() for _ in range(20)]

    def run() -> list[set[int]]:
        return [
            {r[0] for r in db.execute(SQL, (q,), prepare=False)}
            for q in queries
        ]

    truth = run()
    for kind, options, setting in [
        ("hnsw", "m=12", "hnsw.ef_search=80"),
        ("ivfflat", "lists=20", "ivfflat.probes=5"),
    ]:
        db.execute(
            f"CREATE INDEX trial ON points USING {kind}"
            f" (v vector_cosine_ops) WITH ({options})"
        )
        db.execute(f"SET LOCAL {setting}")
        plan = db.execute(
            "EXPLAIN " + SQL, (queries[0],)
        ).fetchall()
        used = any("using trial" in row[0] for row in plan)
        run()
        start = perf_counter()
        results = run()
        ms = (perf_counter() - start) * 1000
        hits = sum(
            len(a & b) for a, b in zip(truth, results, strict=True)
        )
        print(kind, used, f"{hits}/100", round(ms, 2), "ms")
        db.execute("DROP INDEX trial")


if __name__ == "__main__":
    load_dotenv()
    with psycopg.connect(os.environ["LAB_DSN"]) as db:
        experiment(db)
