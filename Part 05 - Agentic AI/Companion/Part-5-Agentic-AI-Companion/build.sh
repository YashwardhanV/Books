#!/bin/sh
set -eu
cd "$(dirname "$0")"
pandoc --from=markdown-smart --to=epub3 --toc --toc-depth=2 \
  --split-level=1 --no-highlight --css=style/epub.css \
  --epub-cover-image=style/cover.png --metadata-file=book-5/metadata.yaml \
  book-5/chapters/0?.md -o Part-5-Agentic-AI.epub
