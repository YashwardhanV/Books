# 6. Beyond supervised fine-tuning

## What you will build

Two cards can both be supported by a passage while one teaches the point more clearly. You will turn that judgement into a preference pair, calculate a Direct Preference Optimization loss and follow a real adapter update. You will also design a teacher-to-student dataset and train a tiny re-ranker. These three techniques change different decisions. Choosing the right one starts with identifying who made the mistake.

## Java bridge

> A Java Comparator can tell you which of two records belongs first without assigning either an absolute quality score. A preference dataset records a similar comparison for a specific input. Sorting still depends on consistent comparisons. If one reviewer always prefers short answers and another rewards detail, the conflict becomes part of the training signal.

## Concepts

### When both answers are true

A paragraph says that a practice queue displays up to six unreviewed cards per page. The first candidate asks “How many cards appear?” and answers “Up to six.” The second asks “How many unreviewed cards fit on one practice page?” Its answer is also “Up to six.”

With the passage visible, a reviewer can understand both. On a shuffled deck, the first question loses its subject and unit. The second remains meaningful in isolation. The useful judgement concerns what happens during revision.

A supervised example can show the second card as a target. A preference example adds the alternative and the fact that the reviewer chose the second. This can reveal a distinction that disappears when you retain only the winner.

A **preference pair** contains one input, a chosen response and a rejected response. The input includes the same evidence and task instructions for both candidates. If the two answers came from different passages, the comparison confounds writing quality with access to information.

The strongest pairs often differ in one important feature. One question includes a condition and the other omits it. One answer states a limit and the other presents it as an exact count. The distinction should matter to the user.

A pair comparing an excellent card with random punctuation may be easy to label. It can teach the model to avoid nonsense while contributing little to the difficult decisions that remain after supervised training.

### What a preference can and cannot tell you

A reviewer clicks the better card. Did they prefer its wording, factual accuracy, length or familiarity? The click gives you an ordering. It rarely explains the cause.

Record a reason alongside each judgement. Useful reasons include missing scope, changed comparison, answer revealed by the question, unsupported detail and excessive length. Keep reasons outside the model input unless the task explicitly uses them.

Offer a tie and a both-unacceptable outcome during collection. A forced winner can teach the model to imitate a serious error merely because the other answer was worse. The simple loss in this chapter needs a strict preference, so unresolved pairs stay out.

Two reviewers may agree on the winner for different reasons. One notices a missing unit. The other dislikes a long sentence. If all winning examples are shorter, the model may learn brevity as an easy substitute for the real criterion.

Build counterexamples. Sometimes the preferred answer must be longer because it preserves a condition. Sometimes a concise answer is better because both versions already contain every fact. Balance the relationship between superficial features and the intended quality.

The raw feedback from Part 8 has a different role. A thumbs-down on a spoken answer may concern latency or pronunciation. It provides neither a verified alternative nor permission to use private content for training. A reviewed synthetic reproduction can become the start of a new pair.

### How a language model scores an answer

A **policy** here means the model distribution that assigns probabilities to possible continuations. Given the same prompt, it can assign different probabilities to two complete answers.

For a response consisting of several tokens, multiply each next-token probability conditioned on the prompt and previous response tokens. The product becomes extremely small. Working with logarithms turns the product into a sum that is easier to represent.

If an answer has two tokens with probabilities one half and one quarter, their joint probability is one eighth. Its natural logarithm is approximately minus 2.079. A higher log probability is closer to zero.

The scores used in this chapter sum over response tokens, including the ending supplied by the template. Prompt positions are masked. Both alternatives share exactly the same prefix, so the comparison concerns their continuations.

Longer responses often accumulate more negative terms. Replacing the sum with a mean changes the objective. Some methods deliberately adjust length effects, but you should identify the specific loss you implement. A numerical convenience can silently create a different experiment.

### The reference is a second opinion

**Direct Preference Optimization**, or DPO, adjusts a policy using preferred and rejected responses relative to a fixed reference policy. The reference provides a baseline for how strongly the starting model already favours one response over another.

Suppose the reference gives the chosen answer a score of minus four and the rejected answer minus six. The gap is positive two. The reference already favours the chosen answer.

