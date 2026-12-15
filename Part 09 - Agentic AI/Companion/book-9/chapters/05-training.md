# 5. Fine-tuning hands-on

## What you will build

You will turn permitted study passages into a small supervised dataset. Then you will inspect a low-rank update and follow a complete GPU training run. The companion includes a Colab notebook, an ordinary LoRA path, a four-bit QLoRA option and a paired generation script. The final decision comes from reviewing unseen cards against the same base model. A saved adapter is only the first result.

## Java bridge

> Imagine a large immutable service with a small configurable component that adjusts its output. You can distribute that component separately and load it beside the exact service version it expects. A LoRA adapter works inside numerical layers, so the analogy has limits. Compatibility reaches down to matrix dimensions, module names and the meaning of individual tokens.

## Concepts

### Work backward from a reviewed card

Your study note says “During import, a cover larger than four megabytes is skipped.” A reviewer writes “Which covers are skipped during import?” on the front. The back says “Those larger than four megabytes.”

This pair contains several teaching decisions. The question preserves the context of import. The answer preserves the direction of the comparison and its unit. Neither side includes a distracting explanation or a made-up reason for the rule.

**Supervised fine-tuning**, usually abbreviated SFT, trains a model on inputs paired with desired responses. For a language model, the response is a sequence of tokens. During training the model learns to assign higher probability to the expected next token given the preceding sequence.

The passage is part of the input. The reviewed card is the desired output. A training example should resemble what the deployed model will actually receive. If the notebook supplies a chapter title that the deployed service omits, you have introduced a difference that can affect results.

The input also includes an instruction and chat formatting. The output includes the precise representation of the card. Teaching a model to emit JSON while asking for prose in production creates an avoidable disagreement.

For the first experiment, keep the interface narrow. One sufficient passage enters. One question and one answer leave. Source identity remains outside the model and travels alongside the result. You can add richer outcomes after the simple contract works.

### Build a data inventory before exporting

Start with notes you wrote or material you have permission to use for this kind of training. Check separately whether the material may be uploaded to a hosted notebook. A private study collection can contain comments, names or material that should stay on your own device.

If the answer is unclear, use the original fictional records supplied in the companion. They are enough to exercise the pipeline. Keep private notes local until you have a suitable environment and the required permission.

Assign each source a stable group. One group might contain every edition of a particular chapter, its summary and the questions you already wrote from it. A second group might contain an independent chapter on a different subject.

Record the source revision, how you extracted the passage, who reviewed it and which uses are permitted. Keep that inventory outside the model prompt. A file path or reviewer name can become an accidental shortcut during training.

Extract a complete idea. A paragraph beginning with “This limit also applies to them” needs its antecedent. A table row may need column names. A footnote can reverse a rule. Read the extract as if it arrived alone on a small screen.

Suppose a page contains both voice and typed schedules. A single card may ask about one of them. If you always choose the first schedule, the model can learn position as a shortcut. Vary the position of the relevant statement deliberately.

You can generate a first draft with a local model, then review every field. Track which records came from a teacher and which came directly from a human. This distinction becomes important when you assess copied mistakes in Chapter 6.

### Split by family before writing variants

A **training split** supplies updates. A **development split** helps you choose settings. A **test split** estimates performance after you freeze the selection. A record should have one role within an experiment.

If you paraphrase a passage ten times and then split randomly, related versions can appear on both sides. The final score rewards familiarity. Split the source families first and place every later derivative in its family's assigned split.

Imagine twelve chapters across four small books. You might reserve two whole chapters for development and two for testing. If the same rule appears in several chapters, keep those related chapters together. A perfect percentage split matters less than independent evidence.

A claim about an unseen book deserves a whole held-out book. A claim about new passages from familiar books can use a different split. Decide what future input you expect before selecting the grouping rule.

The companion uses JSON Lines. Each physical line contains one complete JSON object. Its key identifies the example. Its group identifies related material. The split states the role. Passage contains the evidence. Answer contains front and back fields. Rejected is optional for supervised training.

The reader in records.py checks nonempty fields, duplicate keys, repeated normalised passages and groups crossing splits. It cannot detect every paraphrase or a copied rule hidden in different wording. A human review of likely neighbours still matters.

