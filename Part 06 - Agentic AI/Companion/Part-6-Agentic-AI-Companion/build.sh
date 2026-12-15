#!/usr/bin/env bash
set -eu
pandoc book-6/metadata.yaml book-6/start.md book-6/chapters/*.md book-6/end.md \
 --from=markdown-smart --to=epub3 --toc --toc-depth=2 --split-level=1 \
 --css=style/epub.css --epub-cover-image=style/cover.png --no-highlight \
 --metadata toc-title="Contents" -o Part-6-Agentic-AI.epub