Now the trainable policy gives minus three and minus seven. Its gap is four. The improvement in relative preference is four minus two, or two. The training signal depends on that change.

A policy that gives minus one and minus three has a gap of two. Both absolute scores improved compared with the reference. Their relative separation stayed the same. The simple DPO loss sees no increase in the preference margin.

The reverse can also happen. The chosen response becomes less likely, while the rejected response becomes much less likely. The margin improves. That is one reason to inspect generated answers and absolute scores alongside the training objective.

The reference should remain fixed throughout the comparison. If you accidentally train it together with the policy, both can drift. If you score the reference with a different chat template, you may measure formatting differences.

A common workflow begins with a supervised model and uses a frozen copy of that model as the reference. Our compact lab starts a fresh adapter on the instruction model. Disabling that new adapter supplies its original reference. These are different experiments.

If you want to continue from a trained supervised adapter, disabling every adapter would return the original base. That would lose the supervised reference. Preserve a frozen copy of the intended starting distribution or precompute its scores under controlled conditions.

### Read the loss in ordinary arithmetic

Subtract the rejected score from the chosen score for the trainable policy. Repeat for the reference. Subtract the reference gap from the policy gap. Multiply by a positive coefficient called beta.

Call the result z. The **sigmoid** function maps z to a value between zero and one. It equals one divided by one plus the exponential of negative z. The DPO loss for this pair is the negative natural logarithm of that sigmoid.

When both gaps match, z is zero. The sigmoid is one half. The loss is about 0.693. A positive improvement lowers the loss. A negative change raises it.

Beta changes the scale of this comparison and the balance implied by the DPO objective. The same setting can behave differently with another dataset, reference or learning rate. Avoid treating it as a universal dial for creativity or truth.

The example program uses beta 0.5 to make the arithmetic visible. The GPU lab uses 0.1 as a starting experiment. Compare settings on development pairs and generated cards. A falling preference loss alone is insufficient evidence for release.

