# Inside the Model · Book 2 companion

Start with [Workbook 2](Workbook-2.md) for the exercises. This bundle contains the ten Markdown chapters with complete listings, their source files, the original OS practice text, the EPUB stylesheet and figures, a pinned environment, tests and recorded output.

## Setup

Use CPython 3.12 and [uv](https://docs.astral.sh/uv/getting-started/installation/). Open a terminal in this extracted folder.

```sh
uv sync --locked
uv run ruff check code test_book.py
uv run pytest -q
```

Initial setup downloads dependencies. The first tiktoken comparison downloads its public encoding data if it is missing from the local cache. All model training here runs on CPU. The tested host was Linux on x86-64. A platform needs a compatible PyTorch 2.8 wheel.

## Chapter commands

Run from this directory. Each chapter's Python files are independent of the other chapter folders.

```sh
uv run python code/ch01/main.py
uv run python code/ch01/compare.py
uv run python code/ch02/main.py
uv run python code/ch03/trace.py
uv run python code/ch03/main.py
uv run python code/ch04/main.py
uv run python code/ch05/main.py
uv run python code/ch06/main.py
uv run python code/ch07/main.py
uv run python code/ch07/constraint.py
uv run python code/ch08/main.py
uv run python code/ch08/quant.py
uv run python code/ch09/main.py
uv run python code/ch10/main.py
uv run python code/ch10/curve.py
```

## TinyGPT

The original practice passage is in `code/ch05/os.txt` and `code/ch10/os.txt`. Its SHA-256 digest with LF line endings is `99f261c5f39f99f1bbcd5b35d2cc9c068db84b98ddc010f0dea983d136852412`. Both drivers accept a UTF-8 text file as their first argument.

```sh
uv run python code/ch05/main.py my-os.txt
uv run python code/ch10/main.py my-os.txt
```

The character driver learns a training alphabet and reserves one unknown slot. Chapter 10 compares raw bytes with 64 byte-pair merges. It learns the dictionary only on the first four fifths. Its rolling evaluation uses 32 context IDs to score each held-out ID once. The raw byte count normalises the summed loss. Both splits need at least 33 encoded IDs.

The BPE trainer is a clear repeated-scan implementation. Start with one chapter for very large texts. The training schedule uses 400 updates even if you supply an entire book. Check whether the training coverage is adequate.

The Chapter 10 driver creates or overwrites `tiny-0.pt` and `tiny-64.pt` in the working directory. Both files hold the 400-step state and ordered tokenizer rules. The driver immediately loads each into a fresh module and compares its logits. It omits optimiser state. The separate curve program retrains the bundled sample for each endpoint without writing checkpoints. Change its input path in a copy to use your own book for that analysis.

The measured rolling costs at 100, 200 and 400 updates were 3.244, 2.939 and 2.744 bits per byte with no merges. They were 2.717, 3.189 and 4.205 with 64 merges. These results describe a single seed and one short validation passage. Samples and rounded losses may differ across platforms.

## Optional local server

By default Chapter 9 uses six prepared replies. If you have Ollama and a locally installed chat model, copy `.env.example` to `.env` in this directory and fill in the exact model tag. Leave the default port at 11434. For a local llama.cpp server configured as in Chapter 9, use the matching identifier and port 8080. The client contacts loopback. Pick a locally hosted model for offline use. To restore the fixture remove or clear LOCAL_MODEL in the file and shell.

The four counters are correct, wrong, invalid and failed. Each live time measures an entire non-streamed request. The tests substitute a fake HTTP response and never require a live server. No real Ollama or llama.cpp speed or accuracy is claimed.

## Reading the source

- `manuscript/` contains the complete Markdown reading order from start through 01–10 and end. Image paths are relative to this project root.
- `style/` contains the cover, the measured figures and the reflowable stylesheet.
- `code/ch10/bpe.py` and `code/ch10/model.py` are local copies of the earlier teaching modules.
- `results/` contains test and lint results, EPUB validation and the recorded console output. Longer sampled strings wrap for display in the EPUB.
- `test_book.py` runs the listings and checks invariants, including the numerical gradients, cache arithmetic, future masking, structured replies and the uniform eight-bit baseline.

For a clean public project, keep personal books, private server configuration and generated checkpoints out of the published files. The reference code here runs locally. No repository has been published.
