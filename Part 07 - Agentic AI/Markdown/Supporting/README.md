# Part 7 : Agentic AI

**Agents in the Real World · Companion**

Start with `workbook-7/Workbook-7.html` for a phone-friendly workbook or use its Markdown source. The eight complete chapters and reading guide are in `book-7/chapters`. Your own Shelf v5 implementation and exercise solutions remain personal builds.

## Run the examples

Install [uv](https://docs.astral.sh/uv/) and Python 3.12. The locked project targets Python 3.12. Run the following in a terminal from the extracted companion folder. Initial setup downloads packages and a browser. The default demonstrations use deterministic model substitutes and require no paid API.

~~~sh
cd book-7
uv sync --frozen
uv run --frozen playwright install chromium
uv run --frozen python code/ch01/handshake.py
uv run --frozen python code/ch02/reader.py
uv run --frozen python -m pytest -q
uv run --frozen ruff check code desktop_config.py build.py
~~~

The normal test run skips one Redis integration unless you explicitly enable it. Chromium requires its operating-system libraries. See the [Playwright browser guide](https://playwright.dev/python/docs/browsers) for platform setup. If you already have a compatible browser, set the environment variable `CHROMIUM_PATH` to its executable before starting Python.

Each chapter contains its own scripts and test files. Use the common project environment. Run a single chapter with `uv run --frozen python -m pytest -q code/ch03`. For a script, use `uv run --frozen python code/ch07/checkpoint.py` with the relevant path.

| Chapter | Start here | Additional entry point |
|:--|:--|:--|
| 1 | handshake.py | replies.py |
| 2 | reader.py | catalogue.py starts automatically |
| 3 | consent.py | roots.py |
| 4 | analyse.py | runner.py and local.py are optional |
| 5 | routing.py | browser.py uses offline HTML |
| 6 | change.py | red_green.py |
| 7 | checkpoint.py | queue_lab.py requires test Redis |
| 8 | turn.py | voice.py requires a local recording |

### Desktop host

From `book-7`, run `uv run --frozen python desktop_config.py`. It prints JSON using your local paths and writes no configuration. Merge only the reading-room entry as explained in Chapter 2. Use the public fixture. Third-party assistants may send results outside your computer. The example reader and server run locally without any desktop assistant.

### Optional analysis environment

The preview in Chapter 4 requires no container. For the optional execution, use a disposable Linux lab with a properly configured Docker runtime. Only run the fixed calculation fixture. Never mount your home directory, share a runtime socket with the job or substitute arbitrary code. The supplied runner is intentionally narrow.

Prepare an approved, locally available official Python 3.12 image. Inspect its repository digest with `docker image inspect --format '{{json .RepoDigests}}' python:3.12-slim` if that is the local tag. Confirm the digest independently against your trusted image source. The runner only accepts `python@sha256:` followed by the approved 64 lowercase hex digits. Check support for the runtime limits first. The runner will never pull an image.

Copy `.env.example` to `.env` in the project directory and fill in only the applicable variables. Keep local configuration private. Run `uv run --frozen python code/ch04/runner.py`. For the optional local model path, start your local Ollama service with a model supporting JSON responses. Set `OLLAMA_MODEL` to its installed local name, then run `uv run --frozen python code/ch04/local.py`. A proposed expression other than the exact requested total is rejected.

### Optional Redis recovery

Use an isolated Redis 6.2 or compatible later test instance on 127.0.0.1 port 6379. The demonstration creates a unique stream and deletes that stream afterwards. It assumes a dedicated loopback development instance without an authentication requirement. Keep the service private. Never use a shared production broker for this lab.

~~~sh
uv run --frozen python code/ch07/queue_lab.py
TEST_REDIS=1 uv run --frozen python -m pytest -q
~~~

In PowerShell, set `$env:TEST_REDIS = "1"` before the test command. The demonstration uses zero idle time to reclaim a known stopped attempt. The separate restart test runs the SQLite work across fresh interpreters. Both labs create temporary databases.

### Optional spoken question

Install the local [whisper.cpp CLI](https://github.com/ggml-org/whisper.cpp) and [eSpeak NG](https://github.com/espeak-ng/espeak-ng). Confirm that `whisper-cli` and `espeak-ng` are available on the command path. Set `WHISPER_MODEL` to the absolute path of your compatible local English recognition model. Use your own recording of “What is a checkpoint?” at 16 kHz, mono, 16-bit PCM WAV, up to 15 seconds. Supply the real path in place of the example below.

~~~sh
uv run --frozen python code/ch08/voice.py question.wav
~~~

The file demo plays a known answer when it recognises the keyword. It prints the URI and three measured intervals. A missed keyword raises a clarification error. The model substitute checks one topic. The example does not capture the microphone or implement a continuous voice service.

### Rebuild the book

With Pandoc 3 installed, run `uv run --frozen python build.py` from `book-7`. Leave the sibling `style` folder in place. The EPUB appears inside `book-7/build`. The build uses Markdown source and the supplied cover image. The typography source for that cover is included.

## Reproducibility

Checked on 15 December 2026. See `TEST-REPORT.md` for the exact test boundary. The main book cites the protocol revision and official references by chapter. Later releases can change defaults, so reproduce the examples with the supplied lock before upgrading.
