import sys
from pathlib import Path

from pypdf import PdfReader


def read(path: Path) -> list[tuple[int, str]]:
    reader = PdfReader(path)
    return [
        (n, page.extract_text() or "")
        for n, page in enumerate(reader.pages, 1)
    ]


if __name__ == "__main__":
    path = (
        Path(sys.argv[1])
        if len(sys.argv) > 1
        else (Path(__file__).with_name("fixture.pdf"))
    )
    for n, text in read(path):
        print(n, text.strip() or "[review extraction]")
