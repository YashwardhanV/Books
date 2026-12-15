# Local verification · 15 December 2026

The reference run used CPython 3.12.16, uv 0.13.15, pytest 8.4.2, Ruff 0.14.10, Pydantic 2.12.5 and OpenTelemetry SDK 1.39.1. Direct package versions are pinned in pyproject.toml. The uv lock records the resolved environment.

- All 34 pytest cases passed, including an exact stdout comparison for each of the eight listings.
- Ruff lint and formatting checks passed on 22 Python files.
- Tests cover missing and mismatched cards, unnecessary and reversed calls, trace relationships, cooldown boundaries, scoped reads, invalid proposals, budget limits and duplicate ratings.
- Optional route tests replace the HTTP client with a test double. The optional trace export test substitutes an in-memory sink. The core tracing example uses the installed OpenTelemetry SDK.
- The synthetic promotion test links a reviewed event to an expected value, demonstrates failure and repair, and leaves a withheld item pending.
- The Chapter 2 failure example is intentional. A test asserts that the repeated open is rejected.
- EPUBCheck 5.4.0 reported no errors or warnings. All 88 navigation targets resolved. The eight chapter bodies contain about 30,050 words including headings, code and output.
- The EPUB's eight programs and eight output blocks matched their corresponding companion files. Listing lines stay within 70 characters. A narrow dark rendering of the chapters was checked for horizontal overflow. Selected pages were inspected visually.

## Limits of the result

No live Ollama inference, Docker-hosted Phoenix session, GitHub Actions run, private Shelf deployment or physical Kindle was used for this report. The local examples use made-up data. The tests verify teaching contracts. They do not establish production safety, hardware performance or completion of Gate C. The workflow, project briefs and workbook provide the next checks for your own implementation.
