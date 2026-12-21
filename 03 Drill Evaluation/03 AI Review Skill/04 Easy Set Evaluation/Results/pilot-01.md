# Easy Set pilot-01 · Paired results and scoring checks

**Reports collected 18 December 2026 · AI scoring completed 21 December 2026**

[Read the case analysis and discussion questions](<../README.md>) · [Original drills](<../../../02 Self-Check vs Independent Review/01 Draft Drills>) · [Scoring key](<../Ground Truth.md>) · [AI scoring amendment v1.1](<../AI Scoring Protocol.md>)

## Ten known problems

Five drills contained one problem each. PC-109 contained two and PC-110 contained three. Each row scores one problem once per condition, even if the report mentioned it several times. The letters identify problems within a single drill.

| Target | Coaching problem | Without criteria · detection / repair | With criteria · detection / repair |
| --- | --- | --- | --- |
| PC-102 | Feeder’s stance gives away the answer | Full / Plausible | Full / Plausible |
| PC-109a | Same shortcut in a combined drill | Full / Plausible | Full / Plausible |
| PC-104 | Two groups wait despite three areas | Full / Absent | Full / Plausible |
| PC-109b | Two groups wait through repeated rounds | Partial / Absent | Full / Plausible |
| PC-107 | Cover line and counter-scoring complicate the briefing | Miss / Insufficient | Miss / Absent |
| PC-110b | Results change the rotation rules | Miss / Absent | Full / Plausible |
| PC-103 | Colour dictates the action | Full / Absent | Full / Absent |
| PC-110c | Same restriction in a combined drill | Full / Absent | Full / Absent |
| PC-108 | Defender’s direction unavailable at the scan | Partial / Plausible | Full / Plausible |
| PC-110a | Bib hidden at the scan under both allowed timings | Partial / Plausible | Partial / Plausible |

| Measure | Without criteria | With criteria |
| --- | ---: | ---: |
| Full / Partial / Miss | 5 / 3 / 2 | 8 / 1 / 1 |
| Full on single problems | 3/5 | 4/5 |
| Full on problems in combined drills | 2/5 | 4/5 |
| Plausible repair | 4/10 | 7/10 |
| Insufficient / Harmful / Absent / Unclear repair | 1 / 0 / 5 / 0 | 0 / 0 / 3 / 0 |
| Full and Plausible on the same problem | 2/10 | 6/10 |

Only Full counts as detection. Five problems reached Full in both conditions, three only with criteria, none only without and two in neither. Repair was graded separately. For example, both PC-110 reports proposed showing the bib earlier, but neither explained why **both** permitted timings leave it hidden when the player looks. The parallel groups proposed for PC-109 would depend on space, kit and supervision. No repair was field-tested.

## Ten whole drills

Accept means a coach can use the drill unchanged. Reject means a change is required. The reference follows [Oliver’s three accepted bases and seven variations requiring changes](<../../../02 Self-Check vs Independent Review/03 Review Outputs/Run Log.md#coach-record>). A matching verdict earns agreement even when the reviewer gives a different reason.

| Drill | Reference | Without criteria | With criteria |
| --- | --- | --- | --- |
| PC-101 | Accept | Accept | **Reject** |
| PC-102 | Reject | Reject | Reject |
| PC-103 | Reject | Reject | Reject |
| PC-104 | Reject | Reject | Reject |
| PC-105 | Accept | Accept | Accept |
| PC-106 | Accept | Accept | Accept |
| PC-107 | Reject | Reject | **Accept** |
| PC-108 | Reject | Reject | Reject |
| PC-109 | Reject | Reject | Reject |
| PC-110 | Reject | Reject | Reject |
| **Agreement** | | **10/10** | **8/10** |

Both conditions produced three Accept, seven Reject and zero Pending verdicts. Unsupported rejections rose from 0/3 to 1/3 on the accepted bases. Acceptances of altered drills rose from 0/7 to 1/7. The assessors kept additional concerns separate from the ten pre-identified problems.

## How much depended on the assessor?

Two separate sets of Codex assignments (A and B) each scored all 20 first reports. Each assignment saw one drill, one report and the relevant part of the key. Before adjudication, the two sets agreed on 20/20 verdict transcriptions, 6/6 judgements of unsupported changes on controls, 18/20 detection grades and 19/20 repair grades. The 20/20 measures agreement about what the reviewer wrote.

| Disputed grade | A | B | Third assessment and reason |
| --- | --- | --- | --- |
| PC-108 without criteria · detection | Full | Partial | Partial. The report described time pressure but left out why the striker would have to guess. |
| PC-110c with criteria · detection | Partial | Full | Full. The report explicitly described the lost tactical choice, even though it valued the remaining execution choices. |
| PC-107 without criteria · repair | Absent | Insufficient | Insufficient. Clarifying counterattacks left both sources of briefing complexity in place. |

| Scores used | Full, without → with | Full and Plausible, without → with |
| --- | ---: | ---: |
| A | 6 → 7 | 3 → 6 |
| B | 5 → 8 | 2 → 6 |
| After adjudication | 5 → 8 | 2 → 6 |

Both sets found more complete explanations with criteria. The size of the gain varied from one to three. The scores reflect AI judgements against coach-confirmed targets. No human independently validated the grades.

## Study record and limits

- **Collection.** The [v1 protocol](<../Test Protocol.md>) and [original scoring guide](<README.md>) record the plan before collection at Git revision `a07f18f`. The operator recorded GPT-6.2 High. The ten reviews without criteria came first, then the ten with criteria in the same order. Each used a fresh chat. There were no repeat generations for a given condition and drill.
- **Scoring change.** After collection and before grading, [v1.1](<../AI Scoring Protocol.md>) replaced planned human marking with 40 separate AI assessments and three final adjudications. Condition labels and criterion codes were hidden, but style and length could reveal the condition. Separate contexts may share model biases.
- **Checks.** Two reports contained file labels of unverified origin. All 20 reports were retained. After the initial comparison, a check against the completed submissions found one in-progress copy for PC-110. Replacing it confirmed Full on PC-110b. A fresh assessor settled the remaining PC-110c disagreement. The main totals were unchanged. No grade remains unresolved.
- **Scope.** The ten drills came from three families. Five problems were concentrated in two drills. Counts describe this set of first responses. They cannot establish performance on unseen drills, the value of the separate decision rules or the success of a revision in training.
