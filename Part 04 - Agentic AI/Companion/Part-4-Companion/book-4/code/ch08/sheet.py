import sys
from datetime import date
from pathlib import Path

from openpyxl import load_workbook
from pydantic import BaseModel, ConfigDict, Field


class Entry(BaseModel):
    model_config = ConfigDict(strict=True, extra="forbid")
    session_id: int = Field(gt=0)
    book: str
    day: str
    minutes: int = Field(ge=0, le=1440)


def import_file(path: Path) -> list[Entry]:
    wb = load_workbook(path, read_only=True, data_only=False)
    result: list[Entry] = []
    seen: set[int] = set()
    try:
        rows = wb["Sessions"].iter_rows()
        headers = tuple(c.value for c in next(rows))
        if headers != tuple(Entry.model_fields):
            raise ValueError("check column names and order")
        for line, cells in enumerate(rows, 2):
            if any(c.data_type == "f" for c in cells):
                raise ValueError(f"formula on row {line}")
            data = dict(
                zip(headers, (c.value for c in cells), strict=True)
            )
            entry = Entry.model_validate(data)
            if entry.session_id in seen:
                raise ValueError(f"duplicate on row {line}")
            if (
                date.fromisoformat(entry.day).isoformat()
                != entry.day
            ):
                raise ValueError(f"date on row {line}")
            if entry.book not in {"Atlas", "Relay"}:
                raise ValueError(f"unknown book on row {line}")
            seen.add(entry.session_id)
            result.append(entry)
    finally:
        wb.close()
    return result


if __name__ == "__main__":
    path = (
        Path(sys.argv[1])
        if len(sys.argv) > 1
        else (Path(__file__).with_name("reading.xlsx"))
    )
    rows = import_file(path)
    total = sum(
        row.minutes
        for row in rows
        if row.book == "Atlas"
        and "2026-12-01" <= row.day < "2026-12-08"
    )
    print(len(rows), "input rows")
    print(total, "Atlas minutes")
