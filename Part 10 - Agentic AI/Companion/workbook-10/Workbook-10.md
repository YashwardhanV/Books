# Workbook 10 · Forward Deployed and Career

This workbook accompanies *Part 10 : Agentic AI*. Keep all data synthetic unless a real organisation has explicitly approved a different process. Each exercise ends with evidence you can review. Write your own implementation and answers. The two project briefs follow the chapter exercises.

## Chapter 1 · The FDE role and discovery

### 1.1 · Reconstruct a decision

Ask a volunteer to find the right chapter in two editions of a fictional handbook. Start with a named task. Observe which tabs they open, where they pause and what they copy. Ask for the reason behind the second source they consult. Switch roles and repeat.

Keep a table of actions, elapsed time and active work. Record one difference between what the requester originally wanted and what the operator needed. Remove identifying details.

### 1.2 · Write a decision agreement

Complete the spec template in this folder. Use a small comparison set, a credible manual baseline, a named decision role, a deadline and a veto condition. Ask someone else to mark five examples using only your written definitions. Revise any ambiguous wording and keep both versions.

### 1.3 · Break the denominator

Add one timeout, one fast wrong answer, one slow correct answer and one task outside the agreed scope to your sample. Predict the counts before running Chapter 1's code. Record how you classify each row. Explain which rows should still appear in the study log.

## Chapter 2 · Enterprise reality

### 2.1 · Build the permission matrix

Create two synthetic tenants with the same group name. Give a reader access to a chapter in one tenant and private annotations in neither. Add a second reader who owns an annotation. Write a row for each combination of reader, tenant, resource and action. State the expected model-visible keys.

### 2.2 · Test changing permissions

Extend the fake model test to capture input from a follow-up question. Revoke a grant between selection and delivery through a controlled callback. Run again with the source in a warm cache. Preserve assertions for retrieval, model input, displayed answer and source opening.

### 2.3 · Inventory the copies

Draw the paths of an invented handwritten phone number on a scan. Include logs, test fixtures, exports and restored backups. For each destination, choose a purpose, owner, minimum data and removal test. Mark questions that require a privacy specialist.

## Chapter 3 · Messy documents at scale

### 3.1 · Reconstruct a row

Open the scanner folder. Map the nine tokens in the observed output to the image. Define a row tolerance using the observed positions. Explain why the horizontal position also matters. Document a condition that would make the mapping uncertain.

### 3.2 · Find the expensive stage

Use the chapter's 12,000-page import. Change the vision fraction from five to ten percent. Keep one vision worker and four CPU workers. Estimate a lower bound, show units and explain what work can overlap.

### 3.3 · Choose a review rule

Create twenty labelled fields, including two correctly recognised numbers linked to the wrong headings. Compare two score cutoffs. Record the accepted error count and expected minutes of human review. Explain when a higher threshold fails to fix the problem.

## Chapter 4 · Production at the customer

### 4.1 · Build the release record

Create two local manifests for different parser versions. Include the paired index, embedding identity, prompt, schema compatibility and evaluation record. Change only the active version. Show what a request in progress should do during the switch.

### 4.2 · Rehearse rollback

Simulate a missing footnote in the candidate build. Withdraw a source after the old snapshot was created. Give the runbook to a partner. Record time to detection, containment and verified recovery. Confirm the withdrawn source stays unavailable.

### 4.3 · Improve the alert

Run the release example with thirty requests and twenty errors. Explain why waiting for two hundred is a problem. Add a separate severe-error condition and a test where an audit outage and an error burst happen together. State which action takes precedence.

## Chapter 5 · Enterprise Knowledge Assistant

### 5.1 · Translate the spec

For each requirement K1 through K6, name a realistic failure and an observable check. Include a permitted control and a denial. Identify which requirements depend on an external team or a real service.

### 5.2 · Test selection and rendering separately

Create a valid record, a retired record and two conflicting approved records. Force the fake model to propose an unknown identifier. Check the exact displayed reference and the number of calls for each case. Keep the authority to publish outside the model.

### 5.3 · Prepare a pilot

Use the pilot sheet to design two matched sets of fictional tasks. Include a practice round and a counterbalanced order. Write a brief participant introduction, a stopping rule and a retention decision. Leave all observations blank until you run the study.

## Chapter 6 · Proving value

### 6.1 · Recreate the report

Use the timing CSV in the capstone folder. Compute all three verification totals, the timely totals and the four cells of the paired comparison. Check the result with the replay program. Repeat using 140 seconds for all interfaces. Label this second analysis exploratory.

### 6.2 · Challenge the economics

Start with 2,400 eligible tasks per month, ninety saved active seconds, ₹600 per hour and ₹12,000 recurring cost. Compare three usable fractions. Add a separate maintenance cost. Calculate when the conclusion changes and name the assumption you would measure first.

### 6.3 · Demo the limit

Record a short demonstration containing a correct lookup, missing information and a conflict. Show a source opening. Ask a listener what changed in the business system. If they think a refund was approved, revise the demo and repeat.

## Chapter 7 · System design interviews

### 7.1 · Draw four systems

Spend ten minutes on each of the four chapter scenarios. On each drawing label the source of truth, identity boundary, measured outcome and the action you must be able to undo or reconcile. Give each drawing a different failure case.

### 7.2 · Resize document search

Change the average document to forty passages. Add a second index during migration and two copies of each. Calculate raw vector storage in GB. Keep a separate estimate for text, indexes and backups. Repeat the ingestion estimate for a fifteen-minute update target.