The eight supplied examples have four training rows, two development rows and two test rows. Treat them as a plumbing check. Two test examples cannot establish a dependable improvement. Build a broader collection before making a performance claim.

### What the loss is teaching

Consider a model about to generate the answer “48 hours.” The tokenizer might divide that text into several pieces. At each position the model gives a probability to every possible next token. The correct token's probability determines one contribution to the loss.

A common loss is negative log probability. A probability of one produces zero loss. A probability of one half contributes about 0.693 in natural logarithm units. A probability of one tenth contributes about 2.303. Confident mistakes receive a larger penalty.

During ordinary supervised training, the next position sees the correct preceding tokens from the example. This is called **teacher forcing**. During generation the model sees its own previous choices. One early mistake can change the entire remaining answer.

That difference explains why a lower training loss does not guarantee a better complete card. You need to generate fresh responses and inspect them. A model can become excellent at closing braces while still omitting the most important condition.

Our loop computes a mean over the supervised tokens for each example. It takes one optimiser step per example. A different implementation might average all tokens in a large batch. Long answers can then receive a different share of the total weight.

An **optimiser** uses gradients to update trainable parameters. A gradient measures how a small parameter change would affect the loss locally. The learning rate controls the scale of a proposed update. Too large a rate can destabilise training. Too small a rate can leave little visible change.

### Why mask the prompt?

The complete training sequence includes the reader's instruction, the source passage, the assistant marker and the correct response. We want the source to influence the answer. We have little reason to reward the model for predicting the source itself.

A **label mask** marks positions that should contribute no direct loss. In the companion's causal language model, labels of minus 100 are ignored by the loss calculation. The prompt tokens remain inside the input and can still influence later predictions.

An attention mask serves a different purpose. It helps the model distinguish meaningful input positions from padding or other restricted positions. Removing attention to the entire passage would undermine the evidence the model needs.

The model aligns predictions with the next token internally. If the last prompt token appears at position two, its prediction is compared with the label at position three. A second manual shift would move the target again. Inspect a tiny sequence before trusting a batch pipeline.

A **chat template** converts role-labelled messages into the exact token sequence expected by a model. A user message followed by an assistant generation marker should match the beginning of the complete training conversation for this lab.

The script renders the prompt and complete conversation separately. It checks that the prompt token sequence is a prefix of the complete one. Then it masks that prefix. A mismatch stops the run. Different model templates can require a different masking method.

The unmasked suffix includes the template's closing tokens. These can teach the model when to stop. Blindly cutting the sequence at a length limit can remove the end of the answer or every supervised token. The lab rejects overlong records instead.

### How a low-rank update works

A linear layer multiplies an input vector by a matrix of learned numbers. Call the frozen matrix W. Full fine-tuning can update its entries directly. **Low-rank adaptation**, or LoRA, introduces two smaller trainable matrices called A and B.

A maps the input into a smaller space. B maps that smaller result back to the output width. Add the scaled result to the frozen layer's output. In compact notation the new output is W x plus s times B A x.

The **rank** r controls the width of the smaller space. If W has 4,096 inputs and 4,096 outputs, it contains 16,777,216 entries. With rank eight, A and B together contain 65,536 entries.

That is one part in 256 for this particular matrix. It does not mean the complete training job uses one part in 256 of the memory. You still load the base weights, perform computation and retain information needed for gradients.

Rank restricts which adjustments one layer can express. A rank-one update changes the output along a single learned direction, with strength determined by the input. Several adapted layers can interact through the rest of the network.

In ordinary LoRA scaling, the multiplier is alpha divided by rank. The companion uses alpha sixteen and rank eight, giving a multiplier of two. Other scaling conventions exist. State the convention before comparing settings across implementations.

The common initialisation gives one factor nonzero values and starts the other at zero. The initial added product is zero. This helps the adapted model begin with the base behaviour. Initialising both factors to zero can leave both gradients unable to move.

The lab targets the query and value projection layers of attention. Their module names in the selected architecture are q_proj and v_proj. Other architectures can use combined projections or different names. Confirm the selected modules and trainable count before a long run.

