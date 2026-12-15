import sqlite3
from contextlib import closing
from typing import Literal

from pydantic import BaseModel, ConfigDict, Field


class Contract(BaseModel):
    model_config = ConfigDict(
        strict=True, extra="forbid", frozen=True
    )


class Report(Contract):
    metric: Literal["minutes", "sessions"]
    first_day: int = Field(ge=1, le=30)
    limit: int = Field(default=3, ge=1, le=5)


class Keep(Contract):
    label: Literal["review", "weekly"]


type Rows = tuple[tuple[str, int], ...]


def query(job: Report) -> Rows:
    expressions = {
        "minutes": "SUM(minutes)",
        "sessions": "COUNT(*)",
    }
    expression = expressions[job.metric]
    sql = f"""
        SELECT topic, {expression} AS total
        FROM study WHERE day >= ?
        GROUP BY topic
        ORDER BY total DESC, topic ASC
        LIMIT ?
    """
    with closing(sqlite3.connect(":memory:")) as db:
        db.execute("CREATE TABLE study(topic, day, minutes)")
        db.executemany(
            "INSERT INTO study VALUES(?,?,?)",
            [
                ("loops", 1, 12),
                ("plans", 2, 20),
                ("loops", 3, 18),
                ("tools", 3, 10),
            ],
        )
        db.commit()
        db.execute("PRAGMA query_only=ON")
        return tuple(db.execute(sql, (job.first_day, job.limit)))


def render(job: Report, rows: Rows) -> str:
    head = (
        f"{job.metric} from day {job.first_day} (top {job.limit})"
    )
    lines = [f"{topic} {value}" for topic, value in rows]
    return head + "\n" + ("\n".join(lines) or "no matching rows")
