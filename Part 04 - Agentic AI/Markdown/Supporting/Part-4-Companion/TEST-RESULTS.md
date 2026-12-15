# Part 4 · Verification record

14 December 2026 · Linux x86-64 · Python 3.12.16 · uv 0.13.15

## Executed

- Built a clean base environment from uv.lock with uv sync --locked --python 3.12.
- Full suite against a private disposable PostgreSQL 16.2 instance with pgvector 0.6.2 and synthetic data. The server was local, outside Docker. Those versions describe the temporary lab. Choose maintained, patched releases for your own installations.
- Offline run with no database connection. Only database checks skipped.
- Ruff 0.14.10 lint and format checks on all 38 Python files including package markers and the test harness.

```text
Full run        58 passed in 2.12s
Offline run     51 passed, 7 skipped in 0.44s
Ruff            All checks passed!
Ruff format     38 files already formatted
```

All 29 listings ran under pytest. Six listings used actual SQL against the disposable server. A separate assertion checked effective privileges on the reporting view and base table. The controlled model tests used HTTPX MockTransport for embeddings and chat, and a substitute pair model for the optional cross-encoder. Other examples use deterministic data, including the deliberately incorrect mixed-language result.

Additional checks cover boundaries, invalid vectors, summary gaps, duplicate ranking entries, extraction offsets, malformed citations, unsupported query plans, dates, formulas and repeated event identifiers. The search experiment checks its output shape and hit bounds. Its observed recall and timing vary by build and machine. The example in the EPUB is one captured run.

## Publication checks

- Pandoc 3.1.11.1 produced both EPUB 3 files. EPUBCheck reported zero errors and zero warnings for each.
- Parsed the main EPUB and verified 92 internal navigation targets, all nine sections in every chapter and an exact match between each Python listing and its tested source. No listing line exceeds 70 characters.
- Reflowed a temporary dark-theme copy at 360 × 640 using MuPDF. Checked page text bounds and inspected sample body text, Hindi, tables and code. This is a software preview. Physical Kindle pagination, fonts and Send to Kindle conversion remain device checks.

## Limits

No live Ollama inference, downloaded model weights or trained cross-encoder were used. The optional neural dependency set was resolved in the lockfile but was not installed for the test-double suite. The included manual checks explain how to run those paths. Representative retrieval quality, device latency and large-corpus behaviour remain measurements for your environment.

The chapter examples and exercises are teaching material. Shelf v2 is the reader's independent implementation, as specified in the build strategy. No completed Shelf repository, answer key, hosting or deployment is included.
