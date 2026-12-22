# Football EyeQ · Can AI Check Its Own Work?

The current project develops an AI method for checking a football scanning drill. The reviewer judges whether a coach can run it, identifies the cause of each problem and suggests the simplest effective repair. A separate decision covers publication requirements.

**[Easy Set results and discussion](<03 Drill Evaluation/03 AI Review Skill/04 Easy Set Evaluation/README.md>)** · [AI Review Skill](<03 Drill Evaluation/03 AI Review Skill/README.md>) · [Rubric v0.2](<03 Drill Evaluation/03 AI Review Skill/01 Review Standards/Drill Review Rubric v0.2.md>)

## Project progress

### Easy Set pilot completed · 21 December 2026

Across 20 first reviews of the same ten drills, the AI fully explained **5/10 known problems without the coaching criteria and 8/10 with them**. Agreement with Oliver on whether to use the whole drill fell from **10/10 to 8/10**. The three gains came in drills both reviews rejected. The two changed verdicts concerned different drills.

All ten drills were for U11–U14. The pilot tested the ten coaching criteria in isolation. The [full reviewer](<03 Drill Evaluation/03 AI Review Skill/02 Review Skill/football-eyeq-review/SKILL.md>) also includes severity and decision rules. Read the [case analysis and three open questions](<03 Drill Evaluation/03 AI Review Skill/04 Easy Set Evaluation/README.md>) or check the [paired results and AI scoring](<03 Drill Evaluation/03 AI Review Skill/04 Easy Set Evaluation/Results/pilot-01.md>).

### Proposed next test · Unseen generator drafts

The [follow-up plan](<03 Drill Evaluation/03 AI Review Skill/05 Follow-up Studies.md>) uses the Easy Set to refine the reviewer before testing a fixed version on Oliver’s Hard Set of rejected drafts and a selection of drafts he accepts. We will compare decisions and reasons separately, looking for ways players can bypass a scan and rules that a parent coach would struggle to explain.

### Blind-Side Gate pilot

Three independent written reviews of the same drill found **15 distinct issues in V0, 5 in V1 and 1 in V2**. V2 still received **Revise** because no permitted `decisionTheme` tag described the choice of pass target. The catalogue comparison (C3) remained open.

Using a shortened script, the AI estimated that the opening briefing would take 41–53 seconds. Oliver judged that a parent coach could not explain the restart rules and seven-player rotation in under a minute. The briefing has yet to be timed on the pitch.

[Pilot report](<03 Drill Evaluation/Blind-Side Gate Pilot Report.md>) · [Review records and coach feedback](<03 Drill Evaluation/01 Pilot - Blind-Side Gate/03 Review Records/Pilot Run Record.md>)

### Earlier self-check design and original drills

The [earlier protocol](<03 Drill Evaluation/02 Self-Check vs Independent Review/Test Protocol.md>) compares a generator's self-check with an independent review. Its [original drills](<03 Drill Evaluation/02 Self-Check vs Independent Review/01 Draft Drills>) supply the current Easy Set. The [coach record](<03 Drill Evaluation/02 Self-Check vs Independent Review/03 Review Outputs/Run Log.md#coach-record>) and [coach pack](<03 Drill Evaluation/02 Self-Check vs Independent Review/02 Coach Review/Oliver Review Pack.md>) contain answers for the evaluator.

## Repository guide

| Folder | Contents |
| --- | --- |
| [01 Project Overview](<01 Project Overview>) | Project proposal and research goals |
| [02 Research and References](<02 Research and References>) | Literature, generation standards, previous reports and the [drill catalogue](<02 Research and References/Website Drill Catalogue/README.md>) |
| [03 Drill Evaluation](<03 Drill Evaluation>) | Research questions, test plans, drill versions, reviews and progress records |
| [04 Meetings and Journal](<04 Meetings and Journal>) | Meeting notes and project journal |
