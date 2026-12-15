from difflib import unified_diff
from pathlib import Path
from tempfile import TemporaryDirectory
from typing import Literal

from pydantic import BaseModel

BASE = """def label(title: str, page: int) -> str:
    if page < 1:
        return title
    return f"{title} p.{page}"
"""
OLD = "        return title"
NEW = '        raise ValueError("page")'


class Edit(BaseModel, extra="forbid"):
    path: Literal["label.py"]
    before: str
    after: str


class FakeModel:
    def propose(self, source: str) -> Edit:
        if OLD not in source:
            raise ValueError("Missing context")
        return Edit(path="label.py", before=OLD, after=NEW)


def apply(file: Path, edit: Edit) -> None:
    src = file.read_text()
    if src != BASE or file.name != edit.path:
        raise ValueError("Stale edit")
    if (edit.before, edit.after) != (OLD, NEW):
        raise ValueError("Outside approval")
    file.write_text(src.replace(OLD, NEW, 1))


if __name__ == "__main__":
    with TemporaryDirectory() as folder:
        file = Path(folder) / "label.py"
        file.write_text(BASE)
        apply(file, FakeModel().propose(file.read_text()))
        print(
            "".join(
                unified_diff(
                    BASE.splitlines(True),
                    file.read_text().splitlines(True),
                    "before",
                    "after",
                )
            ),
            end="",
        )
