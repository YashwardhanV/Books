# Part 4 : Agentic AI

**Retrieval and RAG · Companion**

The main EPUB is delivered separately. Start with workbook-4/Workbook-4.epub or its Markdown version. You have 24 exercises, two projects, synthetic study material and blank CSV templates. The eight Markdown chapters include all 29 listings and their expected outputs. Python files live in book-4/code. The examples model small components. You build Shelf v2 and write your own solutions.

## First run

Install uv and use Python 3.12 or 3.13. From the extracted companion folder run these commands. Windows users can use the same uv commands in PowerShell. Initial package installation needs an internet connection.

```sh
cd book-4/code
uv sync --locked --python 3.12
uv run --locked python ch01/window.py
uv run --locked python ch02/cosine.py
uv run --locked python -m pytest -q
uv run --locked ruff check .
```

Without LAB_DSN, seven database checks skip. The remaining 51 checks use local fixtures and test doubles. To run one chapter, use a command such as `uv run python -m pytest -q -k "cosine or languages or local"`. All paths below start in book-4/code. Keep the files in a chapter together. A chapter can also run from its own folder with the shared project environment.

## Database labs

Use a fresh, private, disposable PostgreSQL database with pgvector installed. The course assumes your existing local Docker setup. In that test database, an administrator can enable the installed extension with `CREATE EXTENSION IF NOT EXISTS vector;`. Use a supported patched version for your own setup. The transient test environment described in TEST-RESULTS.md is a record of the checks performed.

Copy .env.example to .env in book-4/code. Put your lab connection string in LAB_DSN. Keep the file private. The database examples load it directly, and the test harness uses it too. Leave the value empty to skip all database tests. Only use a trusted lab connection. No model receives database credentials.

- ch01/journal.py and ch04/lexical.py use temporary tables.
- ch03/distance.py uses SQL values. ch03/indexes.py creates only temporary points and indexes. Compare the observed plans and batch timings on your own data.
- ch03/isolation.py needs role and schema creation privileges. It uses the names lab4 and lab4_viewer in a transaction that rolls back.
- ch08/sqlread.py creates lab8 and lab8_reader, uses a read-only transaction and removes the created objects in a final cleanup. These names must be unused. The simplest isolated setup is a disposable local administrator account for this lab. Never supply a shared, production or application database. If a run is interrupted during setup, recreate the disposable lab before retrying.

Once the extension and LAB_DSN are ready, run `uv run python -m pytest -q` again for all 58 checks. Use a single test process because the dedicated role names are fixed. You can run `uv run python ch03/indexes.py` to collect a fresh batch measurement.

## Optional local inference

The default tests require no model weights, inference service or paid key. The live HTTP scripts target the local Ollama OpenAI-compatible endpoint at 127.0.0.1 on port 11434. Start your local service, check your installed models and use their exact local names in .env. No external model endpoint is configured.

- Set EMBED_MODEL for ch02/local.py. Choose an embedding model that supports the scripts and tasks you need. Apply any documented query and passage prefixes where required.
- Set CHAT_MODEL for ch06/ground.py and ch08/translate.py. Use a local chat model with JSON output support. The citation example displays verified keys or a status. The translation example validates a proposed plan without executing it.
- For ch04/cross.py, use `uv sync --locked --extra rerank` and then `uv run --extra rerank python ch04/cross.py`. Set RERANK_DIR to an absolute path for an already available, trusted single-score Sentence Transformers cross-encoder. This optional environment can require substantial disk space. It uses local files only. Reapply the extra when running this example.

The script names appear in each chapter. Replace the example path in the first-run command to run another script. ch05/pages.py and ch08/sheet.py default to bundled fixtures. They also accept a path to a trusted local file. The worksheet lab expects four columns in exactly the supplied format and ISO dates stored as text.

## Source and verification

- book-4/chapters contains the finished Markdown chapters. Before you start and Reading notes are separate files.
- book-4/code/expected.json contains the captured deterministic outputs, an illustrative database timing run and the model test-double outputs.
- TEST-RESULTS.md records what ran and what still depends on your device.
- The optional command `sh rebuild.sh` from the companion root uses Pandoc 3 to rebuild the main EPUB and workbook. Run it in a working copy. It replaces those two local outputs. The book was built with Pandoc 3.1.11.1. If editing examples, update their Markdown copies and expected outputs before rebuilding.

The sample books, lending policies and reading data are fictional. The Reading Room fixtures include extra rows for a second course and another loan category. Apply the intended scope before comparing the count in Chapter 8. Use your own authorised study material for the final Shelf project.
