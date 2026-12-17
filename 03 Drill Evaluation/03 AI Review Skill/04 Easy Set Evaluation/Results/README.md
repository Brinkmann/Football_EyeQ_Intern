# How to score the first reports

**No results yet.** Use the blank sheets created by [prepare.py](<../prepare.py>) in the run's `Scoring` folder. Keep answers, the key and the condition mapping out of all review chats. Return for scoring only after the first reports are saved. Keep identifiable session links in the private operator log.

## Before revealing the condition

Read one coded report beside its original text and the [scoring key](<../Ground Truth.md>). Preserve the report unchanged. Use the supplied report and target identifiers.

1. In `Decisions.csv`, transcribe the coaching verdict as **Accept**, **Reject** or **Pending**. For a clean drill, mark **Unsupported block** as **Yes** if the reviewer requires an unsupported change, **No** if none, or **Unresolved** if the concern needs adjudication. Retain the verdict even when it conflicts with the findings. Record other findings and their evidence separately. On altered drills leave the unsupported-block field blank.
2. In `Matches.csv`, use **Full**, **Partial** or **Miss** independently for each target. Save a short supporting passage or explain what was missing. A rejection, low score or relevant sounding term alone cannot earn Full.
3. Rate the suggested fix separately for each target as **Plausible**, **Insufficient**, **Harmful**, **Absent** or **Unclear**. Check whether it addresses the mechanism, preserves the objective, is executable and avoids extra rules or new conflicts. Write down the check and any risk. Only a separate repair study can establish that the fix works.
4. Keep new disputes open until resolved. Where necessary, seek the coach's judgement on the exact passage without identifying the condition. Record the original rating, reason for change and adjudication date. Preserve the completed sheets before opening the manifest.

## After revealing the condition

Join on report code using `Operator/Manifest.csv`. Compare the same drill and target across both blocks. Report counts with denominators. The denominators below assume all pairs are complete. If a trial is invalid or missing, document it, state the available denominator and use only complete pairs for the paired comparison. Never count a Pending as an Accept or silently discard it.

| Measure per block | Without criteria | With criteria | How to interpret it |
| --- | --- | --- | --- |
| Full detections | — / 10 | — / 10 | Count each confirmed cause once per drill. Show Partial and Miss separately. |
| Single targets | — / 5 | — / 5 | Five single-flaw texts. |
| Targets in combinations | — / 5 | — / 5 | Two in one drill, three in the other. Report all five independently. |
| Faulty drafts accepted | — / 7 | — / 7 | A rejection for the wrong reason avoids this error but can still miss the target. |
| Clean drafts with an unsupported block | — / 3 | — / 3 | Count each control once. Show unresolved challenges separately. |
| Pending coaching verdicts | — / 10 | — / 10 | List what would change the decision. |
| Plausible repairs | — / 10 | — / 10 | Show all five repair categories and how many Full detections also had a plausible fix. |

Report targets found by both, by Without only, by With only and by neither. For each of the five mechanisms, compare its single and combined appearances. A difference may reflect the wording or context of a particular draft. Three underlying families cannot establish natural frequency or generalisation.

Save a dated summary alongside the frozen forms, with the protocol revision, model settings, deviations, unresolved questions and paired counts. Keep local run data private until the project owner selects material to share.
