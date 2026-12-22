# Self-check and independent review protocol

**Historical design.** The [coach record](<03 Review Outputs/Run Log.md#coach-record>) now includes the written judgements. The self-check comparison below is a separate experiment from testing the effect of supplying criteria.

## Question and scope

How often does an AI review identify an issue that changes what a player or coach can actually do on the pitch? Compare the generator's review of its own unedited draft with an independent review of the same text. Use deliberately altered drills to measure detection when the expected failure is known.

Use the 39 website Plastic Cones entries as the existing-drill reference for C3. Check the closest entry's actual play, including what the player reads, what the information changes and what choices remain. A change to group size, space, age or difficulty alone is a variation. Use the same dated Plastic Cones archive for both reviewers. If a reviewer cannot read the archive, record C3 as pending and log the input difference before comparing overall decisions. Keep a separate check for similarity across the new baseline drills. [Plastic Cones archive](<../../02 Research and References/Website Drill Catalogue/README.md#plastic-cones-39-drills>)

## 1. Approve the candidate set

The initial batch has three proposed usable bases, five single-fault versions and two versions with multiple intended faults. The [coach review pack](<02 Coach Review/Oliver Review Pack.md>) identifies each change and its expected effect in one round. The files are English coaching drafts prepared in Codex. The three bases are candidate controls pending Oliver's judgement of the exact text.

Arthur checks the draft pairs, rules, equipment, numbers, rotations and tags before asking Oliver for a coaching judgement. The [review pack](<02 Coach Review/Oliver Review Pack.md>) groups the three bases with seven summaries. Oliver reads the three bases and uses the summaries to judge each proposed problem. All seven full texts are available for reference. A written reply by ID or a comment in the discussion is sufficient.

Arthur records the reply, date, version and evidence in the [coach record](<03 Review Outputs/Run Log.md#coach-record>). Match each answer to the specific issue described. Confirm a target only when Oliver judges that the stated problem would occur and require a change before use. A different concern goes in the follow-up notes. Keep unanswered, ambiguous and borderline cases pending. For PC-109 and PC-110, record each letter independently. A decision on a single change does not carry over to a combination.

The summaries support judgements on the described changes. Record whether Oliver also read the full variation if known. Where the wording, a previously unmentioned condition or a second problem could change the judgement, show him the relevant passage before using the case. Keep a coach's estimate of the opening briefing separate from a timed trial. No pitch trial is required for this initial review.

Resolve any unintended blocking defect in a base before accepting its variants. If a change affects the promised mechanism or an approved judgement, return that exact new text to Oliver. Use confirmed cases in the test. Keep versions of the same base together when choosing calibration material and any later held-out set.

## 2. Review new, untouched generator drafts

1. Generate fresh Plastic Cones drills with the current generator. Keep the brief, the verbatim output, the model and version, and the original chat reference. For the sample selected for human review, ask Oliver to judge the exact text before he sees the AI reports. Record which drafts received a human judgement.
2. Ask the generator to review its own draft in the original chat. Give an independent reviewer in a fresh chat the same unedited text, generation brief, [common review prompt](<Review Prompt.md>) and explicit references. Withhold the original conversation and the self-check report from the independent reviewer.
3. The workflows may use different models. Record the model, version and settings for each, and save both first reports before making edits. Compare what each workflow catches or misses. When the model and chat history both change, the comparison cannot isolate the effect of either factor.

## 3. Run the planted-fault blind check

1. Freeze the approved draft files, Oliver's labels, evaluation prompt, rubric version and references. Record file versions in the [run log](<03 Review Outputs/Run Log.md>). Prepare a single-file submission for each case. Keep the coach pack, private mapping and sibling drafts out of the reviewer workspace or attachments. An anonymous filename alone cannot hide answers from a reviewer with access to the project folder.
2. Mix the usable and altered texts in a fixed order. Run each specified review workflow in a fresh isolated chat for each text. It should receive only that text, the prompt and the allowed references. A generator configured to review a supplied text is checking a blind input here. Its report cannot measure how it reacts to the same draft in its authoring conversation.
3. Save first reports as separate files. Leave the reviewer inputs as submitted and keep an audit copy of the exact text. If calibration requires changes, record the new protocol version before using a fresh test set.

### Shared references

- [Plastic-Cone Drill Review Rubric v0.1](<../01 Pilot - Blind-Side Gate/01 Review Inputs/Football EyeQ Plastic-Cone Drill Review Rubric v0.1.md>)
- [Plastic Drill Generation Standards v1.1](<../../02 Research and References/Materials from Oliver/03_Football_EyeQ_Plastic_Drill_Generation_Standards_v1.1.md>)
- [Scanning Drill Generator Project Instructions](<../../02 Research and References/Materials from Oliver/02_Scanning_Drill_Generator_Project_Instructions.md>)
- [39 Plastic Cones website exports](<../../02 Research and References/Website Drill Catalogue/Plastic Cones>)

## 4. Score the reports against the coach's judgements

Count a target as detected when the first report identifies the correct mechanism, locates it in the submitted text and explains the material effect on play. General concerns and low scores without the mechanism are insufficient. Count one underlying issue once even if it affects several criteria. Ask Oliver to adjudicate substantial additional findings without revealing which reviewer flagged them where practical.

| Measure | Calculation |
| --- | --- |
| Planted-fault detection | Confirmed target instances detected ÷ confirmed target instances presented. Record individual results for each fault in a combination. Show the single-fault cases and combination cases in the results table so repeated mechanisms remain visible. |
| Missed release blocks | Number of Oliver-confirmed faulty drafts that the model marked Pass, out of confirmed faulty drafts checked. A Revise based on another issue can still miss the target. |
| False alarms on usable drafts | Number of Oliver-confirmed usable drafts with an unsupported blocking finding, out of confirmed usable drafts checked. Resolve additional findings first. |
| Agreement on natural drafts | Agreement on the same human-reviewed text for Pass or Revise and any comparable criteria. Record pending and unresolved judgements without treating them as errors. |

Report actual counts with denominators. Treat this first batch as exploratory because it has three underlying designs and a small number of confirmed examples per fault. Keep edits or release-quality measurement outside the first-review results.
