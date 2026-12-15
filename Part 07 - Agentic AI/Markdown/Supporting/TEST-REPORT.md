# Part 7 · Verification record

Checked on 15 December 2026 with Python 3.12.16, uv 0.13.15, pytest 8.4.2 and Ruff 0.14.10. Package versions are in the project lock.

## Test results

**33 passed, 0 failed, 0 skipped** with TEST_REDIS enabled and a compatible local Chromium executable. Ruff checks passed. The environment emitted one Pydantic Settings warning about a forward reference in the MCP SDK's lifespan setting. The examples do not set custom lifespans. Discovery, search, resource reads and prompt retrieval all passed.

| Boundary | What was verified |
|:--|:--|
| 1. Protocol | Readiness, capabilities, reordered replies, duplicate reply and rejected method |
| 2. MCP | Real stdio subprocess on SDK 1.29.0, version negotiation, tool discovery, search, miss, resource, prompt and invalid queries |
| 3. Review | Changed definition, changed origin, scope, cancellation, decline and path classification with local values |
| 4. Analysis | CSV preview, parsed operations, invalid expressions, command construction and cleanup with mocked Docker and HTTP responses |
| 5. Browser | Real Playwright 1.62.0 and a local Chromium headless shell on offline HTML, including wrong edition and ambiguous controls |
| 6. Coding | Temporary edits, stale base rejection and actual before-and-after pytest processes |
| 7. Recovery | SQLite transactions, fresh process restart, isolated jobs and real Redis 6.2.14 consumer-group claim and acknowledgment |
| 8. Voice | Turn ownership, sample format validation and mocked recognizer and speech processes |

The browser tests used a separate compatible Chromium executable via CHROMIUM_PATH. The Redis instance was disposable, with persistence off. This tests worker recovery while the broker stays available. It cannot establish broker failover or recovery after disk loss. The deliberate exception occurs after a database commit. The separate process test exits after that exception and reopens the database in a fresh interpreter.

## Publication checks

Pandoc 3.1.11.1 produced an EPUB 3 book. EPUBCheck 5.4.0 reported zero errors and zero warnings. All 77 table-of-contents links resolve. All 17 Python listings match the sources after trimming exterior whitespace. The listings have no source line over 70 characters. Light and dark browser previews at 360 pixels showed no horizontal overflow across the chapters, tables or listings. Long code lines may wrap at larger reading sizes.

## Checks that remain local to the reader

No physical Kindle or Send to Kindle conversion was tested. A desktop assistant was not configured. Docker isolation, local Ollama inference, actual audio recognition and speaker playback require the reader's own runtime. Real OAuth credentials and private books were never used. The chapter examples teach components. Your personal Shelf v5 integration, live microphone handling and workbook solutions are intentionally left as builds.
