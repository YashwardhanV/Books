# Before you start

*Agentic AI with Python · Book 4 of 10*

**Retrieval and RAG**

A student opens a chapter in Shelf and asks how many times to retry a failed operation. The answer is correct. The student closes the chapter and asks the same question across all their books. Now the answer comes from an old edition. The system even supplies a working citation.

In Part 3 the reader chose the chapter. That single click did several jobs. It resolved the book, selected the edition and limited the text that could influence the model. This volume gives those jobs to your application. You will learn how to investigate a wrong answer even when every individual component appears to work.

Retrieval means selecting material relevant to a request. Retrieval-augmented generation, or RAG, uses that material when producing an answer. The running project is **Shelf v2**, a study assistant that searches your collection, cites chapters and recognises when the books cannot support a claim.

## Three threads to follow

**Atlas and Relay** are fictional technical manuals. Their examples keep the arithmetic small enough to check by hand. Atlas introduces a reply budget. Relay contains an exception to a general retry rule. The error codes and policies belong only to these teaching examples.

**Reading Room** follows one student across all eight chapters. The student asks questions in English and Hindi about a library guide. A correction changes the relevant edition. A sentence crosses a page boundary. A calendar and a table eventually become necessary. Each chapter adds a different piece of the answer.

**Shelf** is your own implementation. The chapters teach isolated techniques. The workbook gives you the build tasks, acceptance checks and two projects. The companion contains the chapter sources and executable labs. Keep your personal Shelf repository separate so the design decisions remain yours.

## How to run the examples

You should be comfortable with Core Java, the Python material in Part 1 and the local model client from Part 3. The companion targets Python 3.12 or 3.13 with uv. Its README gives the commands for setup and testing. A few examples import a neighbouring file. Run the complete chapter folder together.

Use a disposable PostgreSQL database with pgvector installed for the database examples. The setup demonstrations create temporary data or short-lived roles and schemas. They belong in a separate lab environment. Use restricted credentials in your application.

The local model examples use Ollama through its OpenAI-compatible interface. The optional cross-encoder reads a model directory on your machine. No paid key is needed. You supply any local model weights. The tests substitute controlled responses, so you can study each boundary before choosing a model.

**Expected output** follows a deterministic example. **Example run** shows measured values that can vary. **Test-double output** shows what a controlled substitute returned. A script labelled **Runs on your machine** needs a local service or model for its live behaviour. Its output can vary with your installation.

## The question to keep asking

When a reply is wrong, find the first place where the required evidence disappeared or changed meaning. That could happen during extraction, search, ranking, context selection, generation or display. A good trace makes those stages visible without turning your student's private notes into a permanent log.
