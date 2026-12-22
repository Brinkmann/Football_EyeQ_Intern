# Follow-up studies

**Proposed studies after the [Easy Set pilot](<04 Easy Set Evaluation/README.md#working-conclusion>).** The next question is whether the reviewer can tell Oliver which new drills need changing and why. Use the Easy Set to improve the method, then test a fixed version on unseen drills. Assess actual revisions separately.

## What to agree with Oliver

In his second written feedback (points 10–17), Oliver described the **Hard Set** as drafts he rejects from his own generator. A hidden flaw may become apparent only when a coach plays through a round in their head. “Hard” describes how difficult the flaw is to spot. A simple exercise for young players can contain one.

- **Keep some accepted drafts from the same batch.** Ask for comparable age bands and training goals where available, especially a drill that is demanding to play but easy to explain. A reviewer could match every verdict on a set of rejections by rejecting everything. Accepted drafts show how often it would block a usable drill.
- **Record one decision and one short reason per original draft.** Would Oliver run the base drill unchanged for its stated purpose? Keep any publication-only objection separate. Ask him to record his judgement before seeing the AI report.
- **Discuss the [three questions from the pilot](<04 Easy Set Evaluation/README.md#three-questions-for-discussion>).** Start with what a parent coach must explain or demonstrate before play. Use familiar cases to agree when a change is essential and which decision belongs to the player. Ask Oliver how he checks for ways to bypass a scan without disclosing the new cases.

## Calibrate on the Easy Set

Repeat the [original comparison](<04 Easy Set Evaluation/Test Protocol.md>) in fresh sessions to see how often the same drill receives a different decision or reason. Fix the model and settings, choose the number of repeats in advance and keep every first response. Report variation by drill. Repeated reviews of one text still represent one drill.

Test the [full reviewer](<02 Review Skill/football-eyeq-review/SKILL.md>) separately in **Review Only** mode. Compare its coaching decisions with the criteria-only reports on the same texts. The full reviewer adds the [severity and decision rules](<01 Review Standards/Severity and Decision Rules.md>) as well as other checks. To isolate the effect of those rules, add them alone to the criteria-only condition in a separate comparison. Preserve the pilot inputs and scores. Give each revised method its own version.

For each known problem, record whether the reviewer **explains the cause**, **requires a change** and **offers a plausible repair**. Record the **overall coaching verdict** once per drill. Check for the unnecessary rejection of PC-101, the missed briefing problem in PC-107 and the lack of a repair for the lost choice in PC-103 and PC-110c.

## Can the method reproduce Oliver’s decisions?

Two priorities follow from Oliver’s description of hidden flaws and the [paired Easy Set results](<04 Easy Set Evaluation/Results/pilot-01.md>).

| Priority | Evidence so far | Test on new drafts |
| --- | --- | --- |
| Can players succeed without scanning? | Both conditions caught the same giveaway in PC-102 and PC-109a. The feeder’s stance revealed the answer. | Trace a player through a round without the intended look. What else gives the answer away? Show whether the rules would still award success. |
| Can players follow a parent coach’s briefing? | Both reviews missed the briefing problem in PC-107, even though one rejected the drill. Only the review with criteria explained the rotation problem in PC-110b. | Reconstruct the shortest faithful briefing. Check what each player would do after a normal finish, a mistake and the first change of roles. |

### Run the blind comparison

1. Reserve whole drill families for validation. Keep related versions together. Freeze the reviewer, prompt, model settings, references and scoring plan before reading the new test cases.
2. Mix accepted and rejected drafts under neutral IDs. Give each fresh review session one unchanged draft and the fixed review materials. Withhold Oliver’s decisions, reasons, other versions and previous reports. Save all first reports before comparing them with his record.
3. Check whether the report explains the mechanism and consequence behind Oliver’s reason. On rejected drafts, also check whether the reviewer requires a change for that specific problem. Record who assessed the match. Have a second reader check a sample independently and refer consequential disagreements to Oliver.
4. Once a case informs a change to the method, keep it for future checks on familiar material. Reserve new families to test the revised version independently.

### Report decisions and reasons separately

| Measure | Count and denominator |
| --- | --- |
| Verdict agreement | Matching coaching decisions out of all drafts Oliver judged Accept or Reject |
| Missed rejections | Drafts the AI accepts out of those Oliver rejected |
| Incorrect rejections | Drafts the AI rejects out of those Oliver accepted |
| Agreement on the main reason | Reports that explain Oliver’s reason out of drafts with an assessable reason, split by his decision |
| Required change for the same reason | Reports requiring a fix for Oliver’s stated problem out of rejected drafts with an assessable reason |
| Pending | AI Pending verdicts out of each decision group |

Keep Pending in the group totals. List missing coach judgements and unclear reasons separately. A short reason may leave additional findings unresolved. If only rejected drafts are available, report results for that group alone. Leave incorrect rejections unmeasured until accepted drafts are available.

## How do age and difficulty affect the judgement?

Start with one rubric. The [age bands in Standards v1.1](<../../02 Research and References/Materials from Oliver/03_Football_EyeQ_Plastic_Drill_Generation_Standards_v1.1.md#age-bands>) set ceilings on the demands of play (rules 36–41). Record difficulty **within** each band (rule 52). Compare similar objectives within a band first, then examine pressure, timing and decision options across bands. Report how many drills each comparison covers. Look for repeated differences that Oliver can explain before proposing age-specific changes to the rubric.

PC-101 and PC-107 are both U11–U14, Moderate. Only PC-107 raised a briefing concern for Oliver. Use that pair to separate four questions. Across age bands, rules 21 and 27 allow five minutes for setup and under a minute for the parent coach to explain play.

| Question | Evidence to collect |
| --- | --- |
| Can the coach understand the page? | Can a first-time reader set out the roles and reconstruct the first round from the text alone? |
| Can the coach explain it? | Use the [B1 briefing check](<01 Review Standards/Drill Review Rubric v0.2.md#b--can-a-coach-explain-it-and-players-follow-it>). Record essential instructions, speaking pace and demonstration time. Keep estimates separate from timed trials. |
| Can players follow it? | Give a fresh listener only the briefing and demonstration. In PC-107, can they distinguish an unreachable feed (replay), a shot before crossing the line (rotate) and a defender gaining control before a shot (continue)? Record whether the evidence comes from a written retelling or from players on the pitch. |
| How demanding is the football? | Identify the decision the player must make under pressure. Hold the cue fixed and vary the space. Check whether the player can still make the intended choice. A technical error alone says little about understanding. |

## Can the generator check its own draft?

For the [self-check comparison](<../02 Self-Check vs Independent Review/Test Protocol.md>), retain the generation brief, original chat and unedited draft. Collect the generator’s self-check in that chat and an independent review of the same draft in a fresh session. Keep both first reports before editing. A Hard Set text supplied on its own can test agreement with Oliver but cannot reproduce the original authoring context.

## How much review does a repair need?

Use the [Review Workflow](<02 Review Skill/football-eyeq-review/references/Review Workflow.md>) as the starting point. The [earlier pilot workflow](<../Football EyeQ Drill Review and Revision Workflow.md>) provides historical context.

Seal the first reports and their scores before making copies. For each draft needing repair, give all three approaches the same V0 text and the same first report with stable finding IDs. Keep the scoring key private. Fix the model, instructions and references across approaches. Start a separate editing session for each copy.

| Approach | Review after each revision | Maximum revisions after V0 |
| --- | --- | --- |
| A | Full mandatory checks and all 14 criteria | 2 |
| B | Changed passages, dependent rules, open findings and affected scenarios | 2 |
| C | Same checks as B | 3 |

Compare A with B to study review scope. Compare B with C to study the value of allowing a third revision. Use the same first two snapshots for B and C. Continue C only where a specific unresolved defect warrants another attempt. Stop early when the repair is sufficient, external evidence is needed or a stopping rule applies. Preserve rule 45 on repeated human rejection for clarity.

At each endpoint, give a fresh independent reviewer the candidate and fixed references. Hide the approach, previous drafts and findings. Apply all mandatory checks and all 14 criteria, including to candidates that reached their limit. Seal the final verdict before matching findings. Keep this assessment outside the editing loop.

### What to record

Save every draft and report. Add a row per version, including V0 and the final assessment. Record who verified each repair and link each introduced problem to the change that caused it. Check older snapshots before classifying a newly discovered problem.

| Case and approach | Snapshot and report | Verified, open and introduced IDs | Essential and avoidable edits | Briefing branches and estimated seconds | Calls and elapsed minutes | Human referrals and minutes | Verdict |
| --- | --- | --- | --- | --- | --- | --- | --- |
| | | | | | | | |

Compare matched drafts on defects resolved, new problems and remaining blockers. Check whether each change preserved the objective and whether a simpler repair would work. Use the same B1 briefing method throughout, including restarts and rotations. Record any timed trial separately.

## Does a second opinion help?

In a separate optional study, copy a stalled two-revision draft. Compare one reviewer with three independent reviewers taking the coach, critical review and simplification perspectives. Allow one diagnostic discussion and at most one further repair per approach under the workflow’s safeguards. Repeat the independent final assessment and record the extra cost.
