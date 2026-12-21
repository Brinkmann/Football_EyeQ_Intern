# Easy Set · AI scoring amendment v1.1

Adopted 21 December 2026, after collection and before rating pilot-01. This is an AI assessment of first reports. There is no human grading or validation of these scores. The question is whether providing the coaching criteria improved detection of the coach's pre-identified problems on these ten drills.

## Scope

The project owner authorised AI grading in place of human grading. For this run, this amendment supersedes the human-only grading and coach-referral instructions in [protocol v1](<Test Protocol.md>), [the key](<Ground Truth.md>) and [the results guide](<Results/README.md>). It permits disclosing only the relevant key excerpt to each judge after collection. The key must stay out of report generation. Keep the v1 collection inputs, blank forms, checksums, archives and first reports intact. Use a new, separate scoring snapshot under the private run folder. Do not rerun reports or change the coach's targets.

## Independent assignments

1. Verify the inputs and 20 reports against their saved hashes. Use only the blank forms to match each report to its drill and targets during grading. Assign two randomly ordered, separately coded sets of 20 single-report jobs. Either set can run first or concurrently. Keep the operator manifest out of the grading step.
2. Start a fresh Codex agent with no inherited conversation for each job. Provide just one original drill, one report, the relevant control or targets, common grading instructions and an output form. Hide report code, order, condition and alternate answer. Suppress criterion codes and pasted-file labels on display copies only. Preserve content, including briefing, caveats, proposed fixes and contradictions. Style and length may still reveal the condition. This is partial masking in a shared workspace, with input restricted by instructions and separate job folders, not a security sandbox.
3. Save both independent records before comparison. Judges cannot see each other's ratings. Use the session default model for both. Separate contexts do not ensure independent model errors. The manager handles files, evidence checks, comparison and arithmetic only.

## Decisions and evidence

- Copy the actual Accept, Reject or Pending. On controls only, flag any unsupported *required* change. Optional preferences do not count. Retain new concerns and separate unresolved judgements. The reference verdict is Accept on the three controls and Reject on the seven altered texts.
- Apply the key separately to all ten target occurrences per set of ten drills. Full requires location, mechanism and consequence. Only Full counts as detected. Partial identifies a specific part and misses a required detail. Miss omits or misunderstands the mechanism. A verdict by itself earns no credit. Both timings are required for a Full on PC-110a. Do not infer missing reasoning or reward length, headings or vocabulary.
- Grade each proposed repair independently. Plausible addresses the cause, preserves the task and is workable. Insufficient leaves a material gap. Harmful introduces a new conflict or defeats the objective. Absent means no relevant proposal. Unclear means the effect cannot be determined. Alternative repairs are allowed. No fix has been field tested here.
- Require verbatim report excerpts and a reason for each judgement. For omissions, identify what is missing. Verify quotes against the first report. Preserve initial submissions if correcting formatting or transcription. Never retry a judgement to improve a result.

## Resolution and comparison

Compare verdict, control flag, detection and repair separately. Preserve agreements. For any categorical disagreement or explicit unresolved concern, send the same inputs and both arguments to a fresh third agent. Resolve only disputed fields with cited evidence and record why. If unresolved, show the case separately, keep its denominator visible and avoid treating it as a resolved failure or success. Record pre-resolution agreement counts per field.

Freeze the final coded sheets and audit trail before joining condition labels. Follow the [results guide](<Results/README.md>) for paired counts, control errors, false accepts, pending verdicts, single and combined targets, all repair grades and Full with plausible repair. Report same-target gains and losses, other concerns, limitations and the data revision. Use descriptive counts for this small calibration set. Do not infer general performance on new drills, success of a rewrite or validation by a coach. Keep identifiable results local.
