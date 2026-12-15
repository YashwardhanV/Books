# Appendix C · Further reading

## Four starting points

**Checked: 15 December 2026.** These links point to primary material and project documentation. Use the edition matching your installation. A moving documentation page may describe a different release from the one pinned in the companion.

**Anthropic, [Building effective agents](https://www.anthropic.com/engineering/building-effective-agents).** Read this alongside Chapter 5. Compare the steps the application can specify in advance with those that genuinely require a decision at runtime. The desk case provides a useful example of how much work a fixed workflow can do.

**Chip Huyen, [AI Engineering](https://www.oreilly.com/library/view/ai-engineering/9781098166298/).** This book connects model behaviour with system evaluation, data and serving. The [author's companion repository](https://github.com/chiphuyen/aie-book) is a useful starting point for further reading. This series requires no purchase.

**OWASP, [Top 10 for LLM Applications](https://genai.owasp.org/llm-top-10/).** Use the categories to structure a design review. Start with the boundaries around untrusted documents, sensitive information, tool authority and consumption limits. Pair each relevant risk with a specific application control and a way to check it.

**[Model Context Protocol specification](https://modelcontextprotocol.io/specification/latest).** Begin with the roles of host, client and server. Then read the sections on capabilities and tools. Record the protocol version negotiated by your implementation before relying on an example from the latest specification.

## Identity, privacy and data access

- [OpenID Connect Core 1.0](https://openid.net/specs/openid-connect-core-1_0.html) covers identity claims and the validation of ID tokens. Section 3.1 follows the authorisation code flow.
- [RFC 9700](https://www.rfc-editor.org/rfc/rfc9700.html) describes current OAuth security practice. Read it with [RFC 7636](https://www.rfc-editor.org/rfc/rfc7636.html) for PKCE.
- India's [Digital Personal Data Protection Act, 2023](https://www.meity.gov.in/static/uploads/2024/02/Digital-Personal-Data-Protection-Act-2023.pdf) gives the definitions and obligations discussed in Chapter 2. Read the [commencement notification](https://www.meity.gov.in/static/uploads/2025/11/c56ceae6c383460ca69577428d36828b.pdf) alongside the [Ministry's rules and notices](https://www.meity.gov.in/documents/act-and-policies/digital-personal-data-protection-rules-2025-gDOxUjMtQWa). Check applicable amendments and effective dates for the intended deployment.
- The [official GDPR text](https://eur-lex.europa.eu/eli/reg/2016/679/oj/eng) provides definitions, scope and obligations. Start with Articles 3 to 6, then follow the processing activity into the relevant rights and safeguards.
- [PostgreSQL row security](https://www.postgresql.org/docs/current/ddl-rowsecurity.html) explains which roles are subject to row policies. The [pgvector project](https://github.com/pgvector/pgvector) documents distance operators, exact search, approximate indexes and filtering.

## Python, documents and local inference

- The [Python 3.12 library reference](https://docs.python.org/3.12/library/) covers built-in types, file operations, CSV processing, subprocesses and testable command-line programs.
- [Pydantic 2.12 models](https://docs.pydantic.dev/2.12/concepts/models/) explains model construction and validation. Read the configuration notes before using frozen models with mutable nested objects.
- [uv](https://docs.astral.sh/uv/), [pytest](https://docs.pytest.org/en/stable/) and [Ruff](https://docs.astral.sh/ruff/) support dependency resolution, executable checks and linting. The ZIP includes a lockfile and a record of the checks.
- [Tesseract command-line usage](https://tesseract-ocr.github.io/tessdoc/Command-Line-Usage.html) explains page segmentation and structured recognition output. The scanner uses tab-separated values so coordinates survive.
- [Ollama documentation](https://docs.ollama.com/) covers the local service. The [compatibility guide](https://docs.ollama.com/api/openai-compatibility) describes supported OpenAI-style calls. A compatible route does not imply identical behaviour for every model.
- For earlier Shelf components, consult [FastAPI](https://fastapi.tiangolo.com/), [SQLAlchemy](https://docs.sqlalchemy.org/), [NumPy](https://numpy.org/doc/), [pandas](https://pandas.pydata.org/docs/), [PyTorch](https://docs.pytorch.org/), [LangGraph](https://docs.langchain.com/oss/python/langgraph/overview), [LangChain](https://docs.langchain.com/oss/python/langchain/overview), [Google ADK](https://google.github.io/adk-docs/) and [vLLM](https://docs.vllm.ai/). Those packages are outside the Python dependency set for this volume.

## Java and Spring AI

- [Java 21](https://docs.oracle.com/en/java/javase/21/docs/api/), [Maven](https://maven.apache.org/guides/introduction/introduction-to-the-lifecycle) and [JUnit](https://junit.org/junit5/docs/current/user-guide/) cover the language APIs, build phases and unit tests used by Appendix A.
- [Spring Boot 3.5](https://docs.spring.io/spring-boot/3.5/reference/) explains external configuration and profiles. [Spring AI setup](https://docs.spring.io/spring-ai/reference/getting-started.html) explains dependency management.
- [ChatClient](https://docs.spring.io/spring-ai/reference/1.1/api/chatclient.html), [chat memory](https://docs.spring.io/spring-ai/reference/1.1/api/chat-memory.html) and [tool calling](https://docs.spring.io/spring-ai/reference/1.1/api/tools.html) describe the interfaces used by the Java runner.
- Read the [MCP client starter](https://docs.spring.io/spring-ai/reference/1.1/api/mcp/mcp-client-boot-starter-docs.html) together with the server's transport and naming rules.
- The integration guides for [Ollama chat](https://docs.spring.io/spring-ai/reference/api/chat/ollama-chat.html), [Ollama embeddings](https://docs.spring.io/spring-ai/reference/api/embeddings/ollama-embeddings.html) and [pgvector](https://docs.spring.io/spring-ai/reference/api/vectordbs/pgvector.html) cover the optional local services. Check the version selector before copying a property.

## Where the series ends

The most useful question to take away from these references is a small one. What would you need to observe before trusting this answer?

For Mira, it was a date and a clause she could open. For the operator, it was the revision each server had actually loaded. For the reviewer, it was the passage that never reached an unauthorised reader. For you, it may be a single failing test that explains why the next version of Shelf should exist.
