#!/bin/sh
set -eu
cd "$(dirname "$0")"
pandoc -f markdown-smart-raw_html -t epub3 --toc --toc-depth=2 --split-level=1 --no-highlight --metadata-file=book-4/metadata.yaml --epub-cover-image=style/cover.png --css=style/epub.css book-4/before.md book-4/chapters/*.md book-4/notes.md -o Part-4-Agentic-AI.epub
pandoc -f markdown-smart-raw_html -t epub3 --toc --toc-depth=2 --split-level=1 --no-highlight --metadata-file=workbook-4/metadata.yaml --css=style/epub.css workbook-4/Workbook-4.md -o workbook-4/Workbook-4.epub
