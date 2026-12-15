# Part 5 · Verification notes

This edition includes nine chapters, 19 Python listings, one Dockerfile and a separate workbook. Every printed Python listing has a corresponding source file. A direct output check covers each deterministic console program. The Streamlit app uses a simulated browser session in pytest, and the local judge uses a fake HTTP response.

## Results

- Both EPUBs passed EPUBCheck 5.4.0 with zero errors and warnings.
- All nine chapters and 81 main sections appear in the reading edition’s navigation.
- Each of the 20 source listings matched the corresponding companion file. Every source line in the reading edition is at most 70 characters.
- Narrow-screen previews covered the chapters in both light and dark browser themes. A physical Kindle and Amazon conversion were not tested.
- All 36 collected pytest cases passed on Python 3.12.16. Ruff reported no issues.
- In a local Chromium session, the reading room saved a negative vote, changed it to positive in place and retained a distinct negative vote for a second answer.
- A separate Python environment using the probe requirements reproduced its expected alive, unready and ready results.

## What still needs a real environment

The examples use invented records and simulated model decisions. The fifty proposed Part 4 cases require your edition, passage mappings and review. No measured Shelf score is claimed. Docker and Compose were inspected as files. No live Ollama inference, container stack, remote GitHub Actions deployment, domain setup or public service was run. A staging hook request and a simulated readiness response cannot establish Gate B.

## Repeat the checks

From the code directory, run `uv sync --locked --python 3.12`, then `uv run --locked pytest -q` and `uv run --locked ruff check .`. Verify the two EPUBs with EPUBCheck after making local edits.
