# Easy Set · first-review protocol v1

**Ready for collection. No first reports have been collected.** This is a paired calibration exercise on ten unchanged texts from three drill families. It measures the effect of supplying explicit coaching criteria. It cannot establish performance on unseen drills, the quality of an automated rewrite or the benefit of multiple agents.

## One difference between the conditions

Use [one neutral request](<Common Prompt.md>) and the exact [original text](<../../02 Self-Check vs Independent Review/01 Draft Drills>) each time. Each session receives a single prepared message.

| Block | Extra material | Reports |
| --- | --- | --- |
| Without Criteria | None | 10 |
| With Criteria | The complete coaching section of [rubric v0.2](<../01 Review Standards/Drill Review Rubric v0.2.md>), including the B1 check | 10 |

Both conditions ask for the same coaching verdict, evidence and proposed fixes. The coach's judgement covers use on the pitch. C3 and D1–D3 concern publication and were outside that judgement. Keep scoring bands, the full skill, official references, catalogue, defect examples and multi-agent review out of **both** conditions. A full 14-item publication audit can be run separately on copies after the comparison. Do not substitute the earlier self-check prompt, which already tells the reviewer what to look for.

## Prepare and collect

1. From this folder run `python3 prepare.py pilot-01` once using Python 3.9 or later. If the folder exists, open its `Start here.md` directly. The script uses only the Python standard library and makes no model calls. It checks [frozen hashes](<Inputs.sha256>), prepares one file per task and creates blank records under `Local runs/pilot-01`. A fresh run needs a new name.
2. Fix one tool, model version, reasoning setting, output budget and language. Log all available settings and any unknowns in `Operator/Sessions.csv`. The first block omits criteria. The second repeats the same mixed order with criteria. Complete the blocks close together. A fixed block order cannot eliminate temporal drift.
3. Open a **new isolated chat for each file**. Disable memory, project instructions, connected files, tools and skills. Use a chat without access to this repository or its history. Paste only the complete text of the listed file. Never attach the folder, checklist, scoring key, another drill or earlier report. Reopening this project in another tab can still expose answers.
4. Save the **first** response unchanged as `Reports/<report code>.md` using the checklist. Record session details and any truncation, contamination or interruption. No retries to improve an answer, follow-ups or edits. Preserve invalid attempts separately, document replacements and flag missing pairs. Stop if the model or protocol changes mid-run and label any new run separately.
5. Freeze the raw reports before grading. Keep `Operator`, the checklist and prompts away from the scorer. Provide only the coded reports, blank `Scoring` sheets, original texts and [human scoring key](<Ground Truth.md>). A reviewer can sometimes mention a criterion in the answer, so record any visible clues. Keep case materials out of AI review sessions even after collection.

## Grade and compare

Use [the results guide](<Results/README.md>) to grade evidence before revealing the condition. Report matched counts, denominators and unresolved cases. A correct rejection for the wrong reason can still miss the target. A useful suggestion receives a separate assessment. Freeze the graded sheets and use `Operator/Manifest.csv` to pair the same drill and target across blocks.

Preserve this run and its inputs before changing any prompt, case, matching rule or criterion. Record the Git revision used. A new protocol version requires review of the changed inputs and regeneration of the checksum file. Repeated uses of these cases measure calibration and regression. Reserve new families for independent validation.

## Reproducibility checks

`python3 -m unittest -v test_prepare` exercises preparation in temporary directories without generating reviews. The script should refuse to overwrite a run or silently change an input. The task hash in the manifest covers the whole message, including the unedited drill. The study snapshot covers every source used for the comparison, including the human scoring instructions.

For an intentional new version, update the protocol, review the source diff and run `python3 -c "import prepare, pathlib; pathlib.Path('Inputs.sha256').write_text(prepare.snapshot(), encoding='utf-8')"` from this folder. Compare the changed hashes in Git before preparing a new run. Keep the earlier revision and operator record available.