**Checked: 15 December 2026.** The [DPO paper](https://arxiv.org/abs/2305.18290) defines the objective. The [TRL trainer guide](https://huggingface.co/docs/trl/dpo_trainer) illustrates preference formats and additional variants. The companion computes the basic objective directly.

## Build it

### Calculate three preference scores

The fake supplies the reference pair from the previous section. The first policy equals the reference. The second doubles its gap. The third gives the responses equal scores. The program prints one loss per policy.

The expression in the return statement is a stable way to calculate the logarithm of one plus an exponential. A naive implementation can overflow for a very negative margin. Taking the absolute value inside the negative exponential keeps that intermediate bounded.

**Chapter 6 · preference.py**

~~~python
from math import exp, log1p


def fake() -> tuple[float, float]:
    return -4.0, -6.0


def loss(
    policy: tuple[float, float],
    reference: tuple[float, float],
    beta: float,
) -> float:
    if beta <= 0:
        raise ValueError("beta must be positive")
    chosen, rejected = policy
    old_chosen, old_rejected = reference
    gap = beta * (
        (chosen - rejected)
        - (old_chosen - old_rejected)
    )
    return max(-gap, 0) + log1p(exp(-abs(gap)))


if __name__ == "__main__":
    ref = fake()
    for pair in [
        ref,
        (-3.0, -7.0),
        (-6.0, -6.0),
    ]:
        print(f"{loss(pair, ref, 0.5):.4f}")
~~~

**Expected output**

~~~text
0.6931
0.3133
1.3133
~~~

The first line matches the loss for an unchanged preference. The second has a gap improvement of two. Multiplication by one half gives z equal to one. The sigmoid is about 0.731 and the loss is about 0.313.

The last policy has a gap of zero. The reference gap was two. The scaled change is minus one, which produces a loss around 1.313. The ranking now makes sense without relying on a trainer's progress display.

One pair can produce a low loss even while the model performs poorly on new prompts. A training batch estimates how the policy separates supplied alternatives. The user sees an answer sampled or decoded from a much larger set of possibilities.

### Runs on your machine — update a preference adapter

Open the preference section of the companion notebook after the data check. The training rows include both an approved card and a rejected card. The script reads them under the same user message and constructs two complete token sequences.

For the frozen reference it disables the new adapter and gradient tracking. It scores the chosen response and then the rejected response. For the trainable policy it enables the adapter and repeats both calculations with gradients.

The model's ordinary causal loss is a mean over valid next-token targets in this setup. The scoring function multiplies by the number of those targets and changes the sign. This recovers a summed response log probability for a single example.

The script computes the two gaps, applies the stable log-sigmoid function and performs an optimiser step. The preference branch uses a smaller starting learning rate of 0.000005. It writes a separate adapter directory and paired development generations.

That is four forward computations per pair in this straightforward implementation. The two policy computations retain information for backward propagation. A configuration that fits supervised training can run out of memory on preference training.

A frozen reference can be scored in advance. Save the row identity, exact tokenisation, reference revision and response scores. If you later change the template, truncation or candidate answer, the cached number may describe a different sequence. Invalidate it.

The supplied preference pairs are intentionally small and easy to inspect. Some combine more than one defect. For a useful experiment replace them with carefully controlled comparisons, including pairs where both candidates are plausible.

Inspect the first step before committing to a longer run. With a zero initial adapter effect and deterministic scoring, the initial loss should be close to 0.693. Dropout or numerical differences can disturb that expectation. A dramatic discrepancy deserves investigation.

The CPU smoke test performs an actual gradient update using a tiny randomly initialised Qwen architecture and artificial tokens. It checks that the frozen reference remains stable and the reloaded adapter reduces loss on that toy pair. It cannot tell you whether the preferred response teaches a useful fact.

### Evaluate the preference you actually intended

Construct development pairs that vary length independently of quality. Include a short wrong answer against a longer correct one. Include a short correct answer against an unnecessarily elaborate answer. Include pairs with equal length and a single changed comparator.

Track the fraction of pairs in which the policy gives the chosen answer a higher score. Also record how many were already correct under the reference. A high preference accuracy can come entirely from the starting model.

Then generate fresh cards without supplying either candidate. The model might rank the two provided answers correctly while generating a third, unsupported answer. Evaluate that generation with the Chapter 4 rubric.

Measure response length, omitted conditions, malformed cards and abstentions where applicable. A sudden drop in length accompanied by lost qualifiers suggests a shortcut. A rise in repeated explanatory sentences may reveal a different shortcut.

Use the simpler supervised adapter as a competing deployment choice. A DPO experiment adds data collection and scoring work. It earns that effort when the resulting cards improve on the distinctions reviewers actually care about.

### Distillation starts with a teacher you can inspect

**Knowledge distillation** trains a smaller student to reproduce useful behaviour from a teacher. The teacher can be a larger model, an ensemble or a more expensive process. The goal is to retain useful performance under a smaller operating budget.

In **sequence distillation**, the teacher generates complete responses. You select, review and train on those responses as supervised targets. This approach works when you can obtain text but cannot inspect the teacher's internal probability distribution.

In **soft-target distillation**, the student learns from a distribution over possible outputs. The teacher can reveal that two alternatives are nearly equally plausible while a third is unlikely. A single chosen text removes some of that information.

A **temperature** rescales scores before probabilities are calculated. Higher temperatures can spread probability across more alternatives. A common objective measures the divergence between softened teacher and student distributions and combines it with ordinary supervised loss.

Directly comparing token distributions requires compatible vocabularies or a carefully designed mapping. Two tokenizers can split the same word differently. Comparing their numerical token identifiers as if they represented identical events would produce meaningless supervision.

For Shelf, sequence distillation is a practical starting point. A larger local model can propose questions from permitted training passages. A reviewer checks them against the evidence. The smaller model receives only approved targets.

### Build a teacher pipeline that can reject its teacher

Freeze the training groups first. Keep the final test references independent of the teacher. A teacher that writes both the training answers and the exam can reward imitation of its favourite wording.

Send each permitted training passage through the same task description used by the student. Ask for one card. Store the teacher revision, prompt revision, source identity, raw output and validation outcome in a controlled working area.

The companion's teacher utility reuses the local client. It selects only training rows and creates a separate candidate file. It leaves the original reviewed dataset untouched. You can inspect a proposed card without granting it automatic admission.

A structural check rejects missing fields. A second check compares quantities and units with the source. This can flag an invented number, although a valid paraphrase such as two days for 48 hours needs a more careful judgement.

Have a reviewer check the teaching point. A perfectly supported question may test an unimportant word while ignoring the central rule. Reject cards that merely ask the reader to repeat a heading.

Consider a sample of 100 teacher proposals. Assume 84 pass structural validation, 70 preserve all necessary facts and 56 teach a useful idea. At a generation cost of 28 minutes, the effective generation time per accepted example is thirty seconds.

That figure excludes review. If every proposal takes one minute to inspect, the full effort becomes 128 minutes for 56 accepted examples. A human writing from scratch in two minutes per card would use 112 minutes. The teacher pipeline loses on that workload.

A teacher can still add value by proposing diverse examples or exposing ambiguous passages. Measure the outcome you need. Counting raw generations gives a distorted picture of the benefit.

After review, copy approved targets into a new version of the training data. Preserve the original group and key. Re-run validation and supervised training. Compare the student with the original small model, the teacher and a human-reviewed reference set.

The student can occasionally outperform a teacher on a narrow task after careful filtering. It can also inherit systematic mistakes. Evaluation against independently reviewed evidence is what distinguishes those outcomes.

### Sometimes the generator never had a chance

Return to the seven-day error. Suppose the correct voice schedule appears at position nine among retrieved passages. The application supplies only the first three. A preference loss on generated answers cannot move that schedule into view.

An **embedding model** maps text to a numerical vector. A retrieval system compares query and document vectors to locate promising candidates. A **re-ranker** examines a smaller candidate list and changes its ordering before the application selects evidence.

If the relevant passage never enters the candidate list, a re-ranker cannot recover it. Improve first-stage recall, filtering or indexing. If the passage appears regularly but too low, a re-ranker may solve the problem with a smaller change.

A **positive** is a passage that answers the query under the correct conditions. A **negative** is an unsuitable passage. A **hard negative** looks relevant but fails an important condition. The typed schedule is a strong hard negative for a voice question.

A false negative is actually valid evidence that was labelled unsuitable. Suppose both a schedule and a carefully maintained summary answer the question. Training one as a negative can teach the model to suppress useful material.

Review candidate identities and versions before training. A superseded schedule may be wrong for a current question and exactly right for a historical one. The label belongs to the query and passage together.

### Train a tiny re-ranker you can understand

The companion's rank.py starts with two features per candidate. The first is a synthetic similarity score. The second is one when the candidate's mode matches the query and zero otherwise. A weighted sum gives the candidate score.

Start with a weight of one on similarity and zero on mode agreement. A voice passage with features 0.6 and one loses to a typed passage with features 0.9 and zero. The initial margin for the correct passage is minus 0.3.

The pairwise objective rewards a larger score for the positive passage. The program subtracts the negative feature vector from the positive one. It adjusts the weights in that direction, with a larger update when the current margin is poor.

For the first pair the difference is minus 0.3 and positive one. The first weight falls slightly. The second rises. Repeated comparisons teach the scorer that a mode match matters under these examples.

After thirty passes through two training pairs, the supplied program prints weights near 0.455 and 1.817. It then ranks a held-out synthetic positive with similarity 0.55 above a mismatched passage with similarity 0.95.

This is a trained linear re-ranker. It uses handcrafted features and no language encoder. It demonstrates how a pairwise signal changes ordering. The tiny held-out check shows only that the update worked on a related example.

If mode is a mandatory eligibility rule and reliable metadata exists, apply it as an explicit filter. A learned weight can be overwhelmed by another feature. Permissions and hard eligibility conditions belong outside a probabilistic ranking decision.

### Move the same signal into an embedding model

For a domain adaptation experiment, choose a permitted pretrained sentence encoder and freeze a baseline retrieval run. Prepare query-positive pairs and carefully reviewed hard negatives. Hold related source groups together, just as you did for the generator.

A **contrastive loss** encourages the query to score its positive above alternatives. In a batch of query-positive pairs, other positives can sometimes serve as negatives for each query. This is efficient when those passages genuinely answer different questions.

If several queries share a valid schedule, treating their positives as mutual negatives creates conflicting supervision. Group examples carefully or use a loss and dataset representation that can express multiple positives.

A **bi-encoder** embeds the query and passage separately. Document vectors can be computed ahead of time. A **cross-encoder** processes a query and passage together, allowing richer interaction at the cost of a separate computation for each pair.

When you change a shared document encoder, rebuild the document vectors. A new query vector and an old document vector can occupy incompatible spaces even if their lengths match. Version the encoder, index, preprocessing and similarity function together.

A re-ranker placed after an unchanged retriever often avoids rebuilding that first index. It adds work proportional to the candidate count. Measure quality and delay at several cutoffs before selecting how many passages to score.

**Checked: 15 December 2026.** The [Sentence Transformers loss guide](https://sbert.net/docs/sentence_transformer/loss_overview.html) connects training objectives with the available forms of supervision. The companion's linear example needs only the standard library.

### Measure the stage you changed

**Recall at k** measures what fraction of the relevant items appear among the first k results. When each query has one relevant passage, this becomes a hit or miss. With several valid sources, a single hit may leave important evidence missing.

**Reciprocal rank** gives one divided by the position of the first relevant result. A correct passage at position four earns 0.25. Moving it to position one earns one. Average those values across queries to obtain mean reciprocal rank.

Imagine a query requiring both the voice record and its schedule. A first relevant result at position one earns a perfect reciprocal rank. The schedule might still be absent. Add a measure of complete evidence coverage for multi-source questions.

After improving the retrieval metric, repeat the end-to-end evaluation. A higher-ranked source can be truncated by packing or ignored by the generator. Follow the change all the way to the reviewed card and the reader's waiting time.

## What goes wrong

### The preferred answer is always shorter

The model learns to omit conditions. Include examples where the longer response wins for a clear reason. Compare length distributions and review the short answers that changed meaning.

### The reference keeps moving

Both policy and reference scores change after each update on the same fixed sequence. Verify that the base remains frozen, dropout is controlled and the reference path excludes trainable updates.

### The student repeats a teacher's favourite error

Independent reviewers find a recurring unsupported assumption. Trace those cards to the teacher revision and remove or correct affected targets. Keep the error as a held-out regression where appropriate.

### Retrieval improves in a notebook and fails in the app

The new query encoder is searching old document vectors. Rebuild the compatible index, verify its version at startup and switch the query path and index together.

### The re-ranker never sees the answer

First-stage retrieval omits the required passage. Inspect candidate recall before tuning the second stage. Check filters and source completeness before changing the embedding loss.

## Interview corner

**Why subtract the reference gap in DPO?**

It measures how the policy's relative preference changed from a fixed starting point. A pair the reference already strongly prefers should be interpreted in that context.

**How does sequence distillation differ from soft-target training?**

Sequence distillation uses selected teacher completions as targets. Soft-target training compares probability distributions and requires compatible output representations or an explicit alignment method.

**When would you tune a re-ranker before the generator?**

When relevant evidence usually reaches the candidate list but falls below the supplied cutoff. I confirm that ideal evidence improves the final answer before investing in ranking.

## Shelf step

Keep three separate experiment records. One describes improved card wording, another records teacher-generated training material and a third tracks evidence ordering. Each needs its own baseline and a common end-to-end check.

Choose the simplest change that addresses the observed failure. A reviewed supervised adapter can remain your main card model while a re-ranker experiment continues separately. Preserve the graph's evidence requirements in either case.

The next chapter follows a selected model into a running service. Training gives you parameters. Serving determines whether readers receive the expected behaviour within a practical time and cost.

## Recap

- Keep the prompt and evidence identical within a preference pair.
- Compare policy and reference gaps using the intended response tokens.
- Review teacher proposals before they enter supervised training.
- Separate candidate recall from final ordering and generation quality.
- Release compatible query encoders and document indexes together.

## Workbook pointer

Exercises: Workbook 9, Chapter 6.
