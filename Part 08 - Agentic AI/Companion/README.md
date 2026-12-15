# Part 8 : Agentic AI

**Production Agents · Companion and Workbook 8**

Open `workbook-8/Workbook-8.html` for the standalone reading copy. The Markdown copy is editable. There are 24 exercises, the Research Assistant Agent and Agent Test Bench project briefs, and a Shelf v6 evidence record. The synthetic data lives in `workbook-8/data`.

This companion follows the series agreement. You implement both projects and your own Shelf v6. The eight independent examples teach specific techniques. The sample CI job runs the companion tests. Your Shelf repository and remote release gate are separate.

## Start with the offline examples

Install [uv](https://docs.astral.sh/uv/) and select Python 3.12. Use a terminal at the extracted archive root. The first sync downloads dependencies. After that the standard tests use local fixtures. You need no paid key.

```sh
cd book-8
uv sync --locked --python 3.12
uv run --locked pytest -q
uv run --locked ruff check .
uv run --locked ruff format --check .
```

Run any row from the same book directory. Every chapter folder contains its own tests and expected output. Run one folder with a command such as `uv run --locked pytest -q code/ch03`.

| Chapter | Command | What to look for |
|---|---|---|
| 1 | `uv run python code/ch01/research.py` | A reference disappears |
| 2 | `uv run python code/ch02/bench.py` | A correct answer fails the path gate |
| 3 | `uv run python code/ch03/observe.py` | A degraded root and retrieval error |
| 4 | `uv run python code/ch04/recover.py` | A cooldown and probe |
| 5 | `uv run python code/ch05/review.py` | Three different policy decisions after a control |
| 6 | `uv run python code/ch06/boundary.py` | Encoded text and two denials |
| 7 | `uv run python code/ch07/meter.py` | A cache hit and an exhausted allowance |
| 8 | `uv run python code/ch08/feedback.py` | Duplicate delivery and a withheld topic |

The scripts print controlled examples. In Chapter 2 the second row deliberately prints a rejection. The corresponding test requires that rejection. In Chapter 8 the chapter script keeps its cases pending. The separate promotion test demonstrates a reviewed synthetic expectation under two fake releases.

## Runs on your machine · Ollama

This optional route adapter expects an existing **local** model with chat support in a running Ollama server. Choose a model appropriate for your hardware. Use `ollama list` to find a local tag. Copy `.env.example` to `.env` in the book directory and replace the placeholder with that tag. Keep this file private. No API key is used.

```sh
uv run --env-file .env python code/ch01/local.py
```

The adapter sends one fictional question to the loopback chat endpoint. The desired classification is voice. An unexpected label becomes clarify. The model's answer can vary. A connection error means you should check the local server. An HTTP error may indicate an unavailable model or unsupported request. The optional adapter is independent of the deterministic research fixture.

## Runs on your machine · Phoenix

Use the [Phoenix Docker guide](https://arize.com/docs/phoenix/self-hosting/deployment-options/docker) with an approved local Docker installation. The example below binds the user interface and OTLP HTTP collector to loopback. For a repeatable deployment, record and use a reviewed image digest. The quick demonstration uses the default image tag and an ephemeral container.

```sh
docker run --rm -p 127.0.0.1:6006:6006 arizephoenix/phoenix
```

Keep that terminal open. In another terminal in the book directory, run the exporter with a clean local environment. Do not supply remote telemetry credentials.

```sh
uv run python code/ch03/phoenix.py
```

Open [the local viewer](http://127.0.0.1:6006) and look for the question span under recent traces. Inspect the failed retrieve span inside tool.open. The command prints the application outcome even if the collector is unreachable. Confirm delivery in the viewer. Stop the temporary container after inspection. The standard in-memory lab remains available without Docker.

## CI and reconstruction

The hidden directory `.github/workflows` belongs at repository root beside `book-8`. The sample workflow assumes that layout. If you use a different project, adapt its working directory and test command. Keep the dependency lock under version control. The sample workflow has read-only repository permission. Look for the job named offline. Require the relevant check on the branch when setting up your own release gate.

To rebuild the EPUB, install Pandoc with EPUB 3 support. From `book-8`, run `python build.py`. It reads the ten Markdown files including the introductory guide and source notes. The eight numbered chapters contain the same code and output as the example folders. Keep the sibling style directory with the book. The resulting book appears in `book-8/build`. The packaged cover PNG is ready for Pandoc. The HTML cover template is included for future series work.

Use only synthetic examples in shared fixtures. Keep live credentials, private notes, personal transcripts and raw diagnostic exports out of the repository. See TEST-REPORT.md for the local checks and their limits.
