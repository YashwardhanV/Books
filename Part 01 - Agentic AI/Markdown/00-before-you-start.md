# Part 1 : Agentic AI

**Python for Java Developers**

AGENTIC AI WITH PYTHON   /   BOOK 01

**From your first import to a tested database service**

A reader opens a study app and asks for the chapter they were reading yesterday. Before a language model can help, your program has to find the right book, keep the chapter order intact and know what happened if storage failed. This book teaches you to build that foundation.

You already know Core Java. Bring your understanding of objects, collections, exceptions and tests. Keep an eye on places where the same familiar spelling promises something different in Python. A surprisingly large share of the bugs in these pages come from a reasonable Java assumption.

You’ll follow a reading room through a series of small programs. The opening mistake produces an extra reading slip. The final mistake threatens to erase a packet during a failed replacement. Along the way, you’ll see how to make both failures reproducible.

The running project is **Shelf**, a service for your own Markdown study books. Each chapter ends with a design decision for Shelf. The final chapter gives you the acceptance checks for version zero. You’ll write your own implementation. No model, paid API or cloud account is required for this volume.

## Set up once

Install [uv](https://docs.astral.sh/uv/getting-started/installation/), a tool that manages Python versions, project environments and packages. Open a terminal in a new folder called `reading-room`. A terminal is the window where you run commands.

Save the following configuration as `pyproject.toml` in that folder. Keep the ordinary straight quotes shown in the code. The project uses Python 3.12 so the bytecode demonstration has a predictable target. These pins record a working combination of direct dependencies.

``` toml
[project]
name = "reading-room"
version = "1.0.0"
requires-python = ">=3.12,<3.13"
dependencies = [
 "python-dotenv==1.2.2",
 "anyio==4.11.0",
 "pydantic==2.12.5",
 "pydantic-settings==2.12.0",
 "httpx==0.28.1",
 "pytest==8.4.2",
 "pytest-cov==7.0.0",
 "ruff==0.13.2",
 "mypy==1.18.2",
 "pre-commit==4.3.0",
 "numpy==2.3.5",
 "polars==1.35.2",
 "fastapi==0.121.3",
 "uvicorn==0.38.0",
 "psycopg[binary]==3.2.13",
 "sqlalchemy==2.0.44",
 "alembic==1.17.2"
]
[tool.mypy]
strict = true
[tool.ruff]
line-length = 41
```

Run `uv sync --python 3.12` in that folder. Expect a project environment called `.venv` and a lock file called `uv.lock`. The first sync needs an internet connection to fetch tools. Keep the lock file for repeatable installs. With that file in place, `uv sync --locked` checks that it still agrees with your project.

Create a directory for each chapter inside `reading-room`, naming them `ch01` through `ch10`. Run each chapter’s commands from its own directory. uv finds the project configuration in the parent directory. Save files belonging to one chapter together so they can import one another.

## How to read a listing

A filename above a Python listing tells you what to save. For example, run `bookmark.py` with `uv run python bookmark.py`. Listings headed by a pytest command give the exact command instead. Save the code under the final filename in that command. Read the expected output below the listing before moving on.

Indentation is part of Python’s grammar. Use four spaces for each block. On a narrow screen a long line may wrap visually. When copying a program, keep the logical line together. A statement inside open parentheses can span several source lines.

Several examples use a local substitute for a remote service. Their output is repeatable without a network. The optional Jupyter interface, local web server and Docker-backed database steps need the corresponding software on your machine. You can work through the in-process HTTP tests and the SQLite transaction examples without starting those servers.

Type hints, style checks and behavioural tests answer different questions. From one chapter’s folder, use `uv run mypy --strict .` for types and `uv run ruff check .` for common source issues. Use `uv run pytest -q` where the chapter supplies test files. A folder with no tests will report that none were collected.

## Your route through the book

**Chapters 1–4** follow a program from import to execution. You’ll read unfamiliar signatures, manage mutable state and trace lazy work through a file.

**Chapters 5–7** follow data across boundaries. You’ll reject bad messages, manage overlapping requests and reproduce an outage without waiting for one.

**Chapters 8–10** follow data into a table, through an HTTP interface and into a transaction. You’ll learn how to prove that a failed update leaves the previous version available.

The workbook pointers identify practice material kept separate from this reading edition. All chapter explanations, required example code and expected results are here. The table of contents links each chapter and its main sections.

**Checked: 14 December 2026** · The reference guide at the end links the documentation used for this edition. The examples target the versions above.
