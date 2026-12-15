# Reference desk

## A five-minute explanation

**Minute one · From text to vectors.** A model needs a fixed set of possible next units. Our first tokenizer starts with UTF-8 bytes. It learns common adjacent pairs and assigns longer pieces new IDs. At prediction time we replay the same ordered merges. Each ID selects a trainable vector. A position vector adds information about where the token occurs. The number of IDs determines how many context positions the text occupies.

**Minute two · From vectors to scores.** At each layer a position produces a query, a key and a value for each head. Queries compare with visible keys. We scale the scores and mask future positions. Softmax turns the remaining scores into weights that mix values. Several heads can read different information. Residual connections preserve a direct route for the original features. A feed-forward network transforms each position. A final projection gives one score per possible next token.

**Minute three · From scores to learning.** During training the observed next ID supplies the target. Cross-entropy charges the model for assigning too little probability to that ID. Backpropagation calculates a slope for each parameter and an optimiser updates them. Broad pre-training teaches continuation patterns. Supervised examples can teach dialogue and instructions. Preference comparisons can encourage one response over another. None of those signals independently certifies the truth of a citation.

**Minute four · From scores to text.** A decoder may choose the largest score or sample from a distribution. Temperature changes relative odds. Top-k limits the candidate count. Top-p keeps enough leading candidates to reach a cumulative probability threshold. A grammar can prevent illegal strings. A valid string can still name the wrong source. A factual answer needs evidence and an appropriate way to check it. Extra computation helps when it can produce and identify a better candidate.

**Minute five · From text to a running system.** Prefill processes the prompt and supplies the first prediction. Later tokens depend on earlier choices. A cache retains layer-specific keys and values so we can reuse work. It grows with retained positions and concurrent streams. A local model needs room for weights, cache and working storage. I compare candidates on the same private cases, including format failures. For TinyGPT I compare the cost of the same held-out bytes. In the example the best tokenizer at 100 steps differs from the best at 400.

## Symbols and units

**B, T, D, H and V.** Batch size, sequence length, hidden width, head count and vocabulary size. The letter V also denotes the value matrix in attention formulas. The surrounding shape disambiguates it.

**Q, K and values.** The query and key arrays meet along their final feature dimension. Each query receives weights over the key positions. Those weights multiply a matrix of values. The value width determines the width of the resulting mixture.

**Logit, log probability and loss.** A logit is an unnormalised score. A log probability is the logarithm of a normalised probability. Negative log probability for the observed target is the per-target cross-entropy charge with a single correct class.

**Nats and bits.** A natural logarithm gives nats. Divide by the natural logarithm of two to obtain bits. A cost of one bit corresponds to probability one half. A cost of three bits corresponds to probability one eighth.

**Perplexity.** Exponentiate a mean natural-log loss to obtain the effective number of equally likely choices. Its unit depends on the tokenization and the scoring protocol.

**Parameter, activation, gradient and optimiser state.** A parameter belongs to the model. An activation is an intermediate result for an input. A gradient records how the loss changes locally. Optimiser state remembers information used in future updates.

**Checkpoint and revision.** A checkpoint stores values at one training point. A revision identifies a particular version of code or model data. A complete record connects the two to the tokenizer, data and settings.

**Training, validation and test.** Training fits parameters. Validation guides decisions such as the stopping point. An untouched test set estimates performance after those decisions. This book's tiny experiment uses two portions and makes a validation comparison.

**KiB, MiB and GiB.** Each unit is 1,024 times the previous unit, starting at bytes. A decimal gigabyte is one billion bytes. A binary gibibyte is 1,073,741,824 bytes.

**Latency and throughput.** Latency measures the time of a request or stage. Throughput measures work completed per unit of time across the system. A batch can improve one while making the other worse.

## Sources and further reading

The explanations, illustrative scenarios and example programs in this volume are written for this course. These links lead to primary research and implementation documentation. The technical references were checked on 14 December 2026. The companion pins the versions used for the Python runs.

