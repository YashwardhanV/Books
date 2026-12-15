# Technical references

**Checked: 15 December 2026.** These are the primary readings used for this edition. The links may lead to newer documentation. Use the companion's lockfile when reproducing the printed examples.

## Frameworks and contracts

- [LangGraph migration guide](https://docs.langchain.com/oss/python/migrate/langgraph-v1) describes the changes to the prebuilt agent API.
- [Graph API](https://docs.langchain.com/oss/python/langgraph/graph-api), [persistence](https://docs.langchain.com/oss/python/langgraph/persistence), [interrupts](https://docs.langchain.com/oss/python/langgraph/interrupts) and [streaming](https://docs.langchain.com/oss/python/langgraph/streaming) cover the runtime in Chapter 2.
- [Pydantic models](https://docs.pydantic.dev/latest/concepts/models/) describes model construction and validation.
- [Pydantic AI test models](https://ai.pydantic.dev/testing/) and [structured outputs](https://ai.pydantic.dev/output/) explain the lightweight implementation.
- [Google ADK workflows](https://google.github.io/adk-docs/agents/workflow-agents/) and [Agents SDK handoffs](https://openai.github.io/openai-agents-python/handoffs/) illustrate two ways of assigning work.
- [uv locking and syncing](https://docs.astral.sh/uv/concepts/projects/sync/) explains how to recreate the local environment.

## Model adaptation

- Hu and colleagues, [LoRA](https://arxiv.org/abs/2106.09685), on low-rank updates to frozen weights.
- Dettmers and colleagues, [QLoRA](https://arxiv.org/abs/2305.14314), on fine-tuning through quantised weights.
- [Model configuration and card](https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct), [chat template guide](https://huggingface.co/docs/transformers/chat_templating) and [bitsandbytes integration](https://huggingface.co/docs/transformers/v4.57.3/en/quantization/bitsandbytes) for the notebook.
- [PEFT LoRA settings](https://huggingface.co/docs/peft/package_reference/lora), [quantisation](https://huggingface.co/docs/peft/developer_guides/quantization) and [checkpoint format](https://huggingface.co/docs/peft/developer_guides/checkpoint).
- [Colab resource FAQ](https://research.google.com/colaboratory/faq.html) for runtime availability and limits.
- Rafailov and colleagues, [Direct Preference Optimization](https://arxiv.org/abs/2305.18290), with the [TRL preference guide](https://huggingface.co/docs/trl/dpo_trainer).
- Hinton, Vinyals and Dean, [Distilling the Knowledge in a Neural Network](https://arxiv.org/abs/1503.02531), on learning from softened outputs.
- [Sentence Transformers loss overview](https://sbert.net/docs/sentence_transformer/loss_overview.html) for retrieval objectives and input formats.

## Serving and measurement

- [Local Ollama compatibility](https://docs.ollama.com/openai) and the [small model tag](https://ollama.com/library/qwen2.5:0.5b) used for the endpoint example.
- [vLLM quickstart](https://docs.vllm.ai/en/stable/getting_started/quickstart/) and [adapter serving](https://docs.vllm.ai/en/stable/features/lora/) for local deployment.
- [Quantisation support](https://docs.vllm.ai/en/stable/features/quantization/) and the [illustrative AWQ checkpoint](https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct-AWQ) for the conversion comparison.

All schedules, review outcomes and example prices in this volume are fictional teaching data. The software examples and their recorded standard outputs appear in the companion.
