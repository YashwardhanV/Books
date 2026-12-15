"""Randomise candidate order, then score a locked review."""

import argparse
import json
from pathlib import Path
from secrets import choice
from typing import Literal

from pydantic import BaseModel, ConfigDict
from records import read


class Pair(BaseModel):
    model_config = ConfigDict(extra="forbid")
    key: str
    base: str
    trial: str


class Review(BaseModel):
    model_config = ConfigDict(extra="forbid")
    key: str
    passage: str
    left: str
    right: str
    left_mark: Literal["pass", "fail", "critical"]
    right_mark: Literal["pass", "fail", "critical"]
    reason: str


def prepare(data: Path, pairs: Path, out: Path, split: str) -> None:
    rows = {r.key: r for r in read(data) if r.split == split}
    mapping = {}
    sheet = []
    for line in pairs.read_text(encoding="utf8").splitlines():
        p = Pair.model_validate_json(line)
        if p.key in mapping or p.key not in rows:
            raise ValueError("unexpected key")
        original = choice([True, False])
        left, right = (
            (p.base, p.trial) if original else (p.trial, p.base)
        )
        mapping[p.key] = original
        sheet.append(
            dict(
                key=p.key,
                passage=rows[p.key].passage,
                left=left,
                right=right,
                left_mark="",
                right_mark="",
                reason="",
            )
        )
    if set(mapping) != set(rows):
        raise ValueError("missing generations")
    out.mkdir(exist_ok=False)
    (out / "private.json").write_text(
        json.dumps({"order": mapping, "sheet": sheet}),
        encoding="utf8",
    )
    (out / "review.json").write_text(
        json.dumps(sheet, indent=2, ensure_ascii=False),
        encoding="utf8",
    )


def score(out: Path) -> dict[str, int]:
    private = json.loads(
        (out / "private.json").read_text(encoding="utf8")
    )
    raw = json.loads(
        (out / "review.json").read_text(encoding="utf8")
    )
    if len(raw) != len(private["sheet"]):
        raise ValueError("row count changed")
    counts = dict(
        base=0,
        trial=0,
        wins=0,
        losses=0,
        both_fail=0,
        both_pass=0,
        new_critical=0,
        trial_critical=0,
        total=len(raw),
    )
    for row, original in zip(raw, private["sheet"], strict=True):
        r = Review.model_validate(row)
        if any(
            row[k] != original[k]
            for k in ("key", "passage", "left", "right")
        ):
            raise ValueError("content changed")
        a, b = r.left_mark, r.right_mark
        if not private["order"][r.key]:
            a, b = b, a
        if a != b and not r.reason.strip():
            raise ValueError("give reason for disagreement")
        first, second = a == "pass", b == "pass"
        counts["base"] += first
        counts["trial"] += second
        counts["wins"] += second and not first
        counts["losses"] += first and not second
        counts["both_pass"] += first and second
        counts["both_fail"] += not first and not second
        counts["trial_critical"] += b == "critical"
        counts["new_critical"] += (
            a != "critical" and b == "critical"
        )
    return counts


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    subs = p.add_subparsers(dest="mode", required=True)
    a = subs.add_parser("prepare")
    a.add_argument("data", type=Path)
    a.add_argument("pairs", type=Path)
    a.add_argument("split", choices=["dev", "test"])
    a.add_argument("out", type=Path)
    b = subs.add_parser("score")
    b.add_argument("out", type=Path)
    args = p.parse_args()
    if args.mode == "prepare":
        prepare(args.data, args.pairs, args.out, args.split)
    else:
        print(json.dumps(score(args.out), indent=2))
