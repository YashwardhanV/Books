# Reference guide

**Checked: 14 December 2026** · These links open the official documentation. Most examples use local data. The database and server demonstrations are marked separately.

## 1 · Python and the project tools

**Why the first import prints.** The Python tutorial covers [modules and compiled files](https://docs.python.org/3.12/tutorial/modules.html). Follow the [import system](https://docs.python.org/3.12/reference/import.html) for the module cache and [the top-level environment](https://docs.python.org/3.12/library/__main__.html) for the guard.

**What a name means.** Start with the [Python data model](https://docs.python.org/3.12/reference/datamodel.html). The [programming FAQ](https://docs.python.org/3.12/faq/programming.html) discusses names shared across lists. The [glossary](https://docs.python.org/3.12/glossary.html) defines duck typing.

**Tracing a function.** The [interpreter tutorial](https://docs.python.org/3.12/tutorial/interpreter.html) explains the prompt and command options. The [disassembler](https://docs.python.org/3.12/library/dis.html) describes CPython instructions. See [built-in functions](https://docs.python.org/3.12/library/functions.html) for `type` and `print`.

**What a writer promises.** Compare [callable objects](https://docs.python.org/3.12/library/collections.abc.html) with [type annotations](https://docs.python.org/3.12/library/typing.html). The [mypy guide](https://mypy.readthedocs.io/en/stable/getting_started.html) explains the separate checking step.

**Running the chapter.** Astral documents [installation](https://docs.astral.sh/uv/getting-started/installation/), [projects](https://docs.astral.sh/uv/guides/projects/), [locked environments](https://docs.astral.sh/uv/concepts/projects/sync/), [command options](https://docs.astral.sh/uv/reference/cli/) and [Jupyter integration](https://docs.astral.sh/uv/guides/integration/jupyter/).

**Checking the results.** See the [Ruff tutorial](https://docs.astral.sh/ruff/tutorial/), [pytest introduction](https://docs.pytest.org/en/stable/getting-started.html) and [pytest fixtures](https://docs.pytest.org/en/stable/how-to/fixtures.html). The package example also uses [subprocess](https://docs.python.org/3.12/library/subprocess.html) to start fresh interpreters.

## 2 · The core language through Java eyes

[Built-in types](https://docs.python.org/3.12/library/stdtypes.html) · [Functions](https://docs.python.org/3.12/tutorial/controlflow.html) · [Containers](https://docs.python.org/3.12/tutorial/datastructures.html)

## 3 · Objects and types

[Classes](https://docs.python.org/3.12/tutorial/classes.html) · [Data classes](https://docs.python.org/3.12/library/dataclasses.html) · [Protocols](https://mypy.readthedocs.io/en/stable/protocols.html) · [Enumerations](https://docs.python.org/3.12/library/enum.html)

## 4 · Idiomatic Python

[Errors](https://docs.python.org/3.12/tutorial/errors.html) · [Iterators](https://docs.python.org/3.12/library/itertools.html) · [Function tools](https://docs.python.org/3.12/library/functools.html) · [Project layout](https://packaging.python.org/en/latest/discussions/src-layout-vs-flat-layout/)

## 5 · Pydantic and data contracts

[Models](https://docs.pydantic.dev/latest/concepts/models/) · [Fields](https://docs.pydantic.dev/latest/concepts/fields/) · [Settings](https://docs.pydantic.dev/latest/concepts/pydantic_settings/) · [JSON Schema](https://docs.pydantic.dev/latest/concepts/json_schema/)

## 6 · Concurrency

[Tasks](https://docs.python.org/3.12/library/asyncio-task.html) · [Semaphores](https://docs.python.org/3.12/library/asyncio-sync.html) · [HTTPX](https://www.python-httpx.org/async/) · [Worker pools](https://docs.python.org/3.12/library/concurrent.futures.html)

## 7 · Testing and code quality

[Parameterization](https://docs.pytest.org/en/stable/how-to/parametrize.html) · [Mock transport](https://www.python-httpx.org/advanced/transports/) · [Coverage](https://pytest-cov.readthedocs.io/en/latest/reporting.html) · [Hooks](https://pre-commit.com/)

## 8 · Working with data

[Arrays](https://numpy.org/doc/stable/user/absolute_beginners.html) · [Broadcasting](https://numpy.org/doc/stable/user/basics.broadcasting.html) · [Polars](https://docs.pola.rs/user-guide/getting-started/) · [File formats](https://docs.pola.rs/api/python/stable/reference/io.html)

## 9 · Web APIs with FastAPI

[Request bodies](https://fastapi.tiangolo.com/tutorial/body/) · [Dependencies](https://fastapi.tiangolo.com/tutorial/dependencies/) · [Handling errors](https://fastapi.tiangolo.com/tutorial/handling-errors/) · [Testing](https://fastapi.tiangolo.com/tutorial/testing/)

## 10 · Databases from Python

[Driver](https://www.psycopg.org/psycopg3/docs/basic/usage.html) · [Sessions](https://docs.sqlalchemy.org/en/20/orm/session_basics.html) · [Migrations](https://alembic.sqlalchemy.org/en/latest/tutorial.html) · [Containers](https://hub.docker.com/_/postgres)

[PostgreSQL transactions](https://www.postgresql.org/docs/16/tutorial-transactions.html) · [Parameter binding](https://www.psycopg.org/psycopg3/docs/basic/params.html) · [PostgreSQL dialect](https://docs.sqlalchemy.org/en/20/dialects/postgresql.html)
