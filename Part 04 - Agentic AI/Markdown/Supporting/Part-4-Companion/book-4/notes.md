# Reading notes

**Checked: 14 December 2026.** These links identify the interfaces and research behind the examples. The executable pins and test environment are recorded in the companion. Online manuals can advance beyond those versions. Recheck the relevant setting when your local results differ.

## Storage, vectors and search

- [Psycopg · Passing parameters](https://www.psycopg.org/psycopg3/docs/basic/params.html) explains how values reach PostgreSQL separately from statement text.
- [NumPy · Vector and matrix norms](https://numpy.org/doc/stable/reference/generated/numpy.linalg.norm.html) covers axes and retained dimensions in Chapter 2.
- [pgvector · Reference and tuning](https://github.com/pgvector/pgvector) documents operators, index construction, filtering and recall checks. Consult its [release history](https://github.com/pgvector/pgvector/blob/master/CHANGELOG.md) for version-dependent behaviour.
- [PostgreSQL · Row security](https://www.postgresql.org/docs/current/ddl-rowsecurity.html) describes policy evaluation, privileged roles and table ownership.
- [PostgreSQL · Text search controls](https://www.postgresql.org/docs/current/textsearch-controls.html) and [text search indexes](https://www.postgresql.org/docs/current/textsearch-indexes.html) explain weighting, query construction, matching and ranking.
- [Apache Lucene · BM25Similarity](https://github.com/apache/lucene/blob/main/lucene/core/src/java/org/apache/lucene/search/similarities/BM25Similarity.java) supplies a reference for positive IDF. The teaching ranker uses its own tokenisation and scoring scale.
- [Elastic · Reciprocal rank fusion](https://www.elastic.co/docs/reference/elasticsearch/rest-apis/reciprocal-rank-fusion) describes rank positions, window size and the fusion constant.

## Models and documents

- [Ollama · OpenAI compatibility](https://docs.ollama.com/api/openai-compatibility) and [embeddings](https://docs.ollama.com/capabilities/embeddings) describe the local interfaces used in Chapters 2, 6 and 8.
- [Sentence Transformers · Cross-encoder usage](https://www.sbert.net/docs/cross_encoder/usage/usage.html) explains joint scoring, re-ranking and model-specific output scales.
- [markdown-it-py · Parsing](https://markdown-it-py.readthedocs.io/en/latest/using.html) describes block tokens and source maps.
- [pypdf · Text extraction](https://pypdf.readthedocs.io/en/stable/user/extract-text.html) discusses reading order, scanned pages and ambiguous layout.
- [Pydantic · Models](https://docs.pydantic.dev/latest/concepts/models/) and [unions](https://docs.pydantic.dev/latest/concepts/unions/) document validation and discriminated response types.

## Four ideas behind Chapter 7

- Gao and colleagues, [Precise Zero-Shot Dense Retrieval without Relevance Labels](https://arxiv.org/abs/2212.10496), introduce hypothetical document embeddings. The chapter adds an original-query branch and a small rank-fusion demonstration.
- Anthropic, [Introducing Contextual Retrieval](https://www.anthropic.com/research/contextual-retrieval), describes contextualising individual chunks before indexing. The first implementation here uses a deterministic heading path.
- Liu and colleagues, [Lost in the Middle](https://arxiv.org/abs/2307.03172), examine how position affects use of information in long contexts. Their observations motivate a local evaluation.
- Edge and colleagues, [From Local to Global](https://arxiv.org/abs/2404.16130), describe graph-based query-focused summarisation. The two-edge example teaches provenance and relationship types. A complete community-summarisation pipeline requires additional work.

## Reports and spreadsheets

- [PostgreSQL · GRANT](https://www.postgresql.org/docs/current/sql-grant.html), [CREATE VIEW](https://www.postgresql.org/docs/current/sql-createview.html) and [SET TRANSACTION](https://www.postgresql.org/docs/current/sql-set-transaction.html) explain access and transaction behaviour.
- [PostgreSQL · Client settings](https://www.postgresql.org/docs/current/runtime-config-client.html) covers search paths and timeouts. [Aggregate functions](https://www.postgresql.org/docs/current/functions-aggregate.html) explains empty input.
- [openpyxl · Workbook tutorial](https://openpyxl.readthedocs.io/en/stable/tutorial.html) covers worksheet access, iteration and loading options.
- [uv · Locking and syncing](https://docs.astral.sh/uv/concepts/projects/sync/) describes how to reproduce the companion environment.
