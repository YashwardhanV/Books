# Workbook 2 · Inside the Model

Use a separate branch or working directory for your own experiments. The reference programs reproduce the book. Keep your own changes and explanations beside them. This workbook contains tasks and acceptance criteria so you can solve them yourself.

Record the date, input, expected outcome, observed outcome and explanation for each experiment. The optional local-server exercise requires a model installed on your computer. The remaining exercises use the supplied programs and CPU.

## Chapter 1 · Tokens and tokenization

1. Trace four merges on the string `banana banana`. Show the count of every competing pair at the fourth step. Explain how the tie convention changes a vocabulary.
2. Trace `aaaaa` with one merge. Compare candidate positions with disjoint replacements. Add a regression test for the difference.
3. Choose five short sentences in each language you use for study. Include punctuation, an identifier and a number. Record UTF-8 byte count and token count under the two encoders. Keep the exact text.
4. Given 4,096 total positions, 440 instruction positions, 605 history positions, 160 question positions and 512 reserved for generation, design a passage budget. Include template overhead and show what you drop first.

**Pass condition.** Your encoder survives an empty string, a combining character and a previously unseen word. You can explain why token counts may change after appending one character.

## Chapter 2 · Neural networks in NumPy

1. Compute a forward and backward pass on the one-unit network in the chapter with a different target. Predict the sign of each update before calculating its value.
2. Recreate XOR using a single linear output. Write a short argument for what the model cannot represent.
3. Compare learning rates 0.05, 0.5 and 5 from identical weights. Save the loss at five chosen steps. Report any instability you actually observe.
4. Change one gradient formula deliberately in a copy of the code. Run the all-parameter numerical check and identify the first discrepancy. Restore the formula.

**Pass condition.** All seventeen slopes agree within the test tolerance on the original network. You can distinguish bad optimisation from an unsuitable representation.

## Chapter 3 · PyTorch essentials

1. Recreate the double-backward demonstration with a new leaf value. Derive the two printed gradients before running it.
2. Train on one full batch and compare with accumulated gradients from unequal groups. Weight each group by its example count. Compare gradients before the update.
3. Save the XOR network, construct a fresh instance and check logits for every row. Then change the hidden width and record the loader's diagnosis.
4. Record the state needed to resume training after update 120. Describe why prediction needs less state.

**Pass condition.** Your reload reproduces the outputs and you can explain the separate roles of training mode, gradient tracking and the optimiser.

## Chapter 4 · Embeddings and attention

1. Recalculate the third attention row for query [2, 1] with the original keys and values. Keep four decimals until the final sum.
2. Implement the attention function in an empty file using NumPy. Compare its result with the supplied head on three random inputs.
3. Replace all keys and values after a chosen position. Assert that earlier outputs agree. Remove the mask in a separate copy and find a counterexample.
4. Sketch the tensor shapes for batch size 2, sequence length 5, hidden width 24 and four heads. Account for the number of scores.

**Pass condition.** You can derive the weighted sum, identify the normalisation axis and demonstrate a failing future-leakage test.

## Chapter 5 · Build a tiny GPT

1. Print one decoded input window and its targets. Mark the target aligned with the first and last logits.
2. Reproduce the character run. Compare the initial loss with a uniform alphabet baseline and plot both probe series.
3. Change the context to 16 while keeping the width and layer count fixed. Recalculate the parameter count. Note that the number of processed targets changes too.
4. Repeat the prefix comparison on the trained model. Compare the final logit row of each short call with its matching row in the full call.

**Pass condition.** Your report includes input size, unknown count, parameter count, four loss observations, a sample and a description of what the sample cannot establish.

## Chapter 6 · From base model to assistant

1. Write three document continuations for the same opening question. Then write one supervised training example with an explicit end marker. Mark the supervised positions.
2. Construct two candidate pairs with equal chosen-to-rejected odds and unequal absolute probabilities. Calculate their losses using a reference ratio of two.
3. Design a preference set where response length cannot consistently predict the preferred answer.
4. Audit one invented unsupported citation. Separate input selection, instruction following, claim verification and citation validity.

