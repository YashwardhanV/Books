# Part 9 : Agentic AI

**Frameworks, Fine-tuning and Serving** · Volume nine of Agentic AI with Python

Start with **workbook-9/Workbook-9.html** for a standalone workbook. The editable Markdown and data sheets sit beside it. The seven teaching programs use fake model responses and require no model download or paid key. The optional live labs use separate environments.

## Run the examples

After extracting the archive, change into the book-9 directory. Use Python 3.12 and [uv](https://docs.astral.sh/uv/). The first sync downloads locked dependencies. After that, the ordinary examples and tests can run offline.

~~~bash
uv sync --locked --python 3.12
uv run pytest -q
uv run ruff check code labs build.py
uv run python code/ch01/boundary.py
uv run python code/ch02/review.py
uv run python code/ch03/compare.py
uv run python code/ch04/paired.py
uv run python code/ch05/adapter.py
uv run python code/ch06/preference.py
uv run python code/ch07/meter.py
~~~

Each chapter directory contains the program, expected standard output and tests. Run one chapter with a command such as `uv run pytest -q code/ch02`. The ordinary test environment skips the optional PyTorch module. See TEST-REPORT.md for the separate training checks and dependency warnings.

## Use the training lab

1. Validate the invented example records using `uv run python labs/records.py labs/cards.jsonl`. The counts are four train, two dev and two test.
2. Open **labs/Colab.ipynb** in a new Colab GPU session. Upload **train.py**, **records.py** and **cards.jsonl** from labs when prompted. The notebook makes a network download of the public model. Free GPU allocation varies.
3. First check a plain LoRA training run. Keep its adapter ZIP and exact base revision. Use a new directory for each configuration. Switch FOUR on for QLoRA or DPO on for a preference run from the original instruction model.
4. Replace the fixture with material you are allowed to process in that environment. Preserve the row fields and group related material before splitting. Prefer a separate local environment for private material. Inspect the decoded label boundary and training limits.
5. Select settings using development outcomes. Enable FINAL only for a frozen comparison. Copy the resulting **test.jsonl** to the book-9 directory and use the same dataset file for review.

The reference in the DPO lab is the frozen starting model. The two flags can be combined on compatible hardware. The training script limits full examples to 512 tokens and generation to 96 new tokens. It uses one device and one row at a time. There is no mid-epoch resume. Keep the data, adapter and run records together.

### Manual GPU commands

**Runs on your machine.** In a separate Python 3.12 GPU environment with compatible PyTorch, install the lab requirements and use the following Bash commands from book-9. Skip this block when using Colab. Stop and investigate compatibility errors before starting training.

~~~bash
uv venv --python 3.12 .gpu
uv pip install --python .gpu/bin/python torch==2.8.0 --torch-backend=auto
uv pip install --python .gpu/bin/python -r labs/gpu-requirements.txt
PY=.gpu/bin/python
REV=$($PY -c 'from huggingface_hub import model_info; print(model_info("Qwen/Qwen2.5-0.5B-Instruct").sha)')
echo "$REV"
$PY labs/train.py labs/cards.jsonl sft01 --revision "$REV"
$PY labs/train.py labs/cards.jsonl qlora01 --revision "$REV" --four
$PY labs/train.py labs/cards.jsonl dpo01 --revision "$REV" --dpo
~~~

For one selected ordinary adapter, the following command reloads it and writes results to **final01/test.jsonl**. When selecting a four-bit candidate use the same precision flag. Use the frozen revision from that candidate.

~~~bash
$PY labs/train.py labs/cards.jsonl final01 --revision "$REV" --evaluate sft01
~~~

## Review a pair file

The supplied **practice.jsonl** is a fictional exercise independent of any GPU results. Replace it with your real paired test file for an evaluation. For a development review, select dev and provide the matching dev file. Use a new review folder each time.

~~~bash
uv run python labs/blind.py prepare labs/cards.jsonl labs/practice.jsonl test review01
~~~

Open only **review01/review.json** while judging. Keep **private.json** separate. Give each left_mark and right_mark one value from *pass*, *fail* or *critical*. Mark wrong facts or lost essential conditions as critical. Mark unclear or malformed cards as fail. A pass requires a usable, supported, self-contained card. Write a reason for each disagreement. Change only marks and reasons. Then run the following command.

~~~bash
uv run python labs/blind.py score review01
~~~

The tool counts paired outcomes and newly critical failures. The exercise uses synthetic data and the grader is human. Hand the review file to an independent reviewer where possible. The local mapping guards against casual bias, and is readable by anyone with file access.

## Other labs

- **labs/rank.py** trains a small two-feature re-ranker. Run it with `uv run python labs/rank.py`. Expect weights near 0.455 and 1.817, and a positive held-out ordering check.
- **SERVING.md** explains local inference, optional teacher draft collection, vLLM, quantisation, and cost measurement.
- **workbook-9/release.md** holds a blank Shelf v7 evidence record. Build the Shelf changes and workbook solutions in your own project.
- **chapters/** contains the seven full chapters, guide and references. **style/** includes the cover layout, rendered cover and shared stylesheet. With Pandoc 3.1.11.1 installed, run `python build.py` to recreate the EPUB in this folder.

Checked: 15 December 2026. The lab versions are teaching pins. Match accelerator builds to your runtime. Model weights, private data, credentials and a completed Shelf application are excluded.
