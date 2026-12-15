import json
from pathlib import Path
from typing import Literal

from pydantic import BaseModel, ConfigDict, Field


class Card(BaseModel):
    model_config = ConfigDict(
        extra="forbid", str_strip_whitespace=True
    )
    front: str = Field(min_length=1)
    back: str = Field(min_length=1)


class Row(BaseModel):
    model_config = ConfigDict(
        extra="forbid", str_strip_whitespace=True
    )
    key: str = Field(min_length=1)
    group: str = Field(min_length=1)
    split: Literal["train", "dev", "test"]
    passage: str = Field(min_length=1)
    answer: Card
    rejected: Card | None = None

    def prompt(self) -> str:
        return (
            "Make one precise study card from the extract. "
            "Return JSON with front and back strings only. "
            "Preserve conditions and units.\nExtract:\n"
            + self.passage
        )


def read(path: Path) -> list[Row]:
    rows = [
        Row.model_validate_json(line)
        for line in path.read_text(encoding="utf8").splitlines()
        if line.strip()
    ]
    if not rows or len({r.key for r in rows}) != len(rows):
        raise ValueError("empty input or duplicate key")
    groups: dict[str, str] = {}
    texts: set[str] = set()
    for r in rows:
        norm = " ".join(r.passage.casefold().split())
        if (
            norm in texts
            or groups.setdefault(r.group, r.split) != r.split
        ):
            raise ValueError(
                f"duplicate or split overlap at {r.key}"
            )
        texts.add(norm)
        if r.answer == r.rejected:
            raise ValueError("identical preference pair")
    if {r.split for r in rows} != {"train", "dev", "test"}:
        raise ValueError("need all three splits")
    return rows


if __name__ == "__main__":
    import sys

    rows = read(Path(sys.argv[1]))
    print(
        json.dumps(
            {
                s: sum(r.split == s for r in rows)
                for s in ("train", "dev", "test")
            }
        )
    )
