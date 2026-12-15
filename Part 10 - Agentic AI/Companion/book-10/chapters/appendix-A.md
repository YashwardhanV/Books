# Appendix A · The same agent in Spring AI

## From the Python loop to a Java host

Book 6 introduced an engine that asks a model for the next action, checks that action, executes an allowed tool and feeds an observation back. The engine decides when to stop. Java can express the same separation with ordinary functions. Spring AI supplies model, memory, vector and tool adapters.

**Checked: 15 December 2026.** The companion targets Java 21, Spring Boot 3.5.9 and Spring AI 1.1.2. It pins those versions for this example. The Java source compiled against those dependencies. Six JUnit tests passed with fake decisions and a local tool. The optional infrastructure path needs local services and remains a separate integration check.

The small Java engine has a deliberately limited language. On the first turn the model can propose LOOKUP or REFER. On the second it can propose SHOW or REFER. The only successful observation is the approved synthetic key R4. A different action, an empty result or a second lookup ends in referral.

The model never chooses the tenant, query filter, quote or maximum turns. This gives you a useful contrast between the flexibility of the decision step and the simplicity of the host. In the structured production path you might remove the decision call entirely.

### A complete Java run

The following class runs without a model, database or Spring context. Its run method uses the same logic as the Spring example. The first function plays the model. The second plays a read-only tool. The main method also demonstrates what happens when a decision tries to skip the lookup.

**Complete listing**

```
package field;

import java.util.function.Function;

public class Loop {
    static String run(Function<String,String> propose,
                      Function<String,String> read) {
        String state = "Find West R4. Return LOOKUP or REFER.";
        for (int i = 0; i < 2; i++) {
            String action = propose.apply(state);
            if ("LOOKUP".equals(action) && i == 0) {
                String observed = read.apply("West R4");
                if (!"R4".equals(observed)) {
                    return "refer";
                }
                state = "R4 found. Reply SHOW or REFER.";
            } else if ("SHOW".equals(action) && i == 1) {
                return "R4 | 14 days from delivery";
            } else {
                return "refer";
            }
        }
        return "refer";
    }

    public static void main(String[] args) {
        String result = run(
            s -> s.startsWith("Find") ? "LOOKUP" : "SHOW",
            q -> "R4");
        System.out.println(result);
        System.out.println(run(s -> "SHOW", q -> "R4"));
    }
}
```

**Expected output**

```
R4 | 14 days from delivery
refer
```

Changing the first proposal to SHOW cannot bypass the lookup. A second LOOKUP also fails. The model can propose an action only within the state the host recognises. The stored string R4 stands for a previously reviewed record. Replace the fixed rendering with an authorised record lookup when adapting the design.

In a larger engine you might represent actions with a sealed interface and records. Keep the parser responsible for shape and the policy responsible for permission. A syntactically valid call can still be outside the permitted task. Before any consequential operation, bind approval to the user, exact arguments, expiry and operation identifier. None of the example tools performs such a write.

## Spring components in the companion

Open the spring folder in the ZIP. The Maven project imports a bill of materials, usually called a BOM. It aligns Spring AI dependencies. The dependencies supply an Ollama model, JDBC chat memory, a pgvector store and an MCP client. A command-line runner wires those components around the small engine.

### ChatClient and Advisors

ChatClient builds a model interaction from a prompt, optional context, tools and output settings. The companion injects its builder and creates a client with a memory advisor. An Advisor intercepts part of the request or response process. It can add context, make observations or manage memory.

The main path sends a short state description through the client and reads the returned content. The engine accepts only the exact permitted word. A model that emits surrounding explanation will produce a referral. You could use a structured output contract and explicit validation if the task needed more fields.

The order of advisors matters. An observation step that records the complete augmented prompt can copy private history. Decide which fields may cross each boundary. An advisor that adds retrieved content must use the same authority as any ordinary search service. Central placement makes a policy easier to reuse but does not make the policy correct.

The Python series uses Ollama's OpenAI-compatible endpoint for local language calls. This Java example uses Spring AI's native Ollama integration with the same kind of local model server. Configuration differs between those clients. No paid key is required by the examples.

### JDBC memory

JDBC is Java's database connectivity API. The starter supplies a chat memory repository. MessageWindowChatMemory uses that repository and maintains a bounded window. The example asks for six messages, generates a fresh conversation identifier and clears the conversation at the end of the run.

A window size is an instruction about context management. It cannot by itself guarantee comprehensive deletion from databases, logs and backups. The cleanup block helps during the normal command lifecycle. An abrupt process termination can prevent cleanup. Use an explicit storage and retention procedure for any real service.

In a web application, derive the permitted conversation from the authenticated principal and tenant. A caller who knows a conversation identifier still needs permission to read it. Store source references so a later turn can recheck access. Serialise or version concurrent updates to the same conversation when order matters.

### The vector store

The pgvector integration stores and searches embeddings in PostgreSQL. The runner asks for the nearest two records matching a fixed demonstration tenant and code. It accepts one matching record and verifies its metadata again. Two returned records are treated as ambiguous. Zero results cause referral.

A similarity query can miss rows. Even asking for two results cannot establish uniqueness of a business key. Enforce that invariant in an authoritative relational table. The vector query here illustrates the adapter and a defensive metadata check. It cannot replace the source-of-truth rule or a tenant policy enforced by the database.

The companion includes an optional seed profile for a fresh demonstration database. It writes one invented record with the expected metadata. Keep the same embedding model and dimensions for indexing and querying. Never let the tutorial initialise schemas in an existing customer database.

### Tool calling and the MCP client

The separate tools mode registers a small region lookup with the Tool annotation. A local budget permits one successful invocation. The model can request the tool through Spring AI's automatic calling path. Automatic calling is convenient when the tool set is narrow and read-only.

Model Context Protocol, or MCP, defines how clients and servers exchange capabilities and requests. The optional profile connects to a trusted local demonstration server over Streamable HTTP. Spring can expose discovered tools as callbacks. The runner selects at most one callback matching the exact synthetic tool name public_edition.

A tool's name cannot authenticate its server. In a real deployment, validate the endpoint, server identity, schema and user authorisation separately. An installation that prefixes names may expose a different callback name. The example ignores that callback. Inspect the actual registered name in a controlled environment before changing the allowlist.

The automatic demonstration and the bounded host are different paths. The automatic demonstration does not impose the host's two-turn loop on remote callbacks. It prints a completion message without claiming a model called any particular tool. Verify invocation using a controlled test server and its request counter. Use host-controlled execution when a hard budget or approval is required.

## Testing the boundary

From the spring directory, the command `mvn test` runs the fake tests. Its expected summary includes six tests and zero failures including the standalone example check. The output test captures the R4 card and referral. No model server is needed for these tests.

**Runs on your machine.** The companion's Spring guide describes the environment settings for the live path. Start with a disposable local database and compatible model files. Confirm the memory repository, metadata filter and vector dimensions separately. A language model may return an unexpected word, so successful infrastructure can still lead to referral.

If the Java version produces different answers from the Python version, compare intermediate observations first. Did both select the same tenant, revision and source? Did they truncate history at the same place? Did the model see the same available actions? Only compare generated wording once those boundaries agree.

A useful migration preserves behaviour where the contract is strict and documents variation where language is allowed. You can replace Python with Java, or Java with Python, without changing who is permitted to read the West draft. That is the central design lesson of this appendix.
