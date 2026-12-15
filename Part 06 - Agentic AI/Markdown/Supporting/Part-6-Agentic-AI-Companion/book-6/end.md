# Reference desk {#references}

## Vocabulary by decision

**Who asks for work?** A tool call is a structured proposal. A dispatcher maps an accepted name to a known handler. An observation records what happened after execution.

**When does the run stop?** A step bounds one model decision in this book. A deadline limits the time available to the whole run. A terminal status explains why automatic work stopped.

**What survives a retry?** An intent identifies one desired effect. An idempotency key connects attempts to that intent. A receipt identifies the accepted operation or its result.

**Who owns the next reply?** A worker returns an assigned result. A handoff transfers responsibility. A supervisor decides which work remains useful.

**What may be remembered?** Working memory supports the current task. Episodes describe events. A semantic preference records an applicable fact. Scope and retention determine eligibility.

**What did the person approve?** A snapshot captures the proposed effect. A checkpoint preserves the waiting state. A commit attempts the reviewed change. A receipt records its outcome.

## Technical notes

**Checked: 15 December 2026.** These primary references document the interfaces used in the examples. Links are optional. Reading the chapters and running the scripted models requires no access to these pages.

- **Chapters 1 and 9.** The [OpenAI function-calling guide](https://platform.openai.com/docs/guides/function-calling) explains tool selection and responses. See [Ollama compatibility](https://docs.ollama.com/api/openai-compatibility) and [local tool calling](https://docs.ollama.com/capabilities/tool-calling) for provider-specific behaviour.
- **Chapters 1, 3 and 6–9.** Pydantic documents [JSON Schema](https://docs.pydantic.dev/latest/concepts/json_schema/), [model validation](https://docs.pydantic.dev/latest/concepts/models/) and [strict mode](https://docs.pydantic.dev/latest/concepts/strict_mode/).
- **Chapters 1, 2, 4 and 9.** Python documents [coroutines, task groups and timeouts](https://docs.python.org/3.12/library/asyncio-task.html) and the [event loop clock](https://docs.python.org/3.12/library/asyncio-eventloop.html).
- **Chapters 2–8.** The Python references for [dataclasses](https://docs.python.org/3.12/library/dataclasses.html), [collections](https://docs.python.org/3.12/library/collections.html) and [type annotations](https://docs.python.org/3.12/library/typing.html) cover the small state records and interfaces.
- **Chapter 9.** The [Python sqlite3 reference](https://docs.python.org/3.12/library/sqlite3.html) covers bound parameters. SQLite documents the [query-only setting](https://www.sqlite.org/pragma.html#pragma_query_only). Python documents the [HTTP request interface](https://docs.python.org/3.12/library/urllib.request.html).
- **Companion.** See the [uv project guide](https://docs.astral.sh/uv/guides/projects/), [Ruff linter](https://docs.astral.sh/ruff/linter/), [pytest documentation](https://docs.pytest.org/en/stable/) and [python-dotenv documentation](https://pypi.org/project/python-dotenv/).

The example programs are written for this volume. Their tiny search index and study records are artificial. The material follows the supplied series map, build strategy and Agents by Hand syllabus by Yashwardhan Verma.
