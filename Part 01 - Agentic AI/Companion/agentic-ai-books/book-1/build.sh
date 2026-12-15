#!/bin/sh
set -eu
cd "$(dirname "$0")"
mkdir -p build
(
  cd code/ch01
  uv sync --locked
  uv run --locked ruff check .
  uv run --locked ruff format --check .
  uv run --locked mypy .
  uv run --locked pytest -q
)
pandoc --from markdown-smart --to epub3 --standalone --toc --toc-depth=2 \
  --epub-title-page=false --metadata-file=metadata.yaml \
  --css=../style/epub.css --epub-cover-image=../style/cover/cover.png \
  --no-highlight chapters/01-python-mental-model.md references.md \
  -o build/Python-for-Java-Developers-Chapter-1.epub

