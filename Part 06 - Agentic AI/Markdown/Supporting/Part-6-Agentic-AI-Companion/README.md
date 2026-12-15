# Part 6 : Agentic AI

**Agents by Hand · Companion · 15 December 2026**

Start with **workbook-6/Workbook-6.epub** for an e-reader or **workbook-6/Workbook-6.md** for a text editor. The 36 exercises and two project briefs are separate from the textbook. Use evidence.csv as a blank run log. Keep your own solutions in a separate working directory.

## Run the examples

Use Python 3.12 or newer and [uv](https://docs.astral.sh/uv/). The tested interpreter was CPython 3.12.16. Extract the ZIP and open a terminal in the directory containing this README. The first sync retrieves dependencies unless they are already cached. No model download or paid key is necessary for the scripted examples.

```sh
cd book-6/code
uv sync --frozen
uv run --frozen python ch01/demo.py
uv run --frozen python ch09/demo.py
uv run --frozen pytest -q
uv run --frozen ruff check .
uv run --frozen ruff format --check .
```

Each chapter folder has an independent demo, an expected transcript and tests. Replace ch01 with ch02 through ch09 to run another chapter. Run a single chapter’s tests with `uv run --frozen pytest -q ch05`. Keep the modules in ch09 together. All commands below assume you are still in book-6/code.

| Folder | Main demonstration | Extra program |
|---|---|---|
| ch01 | Topic tool schema, parallel lookups and matching results | |
| ch02 | Step and time limits | |
| ch03 | Menu filtering and duplicate intents | |
| ch04 | Routing, parallel jobs and source checks | |
| ch05 | A retry, a replan and a critic | |
| ch06 | Memory scope, expiry and deletion | |
| ch07 | Assignment validation | `uv run python ch07/handoff.py` |
| ch08 | Single-use approval | `uv run python ch08/modes.py` |
| ch09 | Agent engine and SQL Analyst Agent | `uv run python ch09/live.py` |

## Runs on your machine · Optional local model

Install and start [Ollama](https://docs.ollama.com/). Choose an already installed local model that supports [tool calling](https://docs.ollama.com/capabilities/tool-calling). Check its exact installed tag with `ollama list`. Copy ch09/.env.example to ch09/.env. Set OLLAMA_MODEL to that exact local tag. Avoid a cloud-backed tag if you want purely local inference. Keep .env private.

Run `uv run --frozen python ch09/live.py`. The adapter posts to the local OpenAI-compatible chat endpoint at `http://127.0.0.1:11434/v1/chat/completions`. It uses one structured decision per turn. A sample request is “Show minutes by topic from day 1. Keep the report under review.” Inspect the trace, report and proposed label before deciding. Type only yes to approve. The interactive path does not create a report file. Each approved copy lives in process memory until exit.

The exact response depends on the local model. A clarification can mean the model returned a plain answer or several calls together. A connection error may indicate that the local server is unavailable. A missing OLLAMA_MODEL value means the environment is not configured. The deterministic demo is independent of this setup.

## Project boundaries

The working reference engine, SQL compiler, scripted driver and optional local adapter are in ch09. The data consists of four synthetic rows. The engine illustrates a single-process approval flow. It has no durable store, concurrent approval service, arbitrary SQL facility or connection to your private Shelf records.

Project B is your own Shelf v4 build. The chapter steps and workbook provide its contracts, review criteria and comparison plan. They leave the implementation, exercises and deployment to you, as specified by the series strategy. Your Gate B evidence remains separate.

## Reading and rebuilding

The complete chapter Markdown is in book-6/chapters. The reading guide and reference desk are in book-6/start.md and book-6/end.md. The stylesheet and finished cover are in style. From the directory containing this README, run `bash build.sh` with Pandoc installed to rebuild the main EPUB. The tested Pandoc version was 3.1.11.1. Generated IDs and archive timestamps can differ across builds.

See VERIFICATION.md for checks and limitations.
