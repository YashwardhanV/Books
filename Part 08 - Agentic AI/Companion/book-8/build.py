import subprocess
from pathlib import Path

here = Path(__file__).resolve().parent
(here / "build").mkdir(exist_ok=True)
subprocess.run(
    [
        "pandoc",
        "--from=markdown-smart",
        "--to=epub3",
        "--toc",
        "--toc-depth=2",
        "--split-level=1",
        "--no-highlight",
        "--metadata-file=metadata.yaml",
        "--css=../style/epub.css",
        "--epub-cover-image=../style/cover.png",
        *map(str, sorted((here / "chapters").glob("*.md"))),
        "-o",
        "build/Part-8-Agentic-AI.epub",
    ],
    cwd=here,
    check=True,
)
