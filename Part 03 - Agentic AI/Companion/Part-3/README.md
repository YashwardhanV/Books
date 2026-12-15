# Part 3 · Agentic AI

Calling Models Like an Engineer · Companion

Read the main EPUB first or follow along with its chapter folders. The companion includes the Markdown chapters, the printed Python files, offline tests, pinned project, workbook and synthetic samples. The workbook is available as an EPUB and editable Markdown under workbook. Both editions contain the same exercises.

## Start with the offline examples

Use Python 3.12 and uv. Open a terminal in this directory. The first sync downloads dependencies. The tests themselves require no provider, model download, account or payment.

~~~sh
uv sync --frozen
uv run --frozen pytest -q
uv run --frozen ruff check code
uv run --frozen python code/ch01/raw.py
~~~

The last command prints Ready with two token counts when MODEL is blank or fixture. Keep the chapter files together. All examples use the shared project environment. No chapter depends on another chapter’s package.

| Chapter | Programs | Local setup beyond the standard environment |
|---|---|---|
| 01 | raw.py and switch.py | raw uses a fixture by default. switch needs a running model. |
| 02 | events.py and relay.py | The browser relay needs a running chat model. |
| 03 | retry.py and once.py | None |
| 04 | cost.py and batch.py | None |
| 05 | prompt.py and grade.py | Keep policy-v1.txt beside prompt.py. |
| 06 | contract.py, structured.py and receipt.py | structured needs a model supporting a JSON schema. |
| 07 | pack.py and rotate.py | None |
| 08 | pages.py, vision.py and voice.py | The last two use local vision and optional speech recognition respectively. |
| 09 | suite.py and live.py | live needs a chat model. Keep both data files beside suite.py. |

## Runs on your machine

Use a local Ollama server on 127.0.0.1 port 11434. Copy .env.example to .env in this directory. Set MODEL and VISION_MODEL to installed local tags from the output of ollama list. Leave PROVIDER as ollama and MODEL_KEY blank. Avoid cloud-backed model tags for local-only work. Environment variables already present in your shell may take precedence over the file.

~~~sh
uv run --frozen python code/ch01/switch.py
uv run --frozen uvicorn relay:app --app-dir code/ch02
~~~

The second command runs until you stop it. Open http://127.0.0.1:8000/ in a browser on the same computer. Stop the development server with Ctrl+C when finished. Run the next three examples individually.

~~~sh
uv run --frozen python code/ch06/structured.py
uv run --frozen python code/ch08/vision.py workbook/fixtures/kite.png
uv run --frozen python code/ch09/live.py
~~~

For the optional audio example, install FFmpeg and use a short recording of your own speech named note.wav. The extra installs Whisper and its dependencies. Allow disk space for that environment and the first model download.

~~~sh
uv run --frozen --extra audio python code/ch08/voice.py note.wav
~~~

Only switch.py contains an optional configuration map for hosted services. Selecting a remote provider can transmit its fixed test question and incur a charge. No hosted service is needed. Keep credentials out of version control.

## Review scope

The tests use the installed SDK with test transports, controlled streams, scripted answers, a fake speech recogniser, synthetic documents and deterministic calculation inputs. HTTPX serves the raw client. The pinned SDK uses HTTPX2 internally, so its transport tests use that package. No live model quality, speech accuracy, provider availability or physical Kindle compatibility is certified.

The two workbook projects and Shelf v1 are implementation assignments. Your book files are in chapters, from 00 for the introduction to 10 for the reference desk. The stylesheet and cover are in style. The test and validation records are under results.
