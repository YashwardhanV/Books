from pathlib import Path
import subprocess

root = Path(__file__).resolve().parent
out = root / "build"
out.mkdir(exist_ok=True)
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
        *[str(x) for x in sorted((root / "chapters").glob("*.md"))],
        "-o",
        str(out / "Part-7-Agentic-AI.epub"),
    ],
    cwd=root,
    check=True,
)