**Pass condition.** Explain pre-training, SFT, reward-based optimisation and DPO in your own words. Include one limitation for each signal.

## Chapter 7 · Decoding and sampling

1. Use weights 45, 30, 20 and 5. Predict the retained set for k = 3 and p = 0.78 in both filter orders.
2. With a fixed seed, draw 10,000 samples from one unchanged distribution. Compare the empirical frequencies with the probabilities. Repeat with a second seed.
3. Design a streaming stop filter. Test markers split at every boundary, including partial matches followed by a different character.
4. Extend the finite JSON recogniser with one new object whose page number shares a prefix with a current one. Test a token that finishes the object and adds an illegal suffix.

**Pass condition.** You can distinguish a legal prefix, a complete response and a factually verified response.

## Chapter 8 · Inference under the hood

1. Estimate the cache of a 24-layer model using four KV heads, width 128, 8,192 positions and two-byte elements. Repeat for three streams.
2. Compare the effect of removing 500 prompt positions and 50 generated positions at two different speed assumptions. State your first-token convention.
3. Add an outlier to the quantisation example. Compare one shared block with two smaller blocks. Include the additional scale values in the storage estimate.
4. For a three-token vocabulary choose draft and target probabilities that differ. Compute accepted mass and normalised residual mass. Recover the target distribution.

**Pass condition.** Your memory estimate has units, your timing estimate states its assumptions and your speculative calculation conserves probability.

## Chapter 9 · Choosing and running models

1. Run the fixture. Add a fake client that times out on one example and returns an extra field on another. Confirm that every case remains in the denominator.
2. Create a private development set and a separate test set. Cover all labels, ambiguous questions, paraphrases and abbreviations. Decide how to treat insufficient evidence before scoring.
3. Measure a constant-label baseline and a keyword baseline. Record cases where either baseline succeeds unexpectedly.
4. **Runs on your machine.** Compare two local model configurations with the same questions. Record cold start, warm times, peak memory, invalid output and paired disagreements. Mark the measurements as pending if you have no local installation.

**Pass condition.** Give a decision that includes a memory budget, latency condition, error categories and a reason to reconsider. A fake-client result cannot establish a real model's performance.

## Chapter 10 · TinyGPT on your own book

1. Create a project repository locally. Include the tokenizer, model, evaluation code, tests and a README. Keep books you cannot redistribute and private checkpoints outside published material.
2. Reproduce the example with zero and 64 merges. Record the number of final training IDs, validation IDs and parameters. Explain how the merge budget changes exposure.
3. Prepare a UTF-8 book or substantial chapter you have permission to use. Document extraction and normalisation. Split the raw source before learning any merges. Reserve an untouched final section for a larger study.
4. Fit at least two tokenizer settings. Keep all other choices visible. Compare 100, 200 and 400 updates using the same original bytes. If time permits, repeat with multiple seeds.
5. Select the stopping point using development data. Save the selected state and merge rules. In a fresh process, compare encoded prompt IDs and restored logits. Evaluate the final choice once on the untouched section.
6. Explain the result in five minutes. Include a sample that looks impressive and one quantitative result that qualifies your conclusion.

**Pass condition.** A reader can repeat the run from your README on the permitted fixture. They can identify where test text is excluded from vocabulary learning and where future positions are masked.

## Run record

| Field | Your observation |
|---|---|
| Source, edition and hash | |
| Preparation and split boundaries | |
| Model and tokenizer revision | |
| Python, libraries, device and threads | |
| Merge count, vocabulary and parameters | |
| Context, batch, learning rate and seed | |
| Updates and elapsed time | |
| Peak memory | |
| Training and validation probes | |
| Rolling bits per source byte | |
| Chosen stopping point and why | |
| Untouched result, if available | |
| Failure example and next check | |

## Final gate

- Explain tokens, attention, training stages and hallucination without notes.
- Implement causal attention and demonstrate prefix invariance.
- Train a transformer on your chosen text and explain both loss curves.
- Estimate cache memory and explain the cost of an additional output token.
- Justify a local model choice with your own benchmark and hardware limits.

Shelf remains at v0 for this volume. Book 3 resumes the application.
