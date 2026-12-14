# Football EyeQ · Can AI Check Its Own Work?

Can an AI that writes a football scanning drill spot the problems that would stop a coach from running it? For example, could a player score without ever looking over their shoulder?

This project compares the generator’s first self-check with an independent review of the same draft. A separate blind test measures whether reviewers can detect specific problems confirmed by a coach.

**[Current evaluation](<03 Drill Evaluation/02 Self-Check vs Independent Review/README.md>)** · [Coach review](<03 Drill Evaluation/02 Self-Check vs Independent Review/02 Coach Review/Oliver Review Pack.md>) · [Run log](<03 Drill Evaluation/02 Self-Check vs Independent Review/03 Review Outputs/Run Log.md>)

## Project progress

### Blind-Side Gate pilot

Three independent written reviews of the same drill found **15 distinct issues in V0, 5 in V1 and 1 in V2**. V2 still received **Revise** because no permitted `decisionTheme` tag described the choice of pass target. The catalogue comparison (C3) remained open.

Using a shortened script, the AI estimated that the opening briefing would take 41–53 seconds. Oliver judged that a parent coach could not explain the restart rules and seven-player rotation in under a minute. The briefing has yet to be timed on the pitch.

[Pilot report](<03 Drill Evaluation/Blind-Side Gate Pilot Report.md>) · [Review records and coach feedback](<03 Drill Evaluation/01 Pilot - Blind-Side Gate/03 Review Records/Pilot Run Record.md>)

### Self-check vs independent review

**14 December 2026** · Ten candidate drills await coach review. The test versions have yet to be finalised. No formal results have been recorded.

| Test | Design | What we measure |
| --- | --- | --- |
| Self-check comparison | Ask the generator to review its draft in the original chat. Give an independent reviewer the same unedited draft and review prompt in a fresh chat. | Compare the first reports to see which problems each reviewer finds, misses or flags incorrectly. |
| Blind test | Use three base drills, five variants with one intended fault each and two variants with multiple intended faults. | Count how often reviewers detect each coach-confirmed issue, both alone and in combination. |

For each blind review, supply only the assigned drill, the shared prompt and the permitted references. Keep coach feedback, related drafts and other reports out of the reviewer’s workspace.

[Test protocol](<03 Drill Evaluation/02 Self-Check vs Independent Review/Test Protocol.md>) · [Review prompt](<03 Drill Evaluation/02 Self-Check vs Independent Review/Review Prompt.md>) · [Review and revision workflow](<03 Drill Evaluation/Football EyeQ Drill Review and Revision Workflow.md>)

## Repository guide

| Folder | Contents |
| --- | --- |
| [01 Project Overview](<01 Project Overview>) | Project proposal and research goals |
| [02 Research and References](<02 Research and References>) | Literature, generation standards, previous reports and the [drill catalogue](<02 Research and References/Website Drill Catalogue/README.md>) |
| [03 Drill Evaluation](<03 Drill Evaluation>) | Research questions, test plans, drill versions, reviews and progress records |
| [04 Meetings and Journal](<04 Meetings and Journal>) | Meeting notes and project journal |