**Tokenization.** Sennrich, Haddow and Birch, [Neural Machine Translation of Rare Words with Subword Units](https://arxiv.org/abs/1508.07909), explains subword learning. The [tiktoken repository](https://github.com/openai/tiktoken) documents the reference encoder. Chapter 1 uses its own byte-level learner with an explicit tie rule.

**Numerical foundations.** The NumPy references for [matrix multiplication](https://numpy.org/doc/stable/reference/generated/numpy.matmul.html) and [logaddexp](https://numpy.org/doc/stable/reference/generated/numpy.logaddexp.html) support the classifier calculations. The [PyTorch quickstart](https://docs.pytorch.org/tutorials/beginner/basics/quickstart_tutorial.html) covers the core training workflow.

**PyTorch details.** The versioned references for [linear layers](https://docs.pytorch.org/docs/2.8/generated/torch.nn.Linear.html), [binary loss](https://docs.pytorch.org/docs/2.8/generated/torch.nn.BCEWithLogitsLoss.html), [embeddings](https://docs.pytorch.org/docs/2.8/generated/torch.nn.Embedding.html), [layer normalisation](https://docs.pytorch.org/docs/2.8/generated/torch.nn.LayerNorm.html), [cross-entropy](https://docs.pytorch.org/docs/2.8/generated/torch.nn.functional.cross_entropy.html), [AdamW](https://docs.pytorch.org/docs/2.8/generated/torch.optim.AdamW.html) and [multinomial sampling](https://docs.pytorch.org/docs/2.8/generated/torch.multinomial.html) describe the main operations. See also [saving and loading](https://docs.pytorch.org/tutorials/beginner/saving_loading_models.html) and [reproducibility](https://docs.pytorch.org/docs/stable/notes/randomness.html).

**Transformers.** Vaswani and colleagues, [Attention Is All You Need](https://arxiv.org/abs/1706.03762), introduce the transformer architecture. Chapter 5 uses a small decoder-only variant with learned positions and normalisation before each transformation.

**Training and alignment.** Hoffmann and colleagues study the trade-off between model size and data in [Training Compute-Optimal Large Language Models](https://arxiv.org/abs/2203.15556). Ouyang and colleagues describe a supervised and preference-based pipeline in [Training Language Models to Follow Instructions with Human Feedback](https://arxiv.org/abs/2203.02155). Rafailov and colleagues derive [Direct Preference Optimization](https://arxiv.org/abs/2305.18290). Snell and colleagues examine [test-time computation](https://arxiv.org/abs/2408.03314).

**Inference.** See the [cache guide](https://huggingface.co/docs/transformers/en/kv_cache), Ainslie and colleagues on [grouped-query attention](https://arxiv.org/abs/2305.13245), Dao and colleagues on [FlashAttention](https://arxiv.org/abs/2205.14135) and Leviathan, Kalman and Matias on [speculative decoding](https://arxiv.org/abs/2211.17192).

**Local models.** The [GGUF overview](https://huggingface.co/docs/hub/gguf), [llama.cpp server](https://github.com/ggml-org/llama.cpp/blob/master/tools/server/README.md) and [grammar guide](https://github.com/ggml-org/llama.cpp/blob/master/grammars/README.md) cover model files, serving and constraints. For Ollama, see [command-line usage](https://docs.ollama.com/cli), [the compatibility API](https://docs.ollama.com/api/openai-compatibility) and [authentication](https://docs.ollama.com/api/authentication).

**Environment and validation.** See [uv with PyTorch](https://docs.astral.sh/uv/guides/integration/pytorch/), [Pydantic models](https://docs.pydantic.dev/latest/concepts/models/), [python-dotenv](https://github.com/theskumar/python-dotenv) and [running pytest](https://docs.pytest.org/en/stable/how-to/usage.html).

## Where this leaves you

You can now follow a question from its first byte through a probability distribution and back to text. You have also seen why two correct implementations can tell different stories about the same model. The next volume returns to Shelf and the engineering of model calls. Keep the TinyGPT run record. It is a concrete example of what a model measurement can and cannot promise.