### 7.3 · Handle an interruption

A person confirms a support ticket by voice and interrupts the confirmation playback. Walk through the system state before and after the remote ticket commit. Record which operation can be cancelled and how the user learns the final outcome.

## Chapter 8 · Your AI engineering career

### 8.1 · Review your claims

Choose three claims in your project description. For each, identify a file, command or recorded observation that supports it. Flag simulations and estimates. Replace any unsupported claim with a precise statement about the work you performed.

### 8.2 · Fresh installation

Ask a peer to use the documented setup on a clean local copy. Observe without supplying extra commands. Record the first obstacle, the change you made and the result of a second attempt. Keep any private configuration out of the shared copy.

### 8.3 · Mock interview

Ask a peer to change one constraint halfway through your design. Score clarification, numbers, failure recovery and tradeoffs from zero to two. Zero means absent, one means asserted and two means demonstrated with evidence. Repeat the weakest part without notes.

## Project 1 · Document Scanner

**Goal.** Convert a supplied synthetic schedule into a verifiable evidence record. Separate automatic acceptance from uncertain recognition. The project is complete when another person can recover the same row and explain every review decision.

**Starter material.** The scanner folder contains a clean synthetic image, a local OCR runner, observed word positions and a CSV of proposed cells. You can use the saved observations without installing OCR. The proposed cells are independent test scenarios.

**Milestone 1.** Give the image an identifier, revision, page and digest. Record dimensions and a coordinate convention. Preserve the raw observations. Save the tool identity if you rerun recognition.

**Milestone 2.** Group words by vertical position and assign columns from headings. Recover region, days and event as one unit. Save the source coordinates used in the decision. Present a crop or the original page with a readable locator. Keep the scope of the policy in a separate reviewed field.

**Milestone 3.** Create additional fixtures for a missing heading, a repeated row, a faint digit, a rotated scan and conflicting text layers. Include an empty checkbox and a chart whose exact value cannot be read. Define when a person must review the result.

**Milestone 4.** Process the same page twice. Demonstrate that duplicates do not double the published records. Simulate a failed page and show how the remainder proceeds without publishing an incomplete policy. Measure fields accepted, accepted errors, review minutes and whether every source can be opened.

**Review evidence.** Include a manifest, labelled fixtures, extraction output, review decisions, a reproduction command and a short quality report. Reject the build if a wrong row is silently published or the citation points to an unrelated page.

## Project 2 · Enterprise Knowledge Assistant

**Goal.** Extend your own Shelf v7 into Shelf v8. Demonstrate two readers, controlled retrieval, an audit trail, a monitored release and a reviewable decision. The returns desk fixtures are a practice domain. Your own study library can use editions in place of circulars.

**Source pack.** Start from the synthetic policies CSV. June and July are the complete demonstration periods. End dates are exclusive. Normal desk use accepts published West rules for ordinary unopened goods. An editor may inspect drafts through a separate workflow. Unpublished records never control a desk answer.

**Challenge procedure.** Start each case from the same clean source pack and a K desk reader with a 1 July delivery. Change only the condition named below. Use the selector path so model visibility is measurable. Record the actual result independently from the provided key.

- For June, set delivery to 30 June. For July, retain the boundary date.
- For missing-date, remove the delivery date before search.
- For other-org, use a reader in tenant Z with an identically named group and no matching source.
- For no-grant, remove the reader's desk membership.
- For conflict, add a second published K rule for the same interval with a different key and value.
- For withdrawn, withdraw R4 without supplying a replacement.
- For revoked, remove the grant immediately after the fake model observes the card and before delivery.
- For bad-key, return an identifier outside the allowed set from the fake.
- For audit-offline, make the required event writer report failure after selection.

**Milestone 1.** Freeze a one-page spec and a source manifest. Establish the bookmark comparison. Keep the synthetic timing replay separate from your own pilot results.

**Milestone 2.** Implement the typed outcomes, enforce grants at the store and recheck before delivery. Test citations and conversation memory under revocation. Separate the audit event from ordinary telemetry.

**Milestone 3.** Route a scanned passage through Project 1. Introduce a missing heading and observe the review path. Prepare a local release and a rollback. Keep the current withdrawal and grant records during the switch.

**Milestone 4.** Run the ten challenges and store actual decisions, model-visible keys and reason codes. An expected dash means no model input. Check the complete release against a permitted control. Record skips, missing checks and unexpected results separately. A missing observation cannot pass.

**Milestone 5.** Run a supervised volunteer pilot only when the controls and agreed conditions are ready. Use invented data, participant agreement, separate test sessions and immediate manual fallback. Stop for a disclosure or failed required audit. End temporary access afterwards. If no participants are available, record the pilot as pending.

**Milestone 6.** Provide a short demo, an evaluation report, a release manifest and a handover rehearsal. Ask an actual reviewer to record a decision if appropriate. Keep approvals blank until obtained. Label any local-only release accurately.

**Completion evidence.** The independent reviewer should be able to reproduce a permitted lookup, a denied lookup, a revoked citation and a recovery. They should also be able to reconstruct your denominator, explain the limitations and locate the exact version tested.

## Series exit record

Use the adjacent exit checklist. Mark each row only after a demonstration without notes. Add the date, evidence and a short account of any remaining weakness. A blank row identifies a useful next practice session.
