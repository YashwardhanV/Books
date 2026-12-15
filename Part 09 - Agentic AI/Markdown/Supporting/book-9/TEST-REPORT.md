# Part 9 verification · 15 December 2026

## Reproduced from an extracted copy

- Python 3.12.16, uv locked environment. **42 passed** in 3.42 seconds. One optional training module skipped here and run separately below.
- **Two additional CPU training checks passed** in 4.06 seconds. PyTorch 2.8.0 CPU, Transformers 4.57.3, PEFT 0.18.0, Accelerate 1.12.0, Pydantic 2.12.5 and pytest 9.0.2.
- Ruff 0.14.10 passed for code, labs, notebook and build script.
- The offline suite reports three dependency warnings about checkpoint deserialisation defaults, an OpenTelemetry import and event loop handling. Review these before upgrades. The tests use a private in-memory checkpointer and trusted synthetic fixtures.
- The seven programs ran in separate processes. Their standard output matched expected.txt exactly. The chapter 2 and 3 tests exercise real LangGraph and Pydantic AI paths with fixed model responses.
- The optional CPU checks use a randomly initialised, one-layer Qwen2 model with synthetic token IDs. Each checks nonzero gradients, unchanged reference score, adapter save and reload on a separate copy of the base, and lower training loss on the same example. These checks cover SFT and DPO mechanics only.
- Notebook format validation and Python syntax checks passed. The fixture validated with four train, two dev and two test records. The blind-review preparation step also ran on the practice file.

## Reading checks

Pandoc 3.1.11.1 generated the EPUB. EPUBCheck 5.4.0 reported zero errors and zero warnings. The title, two-level contents, seven chapters, nine main sections per chapter and all fourteen code/output blocks were checked. The embedded programs and outputs matched their companion files. No printed Python line exceeds 49 characters.

All chapters were rendered in Chromium at 360 CSS pixels with both light and dark colours. All program blocks and tables fit the available width. This check does not emulate Kindle conversion or physical e-ink pagination. Inspect your preferred font and theme after transfer.

## Checks requiring a live environment

The full Qwen checkpoint, bitsandbytes GPU training, Colab session, local Ollama teacher, vLLM server, quantised serving and physical Kindle were not run here. Actual scores, GPU capacity, response times and costs remain to be measured. No real Shelf deployment or improvement is claimed.

## Reproduce the optional CPU test

Run these Bash commands from book-9 in a separate environment on a compatible Linux machine.

~~~bash
uv venv .cpu --python 3.12
uv pip install --python .cpu/bin/python torch==2.8.0 --index-url https://download.pytorch.org/whl/cpu
uv pip install --python .cpu/bin/python transformers==4.57.3 peft==0.18.0 accelerate==1.12.0 pydantic==2.12.5 pytest==9.0.2
.cpu/bin/python -m pytest -q labs/test_tiny.py
~~~
