"""Rebuild the book from the ordered chapter manuscripts."""
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def main() -> None:
    files = sorted((ROOT / "chapters").glob("*.md"))
    assert len(files) == 9
    subprocess.run(
        [
            "pandoc",
            "--from=markdown-smart",
            "--to=epub3",
            "--metadata-file=metadata.yaml",
            "--epub-cover-image=style/cover.png",
            "--css=style/epub.css",
            "--split-level=1",
            "--toc",
            "--toc-depth=2",
            "--no-highlight",
            "-o",
            "Part-9-Agentic-AI.epub",
            *[str(f) for f in files],
        ],
        cwd=ROOT,
        check=True,
    )


if __name__ == "__main__":
    main()
