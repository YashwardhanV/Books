# Part 5 : Agentic AI

**Evals and Shipping · Companion · Shelf v3**

Read the separate book EPUB in chapter order. In this folder, open `workbook-5/Workbook-5.epub` for the exercises, or edit your own copy of its Markdown source. The nine corresponding chapter manuscripts live in `book-5/chapters`. The labs show isolated mechanisms. Your own Shelf application, project answers, credentials and public deployment remain yours to build.

## Run the examples

Install uv and Python 3.12. Open a terminal in `book-5/code` and run these commands. Initial installation downloads the pinned packages. The regular tests use fake responses and need no API key or running model.

```sh
uv sync --locked --python 3.12
uv run --locked pytest -q
uv run --locked ruff check .
uv run --locked python ch02/paired.py
uv run --locked streamlit run ch06/chat.py
```

Stop the UI with Ctrl+C. It saves a local demo database called `votes.sqlite` in the working directory. Set VOTE_DB to choose another location. Keep the local labs private. The demo uses one synthetic actor, short-lived in-process credentials and simulated dependencies.

| Folder | Entry points | Purpose |
|---|---|---|
| ch01 | contract.py, test_golden.py | Validate and challenge a reply |
| ch02 | metrics.py, paired.py | Calculate scores, intervals and paired outcomes |
| ch03 | judge.py, calibrate.py, local.py | Grade evidence and measure disagreement |
| ch04 | ranks.py, claims.py | Score ranked hits and labelled claims |
| ch05 | auth.py, events.py | Test two credential forms and an event stream |
| ch06 | consume.py, votes.py, chat.py | Parse events, save feedback and display chat |
| ch07 | health.py, Dockerfile, compose.yaml | Rehearse liveness and readiness |
| ch08 | cost.py, smoke.py, deploy.yaml | Compare costs and inspect a release workflow |
| ch09 | trace.py, release.py | Detect stale links and apply an illustrative decision rule |

For any ordinary Python example, use `uv run --locked python ch04/ranks.py` with the relevant path. Keep the chapter files together. The recorded console outputs live in `expected.json`. The HTTP test client checks the order and content of messages. It cannot measure delivery timing through a real proxy.

## Runs on your machine

- For the optional judge, start a local Ollama server, select an installed chat model supporting JSON output and create a private `.env` in the code directory with OLLAMA_MODEL set to its exact name. Run `uv run --locked python ch03/local.py`. The decision depends on your model.
- For the container rehearsal, follow Chapter 7 inside `book-5/code/ch07`. Supply a fresh private `db_password.txt` without committing it. The imported probe stays deliberately unready. Use the supplied configuration only for a local rehearsal. Record immutable image digests before a real release.
- The Chapter 8 workflow is an inactive staging example. It assumes the code folder becomes your repository root. Review the branch, approved actions, account limits, secrets and target before enabling anything. No secret values or live project URLs are supplied.
- The companion includes no copied study books or model weights. Private source spans and actual model answers belong in your own controlled environment.

## Use the workbook files

The CSV and JSON Lines files express the same fifty draft cases. Do not append one to the other. Review every label against your edition of Part 4. Replace chapter hints with passage groups in your own index. The proposed negative cases refer only to the specified book. Keep these records and your review notes separate from indexed documents.

Use `observations.csv` for a row per attempt, `judge-review.csv` for independent labels and `Gate-B.md` to record the live result. The fields in `run-manifest.json` are intentionally empty until you run your own release. A model grade and a reviewer decision must remain distinguishable.

## Rebuild the reading edition

With Pandoc 3.1.11.1 or a compatible version and a POSIX shell, run `sh build.sh` from this folder. The result is a new EPUB beside this README. The Markdown chapters already contain the verified listing text. If you change a lab, update its listing, tests and expected output before rebuilding.