### Where QLoRA saves memory

**Quantisation** represents numerical values with a smaller set of possible codes. **QLoRA** trains low-rank adapters through a frozen base stored using low-bit representations. The adapter updates remain in a trainable floating-point representation.

For a rough estimate, 500 million weights at two bytes each require one billion bytes. At four bits each, the raw codes require 250 million bytes. Real storage includes scales, metadata and layers kept at higher precision.

The lab selects NF4, a four-bit codebook designed around a normal distribution of weight values. It also requests nested quantisation of quantisation constants. The computation type can still be a 16-bit floating-point format.

Storage precision, computation precision and optimiser precision are separate settings. A four-bit base does not imply four-bit gradients or four-bit arithmetic throughout the network. A memory report should identify which components changed.

**Activations** are intermediate values produced while processing tokens. Some must be available during backward computation. Their memory cost grows with sequence length, batch size and architecture. A model that loads successfully can still fail on the first training example.

The lab uses one row at a time and limits the complete training sequence to 512 tokens. It avoids padding and simplifies label inspection. This design favours clarity. A larger training project would normally explore batching, efficient packing and gradient accumulation.

**Gradient accumulation** delays a parameter update while combining gradients from several smaller batches. If you want an average, scale the contributions consistently. Four accumulation steps do not automatically reproduce every property of one larger batch.

