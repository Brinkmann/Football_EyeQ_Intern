# Football EyeQ · Reviewing a scanning drill

**AI Review Skill v0.1 · Rubric v0.2 · Pilot, 18 December 2026**

Can an AI identify the same reason a coach would change a drill, and suggest a repair that keeps it simple to teach? The reviewer gives the coach a short decision and keeps the detailed checks in the review record. The coach retains control of the drill.

| I want to… | Start here |
| --- | --- |
| Read the Easy Set findings | [Results and discussion](<04 Easy Set Evaluation/README.md>) · [Paired evidence](<04 Easy Set Evaluation/Results/pilot-01.md>) |
| Review a new drill | [Skill instructions](<02 Review Skill/football-eyeq-review/SKILL.md>) · [Report](<02 Review Skill/football-eyeq-review/references/Review Report Template.md>) |
| Understand a judgement | [14 criteria](<01 Review Standards/Drill Review Rubric v0.2.md>) · [Severity and decision rules](<01 Review Standards/Severity and Decision Rules.md>) |
| Try a repair on a copy | [Revision workflow](<02 Review Skill/football-eyeq-review/references/Review Workflow.md>) |
| Check how the pilot was run | [Collection protocol v1](<04 Easy Set Evaluation/Test Protocol.md>) · [AI scoring amendment v1.1](<04 Easy Set Evaluation/AI Scoring Protocol.md>) |
| Plan the next study | [Easy Set repeats, Hard Set testing and repair studies](<05 Follow-up Studies.md>) |

## Review one new drill

Provide the current draft and point Codex at the skill file above. Keep all other versions and the coach's judgements outside the review. The default request can be as short as this.

> Use the Football EyeQ review skill in Review Only mode on the attached drill. Give the coaching and publication decisions, explain each required change and suggest the smallest practical repair. Leave the draft unchanged.

For an actual revision request, ask for **Review and Revise on a copy**. The reviewer saves its first report, checks dependencies after each change and uses an independent full review for release. After two ordinary edits or earlier signs of a loop, pause for diagnosis. At most one genuinely different repair follows the pause.

**Portable copy.** From this folder run `python3 "02 Review Skill/build_skill.py"`. Extract the resulting `football-eyeq-review.zip` and keep the folder together. It contains the entry point, templates, rubric, general taxonomy, official references and 39 Plastic Cones texts. No installation or external service is required to read the files. In a separate project, point the reviewer at the extracted `SKILL.md`. Move an older export aside before rebuilding. Run the builder again after changes. The zip and local experiment runs are ignored by Git.

## What changed after the coach's feedback?

- **Useful scanning.** A look can happen before or during the incoming pass. Decide whether it is required, whether there is information to read at that instant and what football judgement remains. A subsequent technical mistake does not invalidate a useful look. C4 and C5 make these distinctions explicit.
- **A short, faithful briefing.** B1 checks what a first-time parent coach has to explain, including essential restarts and handovers. Test a shortened explanation against the source. Keep complexity evidence under B1 and report one cause once.
- **Two decisions.** Ten checks cover use on the pitch. Publication adds C3, D1–D3, both variations and applicable formal requirements. A shared verdict can hide disagreement about the cause. The [previous pilot](<../01 Pilot - Blind-Side Gate/03 Review Records/Oliver's Email Feedback on V2.md>) illustrates why reasons matter.
- **Less unnecessary work.** Optional polishing cannot trigger another draft. Severity is provisional. The [general defect taxonomy](<03 Defect Library/Defect Taxonomy.md>) helps find and verify problems without adding score penalties.

## Run the Easy Set separately

The [first comparison](<04 Easy Set Evaluation/README.md>) finished on 21 December 2026. The original protocol and scoring guide retain their pre-collection wording as part of the frozen input record. The AI scoring amendment documents how the 20 reports were graded.

For a separate run, choose an unused name in place of `new-run`. From this folder, prepare the 20 single-message tasks once.

```sh
cd "04 Easy Set Evaluation"
python3 -m unittest -v test_prepare
python3 prepare.py new-run
```

Open `Local runs/new-run/Start here.md` under the chosen name. Use one clean chat per message, with no access to the project, prior conversations, skill, results or answer key. Keep model and settings fixed. Preserve the first response. Only the second block adds the ten coaching criteria. The full reports and session records stay local.

**Scorer materials contain answers.** Use the [coach record](<../02 Self-Check vs Independent Review/03 Review Outputs/Run Log.md#coach-record>), [scoring key](<04 Easy Set Evaluation/Ground Truth.md>) and [calibration examples](<03 Defect Library/Calibration Examples.md>) outside the review environment. The ten original drafts remain in their existing folder.

## From the Easy Set to unseen drills

Repeating the Easy Set checks whether the reviewer reaches the same decisions for the same reasons. The [follow-up studies](<05 Follow-up Studies.md>) also propose testing the full skill in Review Only mode, then freezing the method before reviewing new drill families. The [discussion questions](<04 Easy Set Evaluation/README.md#three-questions-for-discussion>) use familiar examples so the new drafts can stay unseen.

Oliver’s Hard Set contains drafts he rejects. Ask for accepted drafts from the same batch to measure how often the reviewer would reject a usable drill. Compare the coaching verdict and the reason separately. Keep publication checks and later repairs out of that comparison.

## Design sources

The [original rubric](<../01 Pilot - Blind-Side Gate/01 Review Inputs/Football EyeQ Plastic-Cone Drill Review Rubric v0.1.md>) and [pilot workflow](<../Football EyeQ Drill Review and Revision Workflow.md>) remain available for comparison. Oliver's [standards v1.1](<../../02 Research and References/Materials from Oliver/03_Football_EyeQ_Plastic_Drill_Generation_Standards_v1.1.md>) govern drill requirements. His second written feedback confirms the Easy Set judgements (points 1–9 and 18–20) and describes the Hard Set comparison (points 10–17).

The stopping rule, grouped findings and checks for regressions adapt ideas from [the Claude Code team's review process](https://claude.dev/blog/solving-code-review-at-anthropic/). The isolated trials and assessment of both unwanted rejections and missed problems draw on [Anthropic's evaluation guide](https://www.anthropic.com/research/demystifying-evals-for-ai-agents). The football thresholds and experimental choices here remain proposals to test.
