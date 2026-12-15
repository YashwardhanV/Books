# Part 10 : Agentic AI

Forward Deployed and Career · Companion

Start with workbook-10/Workbook-10.md. A reflowable copy sits in the same folder. All tasks and organisations in the examples are fictional. The projects are learner builds. Your own Shelf repository, credentials, model files and production data remain separate.

## Quick start

Use Python 3.12 or newer with uv. Run these commands from the extracted folder containing pyproject.toml. The first sync needs access to the Python package registry. No model, account or paid key is needed for the tested Python listings.

```sh
uv sync --locked
uv run --locked pytest -q
uv run --locked ruff check book-10/code workbook-10
uv run --locked python book-10/code/ch01/example1.py
uv run --locked python workbook-10/capstone/replay.py
```

Each chapter folder contains its own numbered example, expected output and tests. Run the other examples by changing the folder and example numbers together. Expect 18 Python tests and the first example's result of 2/4 verified in time. The replay reads 40 synthetic rows and prints the Chapter 6 comparison.

The optional scanner command needs Tesseract and English language data installed locally. Word positions may vary by installation. A saved run is included.

```sh
uv run --locked python workbook-10/scanner/ocr.py
```

See spring/README.md for the independent Java 21 project and its six tests. Optional service integrations are marked separately. The book-10/chapters folder holds the Markdown sources. Images and the EPUB style are in style. Source image references resolve using that directory as Pandoc's resource path.

## What to keep

Use the blank templates and observation sheets for your actual work. The expected challenge outcomes are a test key. No one has marked a pilot, rollout or personal exit item as completed for you. See verification.txt for the checks on this package.
