# Java companion

Use Java 21 and Maven 3.9. The project pins Spring Boot 3.5.9 and Spring AI 1.1.2. The compiler plugin uses Eclipse. Maven needs network access on the first dependency download.

Run from this directory.

```sh
mvn test
java -cp target/classes field.Loop
```

Expect six passing JUnit tests. The standalone class prints the following two lines.

```text
R4 | 14 days from delivery
refer
```

## Runs on your machine

The following optional demonstration needs local services. It was compiled but was not run against those services. Use an empty, disposable PostgreSQL database with pgvector and the extensions required by the Spring AI pgvector starter available. The sample enables automatic schema creation and JDBC memory initialisation for practice. Keep it away from real databases.

Select a local Ollama chat model, a local embedding model and the embedding model's actual dimension. Both models must already be available at localhost port 11434. For tools mode, select a chat model that supports tool calling. Supply these environment variables through your shell or private environment loader. Spring Boot does not automatically read a plain .env file.

- DEMO_JDBC_URL for the disposable database JDBC address
- DEMO_DB_USER and DEMO_DB_PASSWORD for its isolated demo account
- DEMO_CHAT and DEMO_EMBED for the installed model identifiers
- DEMO_DIMENSIONS for the embedding length compatible with the index

Run the seed profile once on a fresh demo store. The command adds one synthetic document. Running it twice can create duplicate candidates. Recreate the disposable store before reseeding.

```sh
mvn spring-boot:run -Dspring-boot.run.profiles=seed
mvn spring-boot:run
```

The seed path should print “Seeded one synthetic record”. The default run can return the R4 card or refer depending on the model and vector match. A service error can abort the demonstration. The host uses a fresh memory ID per run and checks only the fixed synthetic scope.

The optional local tool demonstration uses a different path.

```sh
mvn spring-boot:run -Dspring-boot.run.arguments=tools
```

For a trusted local test MCP server only, enable the mcp profile with the tools argument. Configure Streamable HTTP at localhost port 8088 and /mcp. The optional callback must be registered with the exact name public_edition. Keep the demo server limited to a harmless read-only operation on synthetic data.

```sh
mvn spring-boot:run -Dspring-boot.run.profiles=mcp -Dspring-boot.run.arguments=tools
```

A successful client completion prints “Tool demo finished”. It does not prove a remote callback ran. Inspect the controlled server counter. Automatic tools mode does not provide the host's two-turn limit. Use only the bounded Loop class for the deterministic demonstration. Stop local services and remove the disposable database through your normal development tools afterwards.
