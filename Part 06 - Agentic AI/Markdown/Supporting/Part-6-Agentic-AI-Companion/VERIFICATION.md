# Verification · 15 December 2026

- Python 3.12.16 with a pinned uv project and lockfile. All 64 pytest cases passed. The suite runs each printed demonstration in a subprocess and compares its stdout with the included transcript.
- Ruff 0.14.10 passed lint and formatting checks on 34 Python files.
- The nine main chapters contain 34,543 whitespace-separated words including headings, code and output, counted in the rendered chapter bodies. The front matter, reference desk and workbook are excluded.
- The EPUB contains nine main section links per chapter, three interview questions per chapter and five recap points per chapter. All internal navigation targets resolved.
- All 13 Python source blocks and 11 expected-output blocks matched the corresponding companion files. The longest printed Python line has 68 characters.
- EPUBCheck 5.2.1 reported zero errors and zero warnings for both the textbook and workbook EPUBs.
- A 360-pixel dark browser preview showed no horizontal overflow across the textbook’s content pages, tables or code blocks. Code may wrap at larger reading sizes. The EPUB has not been checked on a physical Kindle or converted through Send to Kindle.
- The live adapter was exercised with a mocked transport, including a simulated interactive approval. A real local Ollama inference session was not run. Model selection quality, timings and hardware behaviour remain unmeasured.
- The examples use synthetic data. The project briefs do not certify the reader’s current Gate B status or deploy Shelf v4.
