import ast
import csv
from pathlib import Path
from typing import Literal

from pydantic import BaseModel, Field


class Proposal(BaseModel, extra="forbid"):
    expression: str = Field(max_length=60)


class FakeModel:
    def write(self) -> Proposal:
        return Proposal(expression="sum(minutes)")


def approve(p: Proposal) -> Literal["sum", "max"]:
    tree = ast.parse(p.expression, mode="eval").body
    match tree:
        case ast.Call(
            func=ast.Name(id="sum"),
            args=[ast.Name(id="minutes")],
            keywords=[],
        ):
            return "sum"
        case ast.Call(
            func=ast.Name(id="max"),
            args=[ast.Name(id="minutes")],
            keywords=[],
        ):
            return "max"
    raise ValueError("Unsupported expression")


def load() -> list[int]:
    path = Path(__file__).with_name("reading.csv")
    with path.open(newline="", encoding="utf-8") as f:
        reader = csv.reader(f, strict=True)
        if next(reader, None) != ["minutes"]:
            raise ValueError("Wrong header")
        values = []
        for row in reader:
            if len(row) != 1 or len(values) >= 1000:
                raise ValueError("Bad shape")
            value = int(row[0])
            if not 0 <= value <= 1440:
                raise ValueError("Bad minutes")
            values.append(value)
    if not values:
        raise ValueError("Empty")
    return values


def program(p: Proposal) -> str:
    op = approve(p)
    return f"minutes = {load()!r}\nprint({op}(minutes))"


if __name__ == "__main__":
    print(program(FakeModel().write()))
