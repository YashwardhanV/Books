# Before you start

**Agentic AI with Python · Book 2 of 10**

A tiny program printed “The process reads a by.” A second program produced much stranger text. Yet the second one predicted unseen writing more accurately at the end of training. The difference between what sounded right and what we could measure is the reason for this book.

You will follow a short operating-systems passage from raw bytes to a running transformer. You will see the exact update that changes a weight. You will build attention from matrix operations. Then you will train three related models and examine their mistakes.

The last chapter brings the tokenizer and network together in TinyGPT. Its measurements come from the included passage. You can repeat the experiment on your own book. Shelf, the study assistant in this series, stays at its Book 1 milestone while you work through the model itself.

## How to read the book

You need basic Python, familiar Java concepts and school algebra. A slope means how much one value changes when another moves a little. The book develops the rest as you need it.

For a first reading, follow the numbers before reading each program. A matrix shape such as (16, 32, 48) is an ordered list of dimensions. In the transformer those numbers mean sixteen sequences, thirty-two positions per sequence and forty-eight features per position. The symbol × denotes multiplication. In Python listings, the at sign between arrays denotes matrix multiplication.

The chapter files in the companion include full source and recorded outputs. The EPUB can be read on its own. When a later program imports a local module, the companion places it beside the program. Each chapter ends with three interview questions, a recap and a pointer to the separate workbook.

## Run the examples

**Checked: 14 December 2026.** The reference setup uses Python 3.12, NumPy 2.3.5, PyTorch 2.8.0 on CPU and the dependency versions in the companion. Use [uv](https://docs.astral.sh/uv/getting-started/installation/) for the project environment. Extract the ZIP and open a terminal in the directory containing `pyproject.toml` and `uv.lock`.

Run `uv sync --locked` to create the environment. A first installation downloads packages. Run `uv run python code/ch01/main.py` to verify the starting point. You should see three learned pairs, a decoded banana and a final True. Run `uv run pytest -q` for the complete suite. The tokenizer comparison can download its public encoding table on first use.

The reference training runs use a single CPU thread and a fixed seed. Expect small numerical differences on other systems. A different sampled token can change an entire generated passage. The tests focus on calculations, shapes and behaviour. No paid key or graphics card is needed.

The optional live-server instructions in Chapter 9 are marked **Runs on your machine**. Without a configured local server, the scorer uses a scripted client. Its six replies test the scoring logic. The latency and laptop budgets in Chapters 8 and 9 are illustrative scenarios. The training curves in Chapters 5 and 10 are measured results.

## Three routes through the material

**Build the model.** Read Chapters 1 through 5 in order. Keep the handwritten BPE rules and the three attention rows beside the code. Return to those two calculations when the transformer introduces extra axes.

**Understand an assistant.** Chapters 6 through 8 distinguish changes to training, changes to decoding and changes to runtime performance. A more fluent response, a more reliable format and a faster first token can come from three separate mechanisms.

**Make a defensible choice.** Chapters 9 and 10 ask what would persuade you to prefer one configuration. The evidence includes the cases that failed, the cost of the chosen output and the conditions under which the ranking changes.
