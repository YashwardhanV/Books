# Python for Java Developers

Book 1 of Agentic AI with Python · Chapter 1 pilot · 14 December 2026

Start with the EPUB in `book-1/build`. The chapter source is in `book-1/chapters`. Open a terminal in `book-1/code/ch01` to run the examples. Install [uv](https://docs.astral.sh/uv/getting-started/installation/) first.

```sh
uv sync --locked
uv run python draft.py
uv run python -c "import draft as d; print(d.label('Trees'))"
uv run python reader.py
uv run python bindings.py
uv run python stages.py
uv run python writers.py
uv run pytest -q
uv run ruff check .
uv run ruff format --check .
uv run mypy .
```

The extra print in `draft.py` is deliberate. Keep the files together. Some examples import their neighbours. Only the first sync needs to fetch the Python tools. No account, key, model or database is required.

The optional notebook uses `uv run --with jupyter jupyter lab` from the same directory. This can download Jupyter separately. JupyterLab 4.6.7 was used for the notebook checks. The notebook contains no saved outputs.

For the workbook, open `workbook-1/01-exercises.md`. Write your solutions separately. The examples are independent of Shelf.

## Rebuild

From the archive root directory containing this README, run `sh book-1/build.sh` in a POSIX shell with uv and Pandoc. This runs the checks before building. The build uses the supplied cover. To change the cover, edit its HTML in `style/cover` and run `sh render.sh` from that directory with WeasyPrint and Poppler installed. The two typefaces are included with their OFL licenses.

## Review notes

The chapter and visual settings are a pilot. Two items still need review on your Kindle.

- Check the spacing of the tool comparison and indentation in `writers.py` at your usual text size in dark mode.
- Decide whether you would like more Java examples or a quicker transition to Python before Chapter 2.

The first volume is planned for ten chapters. Later chapters and the reader’s Shelf project are outside this pilot.

