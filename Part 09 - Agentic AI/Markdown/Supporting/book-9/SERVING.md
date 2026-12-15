# Local serving lab

**Runs on your machine · Checked: 15 December 2026**

Use synthetic passages for these local examples. The first path is the default. The second needs a supported Linux GPU installation. Keep servers on the loopback address. Run one GPU server at a time. The client uses non-streaming requests and a 90-second read timeout. The reported p95 covers successful HTTP calls only.

## 1 · Local Ollama

Start the Ollama app or run `ollama serve` if the local server is stopped. In a second terminal, download the [example tag](https://ollama.com/library/qwen2.5:0.5b). From book-9 use the following commands on a fresh extraction. Preserve any existing .env you have customised.

~~~bash
ollama pull qwen2.5:0.5b
cp .env.example .env
uv run python labs/local.py
~~~

The client expects the [OpenAI-compatible chat route](https://docs.ollama.com/openai). It prints elapsed seconds, raw synthetic output, a shape check and the usage object where supplied. A terminal summary reports wall time, failure count and successful-request p95. A model can return malformed JSON. Keep the failed shape result in your measurements.

For an optional sequence-distillation exercise, set LOCAL_MODEL to a larger permitted local teacher that fits your machine. Use the same local endpoint. This command writes one proposal per training row into a new file.

~~~bash
uv run python labs/teacher.py labs/cards.jsonl proposals.jsonl
~~~

Keep the reviewed source dataset unchanged. Inspect each candidate, record reasons for rejection and copy approved targets to a versioned training dataset. Run the records check again. Keep all held-out rows independent.

## 2 · A private vLLM process

Follow the [versioned GPU installation guide](https://docs.vllm.ai/en/v0.13.0/getting_started/installation/gpu/) for compatible devices and drivers. This Bash example uses an isolated environment. If your driver requires another engine build, use its documented commands and record the changed version. A model download occurs on first launch.

~~~bash
uv venv --python 3.12 .serve
uv pip install --python .serve/bin/python vllm==0.13.0 --torch-backend=auto
BASE=Qwen/Qwen2.5-0.5B-Instruct
.serve/bin/vllm serve "$BASE" --host 127.0.0.1 --port 8000 \
  --max-model-len 2048 --max-num-seqs 8 --generation-config vllm
~~~

In a second shell inspect the served identifiers, then send a synthetic request. Use the exact identifier returned by the server.

~~~bash
curl -fsS http://127.0.0.1:8000/v1/models
export BASE_URL=http://127.0.0.1:8000/v1
export LOCAL_MODEL=Qwen/Qwen2.5-0.5B-Instruct
uv run python labs/local.py
~~~

For a matched ordinary LoRA deployment, stop the previous process. Extract an ordinary LoRA archive into **sft01** so adapter_config.json, adapter_model.safetensors and run.json are directly inside. Use the original revision. Do not substitute a different quantised base for this comparison.

~~~bash
BASE=Qwen/Qwen2.5-0.5B-Instruct
REV=$(python -c 'import json; print(json.load(open("sft01/run.json"))["revision"])')
.serve/bin/vllm serve "$BASE" --revision "$REV" --tokenizer-revision "$REV" \
  --host 127.0.0.1 --port 8000 --max-model-len 2048 \
  --generation-config vllm --enable-lora --lora-modules cards=./sft01
~~~

Inspect the model list again. In the client shell use the base name and then the adapter alias against this same process. Confirm the selected identifier in the server logs. Inspect the rendered prompt, stop tokens and effective precision before interpreting any difference.

~~~bash
export BASE_URL=http://127.0.0.1:8000/v1
LOCAL_MODEL=Qwen/Qwen2.5-0.5B-Instruct uv run python labs/local.py
LOCAL_MODEL=cards uv run python labs/local.py
~~~

See the [adapter serving guide](https://docs.vllm.ai/en/v0.13.0/features/lora/). This lab loads a trusted local adapter at launch. Keep the control interface private.

## 3 · Independent AWQ comparison

Stop the previous process. Verify [device support](https://docs.vllm.ai/en/stable/features/quantization/) and read the [quantised checkpoint card](https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct-AWQ). This separate example relies on the stored quantisation configuration. Confirm the selected method in the startup log.

~~~bash
AWQ=Qwen/Qwen2.5-0.5B-Instruct-AWQ
.serve/bin/vllm serve "$AWQ" --host 127.0.0.1 --port 8000 \
  --dtype half --max-model-len 2048 --generation-config vllm
~~~

Use that full AWQ identifier as LOCAL_MODEL in the second shell. Check the baseline and all critical condition cases again. This command runs a published quantised base without your trained adapter.

## 4 · A bounded timing run

In the client shell select the active endpoint and model. The following example assumes the AWQ server is still running. Each command issues twenty repeated prompts. One failed request belongs in the report even when the other responses arrive quickly.

~~~bash
export BASE_URL=http://127.0.0.1:8000/v1
export LOCAL_MODEL=Qwen/Qwen2.5-0.5B-Instruct-AWQ
REQUESTS=20 WORKERS=1 uv run python labs/local.py > one.jsonl
REQUESTS=20 WORKERS=2 uv run python labs/local.py > two.jsonl
REQUESTS=20 WORKERS=4 uv run python labs/local.py > four.jsonl
~~~

Keep the first cold request separate. Record the start and end of the provisioned window, device model, peak memory, model revisions and prompt distribution. Use a varied independent sample before drawing conclusions about real traffic. If the server omits token counts, use its metrics or report the gap. The code does not estimate tokens from characters.

For a measured window, multiply hourly cost by all provisioned hours. Divide by delivered input plus output tokens and multiply by a million for blended cost. Keep generated-only cost and accepted-card cost separate. Include failures and idle time. Stop the server with Ctrl+C after the experiment.
