# Agentic AI with Python · Pilot style guide

Write for a Core Java developer who is new to Python and AI engineering. Introduce one concrete problem, make the result observable and explain why it happened. Prefer second person, plain English and sentences under 25 words. Define a new term at first use. Mark quickly changing claims with the date checked and link official documentation.

## Chapter order

Use a single Markdown file with a chapter heading, then these second-level headings in order. Use third-level headings for steps that need them.

1. What you will build. One paragraph under 150 words.
2. Java bridge. A short comparison with its limits.
3. Concepts. Explain the model. Use one table or diagram only where useful.
4. Build it. Give complete runnable listings with expected results.
5. What goes wrong. Use three to five cases with clues, causes and repairs.
6. Interview corner. Give three questions and short answers.
7. Shelf step. Describe a concrete behaviour or decision when relevant. Leave the implementation to the reader.
8. Recap. Use five takeaways.
9. Workbook pointer. Link the chapter to its separate workbook.

Omit inapplicable sections. Aim for 3,500–5,000 words per chapter. Keep workbook exercises and solutions outside the book.

## Runnable material

Use a chapter-local uv project, Python 3.12 or newer, exact tool pins and a lock file. Annotate code and run Ruff, strict mypy and pytest. Compare every printed program with its tested source. Use a fake client in model tests. Keep pure examples executable without an AI service. Use Pydantic v2 for external contracts when introduced. Where a live model is needed, label it “Runs on your machine” and use local Ollama with its OpenAI-compatible endpoint. Read configuration from the environment or a local .env file. Exclude secrets.

## Reading design

Use Pandoc, EPUB 3, a two-level contents page and the shared stylesheet. Let reader settings control page and text colours. Keep Python within 70 columns, preferably 40. Limit tables to four columns. Use opaque white PNG backgrounds for diagrams and text labels in addition to colour. Keep the book number legible on the thumbnail. Check code, tables and illustrations at the reader’s normal Kindle text size in dark mode.

## Current review point

Chapter 1 is the pilot. Review it on the intended device before freezing the style or starting Chapter 2. The next book begins only after the reader completes Workbook 1 and builds Shelf v0.

