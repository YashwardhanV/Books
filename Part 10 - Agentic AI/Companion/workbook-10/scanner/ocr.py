"""Local OCR on the bundled synthetic scan. Requires Tesseract with English."""

import csv
import io
import subprocess
from pathlib import Path


def words() -> list[tuple[str, int, int]]:
    source = Path(__file__).with_name("schedule.png")
    result = subprocess.run(
        [
            "tesseract",
            str(source),
            "stdout",
            "-l",
            "eng",
            "--psm",
            "6",
            "tsv",
        ],
        check=True,
        capture_output=True,
        text=True,
        timeout=30,
    )
    rows = csv.DictReader(
        io.StringIO(result.stdout), delimiter="\t"
    )
    return [
        (r["text"], int(r["left"]), int(r["top"]))
        for r in rows
        if r["level"] == "5" and r["text"].strip()
    ]


if __name__ == "__main__":
    for word, x, y in words():
        print(x, y, word)
