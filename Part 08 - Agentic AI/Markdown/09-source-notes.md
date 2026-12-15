# Source notes

**Checked: 15 December 2026.** These links identify the technical references used for the examples and terminology. The package lock in the companion records the tested versions. The text and programs are original teaching examples. Product interfaces may change after this edition.

## Research and evaluation

- [Pydantic models](https://docs.pydantic.dev/latest/concepts/models/) covers the model types used for structured proposals and records.
- [Ollama compatibility](https://docs.ollama.com/api/openai-compatibility) and [Python HTTP clients](https://docs.python.org/3.12/library/http.client.html) support the optional loopback example.
- [Python collection types](https://docs.python.org/3.12/library/collections.html) explains the counter operations used for repeated calls.
- [pytest assertions](https://docs.pytest.org/en/stable/how-to/assert.html) and [Ruff checks](https://docs.astral.sh/ruff/linter/) describe the checks in the companion.
- [uv with GitHub Actions](https://docs.astral.sh/uv/guides/integration/github/) and [GitHub protected branches](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-protected-branches/about-protected-branches) distinguish a workflow run from a required merge check.

## Traces and recovery

- OpenTelemetry's Python references cover [instrumentation](https://opentelemetry.io/docs/languages/python/instrumentation/), [sampling](https://opentelemetry-python.readthedocs.io/en/latest/sdk/trace.sampling.html), [span processors](https://opentelemetry-python.readthedocs.io/en/latest/sdk/trace.export.html) and [OTLP exporters](https://opentelemetry-python.readthedocs.io/en/latest/exporter/otlp/otlp.html).
- [Phoenix self-hosting with Docker](https://arize.com/docs/phoenix/self-hosting/deployment-options/docker) describes its local viewer and collector.
- [Timeouts, retries and backoff with jitter](https://aws.amazon.com/builders-library/timeouts-retries-and-backoff-with-jitter/) and [the circuit breaker pattern](https://learn.microsoft.com/en-us/azure/architecture/patterns/circuit-breaker) provide further examples of bounded recovery.

## Risk and defensive design

- The ten risk names and numbering in Chapter 5 follow the [OWASP Top 10 for LLM Applications, 2025 edition](https://genai.owasp.org/llm-top-10/). The study-library scenarios illustrate the categories.
- [Simon Willison's essay on the lethal trifecta](https://simonwillison.net/2025/Jun/16/the-lethal-trifecta/) introduces the three-capability risk discussed in Chapter 6.
- The OWASP guides to [logging](https://cheatsheetseries.owasp.org/cheatsheets/Logging_Cheat_Sheet.html), [secrets management](https://cheatsheetseries.owasp.org/cheatsheets/Secrets_Management_Cheat_Sheet.html) and [output encoding](https://cheatsheetseries.owasp.org/cheatsheets/Cross_Site_Scripting_Prevention_Cheat_Sheet.html) cover destination-specific safeguards.
- [PostgreSQL row security](https://www.postgresql.org/docs/current/ddl-rowsecurity.html) explains role and ownership behaviour. [Python HTML utilities](https://docs.python.org/3.12/library/html.html) documents the text escaping operation.

## Accounting and feedback

- The cost comparisons in Chapter 7 use stated assumptions and arithmetic. No provider price or measured hardware performance is implied.
- [Python SQLite](https://docs.python.org/3.12/library/sqlite3.html) covers the local feedback store. The [transactional outbox pattern](https://docs.aws.amazon.com/prescriptive-guidance/latest/cloud-design-patterns/transactional-outbox.html) describes the durable handoff discussed in Chapter 8.

The next volume is *Frameworks, Fine-tuning and Serving*. Keep the comparison cases and release reports from this volume. They will give you a baseline when you change how the same questions are answered.