**Checked: 15 December 2026.** The live path uses the [Qwen2.5 0.5B Instruct model card](https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct), [PEFT guidance](https://huggingface.co/docs/peft/developer_guides/quantization) and [Transformers chat templates](https://huggingface.co/docs/transformers/chat_templating). Review the [Colab FAQ](https://research.google.com/colaboratory/faq.html) for changing runtime availability.

## Build it

### Calculate a complete update by hand

The example below has three inputs and two outputs. The frozen layer simply returns the first two coordinates. A single row subtracts the third input from the first. The second factor adds half that difference to one output and subtracts half from the other.

This small calculation makes rank one visible. The same scalar controls both output changes. The second function shows the exact prompt masking convention used by the larger lab.

**Chapter 5 · adapter.py**

~~~python
from collections.abc import Sequence

Vector = Sequence[float]


def dot(a: Vector, b: Vector) -> float:
    return sum(
        x * y for x, y in zip(a, b, strict=True)
    )


def fake(x: Vector) -> list[float]:
    return [
        dot(row, x)
        for row in [[1, 0, 0], [0, 1, 0]]
    ]


def adapt(
    x: Vector, scale: float
) -> list[float]:
    a = [1, 0, -1]
    b = [0.5, -0.5]
    z = dot(a, x)
    return [
        y + scale * w * z
        for y, w in zip(fake(x), b, strict=True)
    ]


def mask(
    prompt: list[int], answer: list[int]
) -> list[int]:
    if not prompt or not answer:
        raise ValueError("empty training field")
    return [-100] * len(prompt) + answer


if __name__ == "__main__":
    print(adapt([3, 2, 1], 1.0))
    print(mask([8, 4, 5], [3, 9]))
~~~

**Expected output**

~~~text
[4.0, 1.0]
[-100, -100, -100, 3, 9]
~~~

The input begins with three and two. The smaller projection computes three minus one, giving two. Multiplying by one half gives one. The update moves the first output up to four and the second down to one.

Set the scale to zero and the base output returns. This illustrates the idea behind disabling an adapter for a paired comparison. With a quantised base, disabling the adapter still leaves that base quantised.

The five label positions represent three prompt tokens and two response tokens. The first response token remains visible to the loss. The prompt has not disappeared from the input. The two lists serve different purposes during training.

### Runs on your machine — prepare the notebook

The companion's labs directory contains a notebook called Colab.ipynb and the scripts it uses. Open the notebook in a free Colab session with a Google account. Select a GPU runtime when one is available. A free GPU has no guaranteed model, duration or availability.

Use the setup cell in a fresh runtime. It installs the teaching dependencies and leaves the platform's compatible PyTorch installation in place. If the environment asks for a restart, restart before importing the libraries. Rerun the environment check and record the output.

Upload the lab scripts and synthetic JSON Lines file through the file cell. The notebook operates on copies in the session. Save any outputs you need before the runtime is reclaimed. A temporary filesystem is a poor place to keep the only copy of an adapter.

The model download requires network access. The notebook resolves a specific repository revision and prints it. Keep that identifier for subsequent comparisons. Choosing a moving branch again on another day can give you different weights or configuration.

If the GPU is unavailable, the offline program and the optional CPU smoke test remain useful. The CPU test constructs a tiny randomly initialised architecture and synthetic tokens. It checks training mechanics. It cannot measure a real model's ability to write study cards.

### Inspect the data before using accelerator time

Run the validation cell first. For the supplied fixture you should see four training rows, two development rows and two test rows. The notebook previews a training example and decodes the supervised portion. Verify that the decoded target contains a complete card.

Inspect the final prompt marker and the first supervised token. Look for duplicated special tokens, an answer already present in the prompt or a missing closing marker. A one-token mistake repeated across every training row can undermine an otherwise careful dataset.

Check the length distribution of the complete examples. When a source exceeds the lab limit, select a complete shorter idea or redesign the task. Removing just the final words can teach precisely the kind of incomplete card you wanted to avoid.

Keep notes on how many examples were removed and why. If every long exception case disappears during filtering, the remaining dataset no longer represents the target. A tidy length distribution can conceal a serious coverage problem.

### Train the first adapter

Begin with ordinary LoRA if the model fits. The script loads the selected base and attaches the two low-rank factors to each targeted projection. The trainable parameter report should show a positive number well below the total.

The script seeds Python and PyTorch, shuffles training rows and takes one update per row. An **epoch** is one pass through the training examples. The fixture's first epoch therefore produces four logged losses. Each line includes the epoch, row key and loss.

The standard supervised path uses AdamW with a learning rate of 0.0001. It clears earlier gradients, computes the loss, propagates gradients backward, clips their combined norm and applies one update. The norm limit is one in this example.

**Gradient clipping** limits the magnitude of an unusually large gradient. It can reduce the effect of one unstable step. It cannot repair a broken label mask or an invalid dataset. The script stops on a nonfinite gradient norm.

Do not expect four individual losses to decrease steadily. Each row contains different tokens and may be harder than the previous one. Compare like with like. A fixed development set or repeated diagnostic example gives a clearer picture.

The tiny fixture may produce barely any visible change. That is a valid result. For a real run, choose the number of passes using development behaviour, review time and available compute. Keep the test examples out of those decisions.

### Try the four-bit path deliberately

The notebook offers a four-bit switch. Use a fresh output directory and a fresh model load when changing it. The script configures the quantised base, prepares it for low-bit training and then attaches the adapter.

Before interpreting results, record the device, supported computation type, library versions, maximum allocated memory and elapsed time. Some devices support bfloat16, a 16-bit format with a wider exponent range than ordinary float16. Others require a different choice.

A four-bit path can save memory while adding conversion work. It may run more slowly on a particular device. Compare measured peak allocation and successful training time. Include any failed setups when assessing the practical cost.

For a clean comparison, evaluate the four-bit adapter against the same four-bit base with the adapter disabled. Compare ordinary LoRA against its own base too. The difference between the two base scores tells you how much quantisation alone changed the task.

A different question asks which complete deployment should win. That comparison can include different precision settings and serving engines, provided you label the configurations. Keep the causal experiment and the deployment decision separate.

### Save a result you can reload

The output directory contains adapter weights, adapter configuration, tokenizer files, run metadata and development generations. The frozen base remains a separate dependency. Loading only the adapter file gives you an incomplete model.

Keep the exact base revision, tokenizer, template, target modules, training configuration, dataset fingerprint and evaluation procedure together. The supplied run record captures core model settings. The notebook and workbook provide places for the remaining details.

The development generation step places the model in evaluation mode and disables random sampling. It generates a response with the adapter disabled and another with it enabled. Both receive the same user message and allow up to 96 new tokens.

Disabling sampling makes the decoding policy easier to compare. Different hardware and numerical kernels can still produce small differences. A close decision between two tokens can change an entire continuation. Preserve the generated strings alongside the configuration.

A separate final evaluation invocation reloads the adapter before generating test pairs. It checks the base name, revision, quantisation choice and computation type against the training record. This catches several common mistakes before they become misleading comparisons.

### Review an example pair

Imagine that the held-out passage says “Search refreshes at noon on weekdays only.” The base asks “When does search refresh?” and answers “At noon.” The adapter asks “When does search refresh on weekdays?” and answers “At noon.”

The second version scopes the question. It does not directly test whether search runs on weekends. If the required learning objective is the weekday restriction itself, a stronger question would ask on which days search refreshes. The rubric must identify the intended concept.

Suppose the candidate instead writes “Every day at noon.” The card is fluent, compact and wrong. Mark an unsupported generalisation. A string comparison with the reference might also reject an equally valid paraphrase. Preserve the reason behind the human decision.

The companion includes a blinded review utility. It gives each candidate a left or right position and keeps the model mapping in a separate file. Complete the judgements before using the scoring command. This reduces the temptation to favour the model you trained.

### Decide whether the model earned its place

Consider an illustrative test with 80 independent passages. The baseline passes 52 and the candidate passes 61. There are thirteen gains and four losses. Both pass 48 and both fail fifteen. The count reconciles to 80.

The net change is nine cards, or 11.25 percentage points. Suppose two of the four losses reverse strict comparisons. Under a previously agreed rule excluding new critical errors, the candidate stays out of production.

A second candidate might improve fewer cards while preserving all critical cases. Choose according to the declared priorities. If you selected that second candidate after inspecting the final test, it now needs fresh confirmation data.

The real result for your study material must come from your own held-out generations. Report a tie or loss plainly. A useful engineering milestone is a trustworthy experiment that can reject its own favourite model.

## What goes wrong

### The loss is missing or becomes invalid

Inspect how many labels remain after masking and shifting. Confirm that a complete answer survives. Check the computation type and the first unstable row before changing the learning rate.

### The adapter changes nothing

Check the trainable parameter count, target module names and whether the adapter is enabled during generation. Compare a saved and reloaded result. Four training examples may simply be too little evidence to change the output.

### The GPU runs out of memory after loading

The forward pass and backward pass need additional memory. Inspect the longest example, reduce the sequence length with careful extraction and keep the first batch small. A compatible four-bit base can free additional space.

### Development cards improve while new subjects fail

The training set may teach familiar vocabulary or question templates. Review group boundaries and compare results by subject. Add varied training material and preserve a genuinely unseen evaluation group.

### A converted model gives a different answer

The serving template, precision or stop tokens may have changed. Compare tokenised prompts first. Then compare base outputs, adapter outputs and the converted deployment in separate stages.

## Interview corner

**Why does LoRA reduce training memory?**

It freezes the base and trains smaller factors. This reduces trainable gradients and optimiser state. The base, intermediate activations and working buffers still occupy memory.

**How would you verify completion-only training?**

I decode the masked and supervised regions separately, check the template boundary and count valid next-token targets. I confirm that the model still receives the full passage.

**What evidence would persuade you to deploy the adapter?**

A reloaded candidate should beat a strong matched baseline on unseen source groups, satisfy critical constraints and meet the serving budget. I also inspect the individual regressions.

## Shelf step

Give the drafting component a configuration that names the base revision, adapter revision and prompt version. Keep the approved source identifier outside the generated card. Validate both structure and support before offering a preview.

Store the old generator as a selectable fallback. A failed adapter load should produce a visible service outcome. Silently switching to another model would make evaluation and incident reports difficult to interpret.

Retain one reviewed example of a gain, one unchanged failure and any new regression. Those records often reveal whether the next improvement requires better targets, a preference comparison or a change to retrieval.

## Recap

- Split related source material before producing variants.
- Inspect the exact tokens whose predictions contribute to loss.
- Calculate low-rank parameter savings separately from total memory.
- Compare each adapter with the same precision and base revision.
- Reload the saved result and judge unseen cards before release.

## Workbook pointer

Exercises: Workbook 9, Chapter 5.
