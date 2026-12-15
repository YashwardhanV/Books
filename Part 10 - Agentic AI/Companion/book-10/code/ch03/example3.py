from pydantic import BaseModel, ConfigDict


class Record(BaseModel):
    model_config = ConfigDict(
        frozen=True, strict=True, extra="forbid"
    )


class Cell(Record):
    row: str
    column: str
    text: str
    score: int


def extract(cells: list[Cell]) -> str:
    matches = [
        c for c in cells if c.row == "West" and c.column == "Days"
    ]
    if len(matches) != 1:
        return "review"
    c = matches[0]
    if not 90 <= c.score <= 100 or not c.text.isascii():
        return "review"
    if not c.text.isdecimal() or len(c.text) > 2:
        return "review"
    return f"West | {int(c.text)} days"


def main() -> None:
    for text, score in [("14", 96), ("I4", 99), ("14", 48)]:
        cell = Cell(
            row="West", column="Days", text=text, score=score
        )
        print(extract([cell]))


if __name__ == "__main__":
    main()
