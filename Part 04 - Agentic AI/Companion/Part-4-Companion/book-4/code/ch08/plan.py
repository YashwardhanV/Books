from datetime import date, timedelta
from typing import Literal, Self

from pydantic import BaseModel, ConfigDict, model_validator


class Plan(BaseModel):
    model_config = ConfigDict(extra="forbid", strict=True)
    metric: Literal["minutes", "sessions"]
    book: Literal["Atlas", "Relay"]
    start: date
    stop: date

    @model_validator(mode="after")
    def interval(self) -> Self:
        if (
            not timedelta(0)
            < self.stop - self.start
            <= timedelta(92)
        ):
            raise ValueError("invalid date range")
        return self


def compile_plan(raw: str) -> tuple[str, tuple[str, date, date]]:
    request = Plan.model_validate_json(raw)
    expr = {
        "minutes": "sum(minutes)",
        "sessions": "count(*)",
    }[request.metric]
    query = (
        f"SELECT count(*), {expr} FROM lab8.reading "
        "WHERE book=%s AND day >= %s AND day < %s"
    )
    return query, (request.book, request.start, request.stop)


SAMPLE = """
{"metric":"minutes","book":"Atlas",
 "start":"2026-12-01","stop":"2026-12-08"}
"""

if __name__ == "__main__":
    sql, args = compile_plan(SAMPLE)
    print(sql.replace(" WHERE ", "\nWHERE "))
    print(*(str(x) for x in args))
