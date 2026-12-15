# Before the first question

A student heard the wrong answer. The student had asked about a spoken lesson. The assistant quoted a real rule for a typed one. The citation opened perfectly.

That small mistake takes us through this volume. You will follow a reference, evaluate the answer, inspect a trace and decide how to recover when the index fails. You will restrict what the assistant may do, measure the work it spends and turn a complaint into a regression test.

**Production Agents** is the eighth volume of *Agentic AI with Python*. It assumes the Python and retrieval skills from earlier volumes and the voice and MCP reading interfaces from Shelf v5. A reader who knows Core Java can use the chapter bridges to connect familiar service patterns to Python.

## Two ways to read

On a first pass, follow the student. Read the short programs as worked examples. The printed output comes from the files in the companion. All chapter listings use fixed model responses and synthetic data. You can follow every calculation offline.

On a second pass, open the companion ZIP and start with its README. The examples use Python 3.12, uv and locked dependencies. From the book directory, run `uv sync --locked` and then `uv run --locked pytest -q`. The first installation needs package access. The tests use no paid key, model server or real library.

The optional local model path uses Ollama through its OpenAI-compatible chat interface. The optional trace viewer uses a local Phoenix server. Both appear under **Runs on your machine**. The example fixtures intentionally separate application logic from the variable behaviour of a live model.

The workbook contains the practice tasks and two project briefs. The programs in the book illustrate individual decisions. Your own Shelf repository is where those decisions come together.

## How to read the numbers

The cards, retention schedules, readers, incident, rates and benchmark populations are fictional. A seven-day text rule and a 48-hour voice rule let us test applicability. They say nothing about actual data retention in any product. Simulated times and processing units are labelled separately from real measurements.

A passing offline test confirms a particular contract in the supplied lab. Gate C requires a successful evaluation run in your own GitHub Actions workflow and a working feedback-to-evaluation path. Chapter 8 describes the evidence. Keep that distinction in mind when describing your project to an interviewer.
