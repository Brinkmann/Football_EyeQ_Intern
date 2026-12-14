# Pilot Run Record · Blind-Side Gate

Save each full review report in this folder. Add each result once its independent review is complete.

| Record | V0 | V1 |
| --- | --- | --- |
| Drill file, review date and Codex model | [Blind-Side Gate V0](<../01 Review Inputs/01_Prompt_and_First_Draft_Blind-Side_Gate.md>). External Codex assessment of the unedited Claude draft, completed on 3 December 2026 using `gpt-6.2-sol` with `ultra` reasoning. [Review chat](thread://01a2398c-e701-7b10-8186-069d8acc9d27?hostId=local) | [Blind-Side Gate V1](<../02 Revised Drafts/Blind-Side Gate V1.md>). Independent Codex review of the revised drill, completed on 3 December 2026 using `gpt-6.2-sol` with `ultra` reasoning. [Review chat](thread://01a239bd-2097-77f1-b775-d405d3e088f5?hostId=local) |
| Rubric, standards and catalogue reference | [Rubric v0.1](<../01 Review Inputs/Football EyeQ Plastic-Cone Drill Review Rubric v0.1.md>), [Standards v1.1](<../01 Review Inputs/03_Football_EyeQ_Plastic_Drill_Generation_Standards_v1.1.md>) and [Scanning Drill Generator Project Instructions](<../01 Review Inputs/02_Scanning_Drill_Generator_Project_Instructions.md>). Full plastic-cone catalogue unavailable. | Same rubric, standards and generator instructions as V0. Full plastic-cone catalogue unavailable. |
| Report with mandatory checks, all 12 scores and evidence | [V0 Review Report](<V0 Review Report.md>). A1 7, A2 8, A3 7, B1 8, B2 7, B3 8, C1 10, C2 7, C3 pending verification, D1 7, D2 8, D3 8. | [V1 Review Report](<V1 Review Report.md>). A1 8, A2 10, A3 8, B1 8, B2 8, B3 10, C1 10, C2 10, C3 pending verification, D1 8, D2 8, D3 8. |
| Overall decision, distinct defect count and pending items | **Revise.** The review identified 15 distinct issues. Rules 13–15 are decisive because a receiver can score without scanning. C3 remains pending until the current plastic-cone catalogue, with drill IDs and execution details, is available to check the closest match. | **Revise.** The review identified five distinct defects. Layout and running instructions fail rules 27–28. The blank `decisionTheme` fails rules 46 and 49. These failures prevent acceptance under rule 61. C3 still requires the full catalogue. |
| Revision and any defects introduced | Original Claude draft used as the baseline for comparison with V1. | The original scoring loophole is fixed (C2 rose from 7 to 10). One new defect remains in step 7. A qualifying gate pass necessarily crosses the boundary and also fits the general ball-out reset wording. [V1 Revision Notes](<V1 Revision Notes.md>) · [V1 Review Report](<V1 Review Report.md>) |
| Oliver's feedback on the specific version and review time | Oliver identified the missing age band and `METADATA` block in the unedited draft. The Codex review found both. Oliver's review time is unrecorded. [Oliver's Pilot Notes](<Oliver's Pilot Notes.md>) | Walk-through of the exact reviewed V1, first question and review time pending. |

## V0 calibration notes

- **Agreement with Oliver.** The review confirmed the missing age band and `METADATA` block. **Additional findings.** A player can score without scanning, an interception or miss has no restart, and the outcome-driven rotation gives the coach no handover after a miss. The V0 report lists all 15 findings. [Oliver's Pilot Notes](<Oliver's Pilot Notes.md>) · [V0 Review Report](<V0 Review Report.md>)
- **Input delivery.** The fresh review chat used the template prompt verbatim and read the four specified local files directly. The pilot guide specifies attaching those files to the chat. The file listing showed the name of Oliver's notes. The review activity contains no read of the notes. [Pilot guide](<../README.md>) · [Review chat](thread://01a2398c-e701-7b10-8186-069d8acc9d27?hostId=local)
- **Report coverage.** The rule 8 result is indeterminate at catalogue level from one drill, although the mandatory table groups it under Pass. The C2 judgement establishes that a guess can score. It leaves the time from gate opening to the first touch and the possibility of following another player's movement untested. The B1 briefing time is an estimate for the clean example. The scoring loophole and other mandatory failures support the V0 decision of **Revise**. [V0 Review Report](<V0 Review Report.md>) · [Rubric v0.1](<../01 Review Inputs/Football EyeQ Plastic-Cone Drill Review Rubric v0.1.md>)

## V1 calibration notes

- The fresh chat opened the four file references supplied in the user message. It used the same prompt, three reference versions, model and reasoning setting as V0. The file reads match the V1 drill and reference copies in this pilot folder. [Review chat](thread://01a239bd-2097-77f1-b775-d405d3e088f5?hostId=local)
- Seven of the 11 numeric scores rose and four were unchanged. A2, B3 and C2 reached 10, alongside C1. The requirement of 9 or 10 in every criterion still applies. The V1 briefing estimate is based on the written instructions and awaits a timed walk-through. [V1 Review Report](<V1 Review Report.md>) · [Rubric v0.1](<../01 Review Inputs/Football EyeQ Plastic-Cone Drill Review Rubric v0.1.md>)

## Open verification

These questions were open after V1. [Oliver’s reply after V2](<Oliver's Email Feedback on V2.md>) clarified the comparison set and the permitted decision themes. The original review results below remain unchanged.

- **C3 catalogue distinction.** Obtain the current plastic-cone project catalogue, including drill IDs and enough detail to compare the closest entry's scanning element, category, decision and resulting action. [Rubric v0.1](<../01 Review Inputs/Football EyeQ Plastic-Cone Drill Review Rubric v0.1.md>)
- **Decision theme (rules 49, 59 and 61).** The receiver chooses which outlet to pass to. The permitted labels are Pass or Dribble, Attack or Hold, and Shoot or Pass. Ask Oliver whether choosing an open passing outlet has an approved label and confirm its exact wording. V1 carries a blank `decisionTheme`, so the metadata acceptance check is open. [Standards v1.1](<../01 Review Inputs/03_Football_EyeQ_Plastic_Drill_Generation_Standards_v1.1.md>)

## Findings across the two reviews

Defect numbers refer to each report's numbered findings. Eleven of the 15 V0 issues were fixed as raised. Three were narrowed and remain open, and the decision-theme issue remains open. The V1 review identifies one additional defect, for five in total. C3 is an external verification item in both reviews. [V0 Review Report](<V0 Review Report.md>) · [V1 Review Report](<V1 Review Report.md>)

| Underlying defect | V0 evidence and criterion | V1 evidence and criterion | Outcome |
| --- | --- | --- | --- |
| Gate selection, trigger and state | 1. Step 2 names no selector, the trigger varies across sections and the gate hold is undefined (B2, C2). | Steps 1 and 4 name the yellow outlet as selector and use the backswing. Steps 4 and 6 specify the gate hold and release ruling (B2, C2). | Fixed. The position to return to after a failure is recorded under the general restart. |
| Points without a scan | 2. Step 6 awards a passing point separately from the pre-touch call (C2). | Steps 5–7 require a witnessed look and correct early call. A receiver who guesses correctly and completes the pass earns zero without the look (C2). | Fixed. C2 rose from 7 to 10. |
| Failure and restart procedure | 3. Steps 4–7 cover a successful return and handover. A miss or interception has no reset (A3, B2). | Steps 5 and 7 distinguish a replayed feed from a counted miss and assign retrieval. V1 defect 3 notes that the general reset relies on the red example when someone else retrieves. Setup also leaves the scoring spot unnamed (A3, B1, B2, D1). | Remains open in narrower form. Name the scoring spot and state where the waiting receiver and opening outlet reset, whoever retrieves. |
| Rotation and tally | 4. Step 7 changes several roles based on the pass and leaves the server swap and scoring set unclear (A1, A3, B2). | Step 8 gives an outcome-independent sequence and step 6 uses a group tally. V1 defect 4 identifies ambiguity between the receivers' assignments at the start of the pair and their physical positions after the second attempt (A1, B2, D1). | Remains open in narrower form. Specify that rotation uses the roles assigned at the start of the pair. |
| Layout and starting positions | 5. Setup leaves the server distance datum and waiting clearance unclear (A2, B1, B2). | Setup gives precise distances and return clearance. V1 defect 1 identifies missing outer-corner names and receiving-box alignment (B1, D1). | Remains open in narrower form. Name the four corners and specify the alignment of the receiving box. |
| Activity of waiting players | 6. Two blockers and the waiting receiver lack an active brief or bounded wait (A1, A2). | Setup and steps 4, 7 and 8 give the waiting receiver and outlets observation, scoring or retrieval duties and rotate the roles after a pair (A2). | Fixed. |
| Through-gate pass and collection | 7. Step 4 requires a pass through the gate while the coaching point places the collector on the near side (B3). | Steps 2, 4 and 6 and the coaching points require a clean whole-ball crossing before collection beyond the line (B3). | Fixed. |
| Age band | 8. Setup omits the age band (A2, D1, D3). | Setup declares Game Training (U15 to U18) and the review accepts the load for that band (A2, D1, D3). | Fixed. |
| Session duration | 9. Setup omits duration including setup (A2, B1, D2, D3). | Setup states 18 minutes including setup, and the metadata agrees (B1, D2, D3). | Fixed as a stated duration. |
| Concrete opening round | 10. Execution moves to general rules without walking a named gate through the first round (B1, D1). | Steps 1–3 give a red-gate example from selection and service to scoring and preparation for the next attempt (B1, D1). | Fixed. The use of this example for general restarts is tracked under the restart defect. |
| Harder variation | 11. The timing of a second look is undefined and the ground feed is described as in flight (B2, D1). | Harder changes the defender's starting point and retains the same single cue (A2, D1). | Fixed. |
| Easier variation | 12. Removing the defender leaves the seventh player and related instructions unresolved (A1, D1). | Easier delays the defender's release and retains the seven roles and rules (A1, D1). | Fixed. |
| Missing metadata block and category | 13. The drill ends without the closing block or a declared category (C1, D2, D3). | The ordered block is present, declares `Environmental trigger` and gives permitted values for its populated fields (C1, D2, D3). | Fixed as a structural omission. The unresolved field is tracked under decision theme. |
| Decision-theme vocabulary | 14. Rule 49 offers no truthful value for the pass-direction decision (D3). | V1 defect 5 confirms the vocabulary gap and the blank `decisionTheme` field (D2, D3). | Remains open. Obtain the exact approved value from Oliver under rules 49 and 59. |
| Game moment | 15. The drill supplies too little football context to support a permitted tag (D3). | The objective frames receiving from deep and playing out beyond the press. The review confirms that this supports `Build-Up` (D2, D3). | Fixed. |
| Qualifying gate crossing versus ball-out reset | V0 has no general ball-out reset condition. Its missing restart is recorded separately (A3). | V1 defect 2. Steps 2 and 6 award a valid crossing point, and step 7 also treats a ball out as a reset trigger (A3, B2, D1). | Introduced in V1. Make a qualifying crossing a scored end to the attempt and apply the ball-out reset to failed attempts. |

## V2 · Third full scoring pass

| Record | V2 |
| --- | --- |
| Draft and repair check | [Blind-Side Gate V2](<../02 Revised Drafts/Blind-Side Gate V2.md>). The author-side walkthrough and V1 comparison are in the [V2 revision notes](<V2 Revision Notes.md>). |
| Review inputs and settings | Completed on 7 December 2026 in a fresh Codex chat using `gpt-6.2-sol` with `ultra` reasoning. The chat read the submitted V2 and the same three references, and used the independent review prompt verbatim. [Review chat](thread://01a24e1c-142d-7181-922a-cd49d187da61?hostId=local) |
| Report and scores | [V2 Review Report](<V2 Review Report.md>). A1 10, A2 9, A3 10, B1 9, B2 10, B3 10, C1 10, C2 10, C3 pending verification, D1 10, D2 8, D3 8. |
| Overall decision and distinct defects | **Revise.** One distinct defect remains. The required rule 49 `decisionTheme` has no permitted value that matches the choice of pass target and is blank. The same omission accounts for D2 and D3 and fails the metadata acceptance check under rules 46, 49 and 61. Rule 59 governs a truthful correction. The review identifies no new defect. |
| External and field evidence | C3 remains pending until the full plastic-cone catalogue is available. Oliver's walk-through was deferred for this trial. The review accepted the setup and briefing estimates on written evidence. Pitch measurements remain outstanding. |

### V1 to V2 repair outcomes

| V1 finding | Outcome in the independent V2 review |
| --- | --- |
| 1. Layout and positions | Resolved. Setup names the four corners, aligns the central receiving box and labels the scoring spot. The review finds the layout sketchable and passes rules 27–28 on written evidence. |
| 2. Qualifying crossing versus ball-out reset | Resolved. Steps 6–7 award one point and end a qualifying attempt when the whole ball crosses. Other exits end without a point. The normal attempt and the no-scan case have clear outcomes. |
| 3. Retrieval and general reset | Resolved. Steps 5 and 7 distinguish an uncounted replay from a counted attempt, assign retrieval and return players to positions for the next feed. The review walked through the defender winning the ball and checked the replay rule. |
| 4. Rotation | Resolved. Step 8 rotates all seven from the roles assigned at the start of the pair, after the second counted attempt. |
| 5. Decision theme | Still open under the unchanged standards. C3 is a separate external check. |

Five of the 11 numerical scores rose, five stayed the same and A2 moved from 10 to 9 with no change requested. All nine numerical criteria outside D2 and D3 now meet the 9–10 threshold. The independent review corroborated the author-side check at the level of the four repairs. The briefing estimate of 41–53 seconds is based on roughly 100–110 words at 125–145 words per minute with positions indicated. The review used textual evidence for timing and did not measure it on the pitch. [V2 revision notes](<V2 Revision Notes.md>) · [V2 review](<V2 Review Report.md>)

## Oliver's follow-up on V2

[Oliver’s email feedback on the pilot report and V2](<Oliver's Email Feedback on V2.md>) preserves his six points and links the five proposed problems to the next evaluation.

Oliver judged that a parent coach could not run V2 as written. He singled out the rules in Execution step 7 and the rotation through seven roles as too much to explain to players in under a minute. The AI reviewer scored B1 at 9 and estimated 41–53 seconds from a shortened spoken example. Oliver's judgement gives a concrete disagreement about what the coach must be able to explain before play. The existing time figure remains a written estimate. [B1 assessment](<V2 Review Report.md#3-criterion-judgements>)

Oliver confirmed both V1 repairs. Rule 28 requires named corners, and treating the same pass as a score and as ball out would cause a dispute. He confirmed the 39 website Plastic Cones drills as the comparison set and confirmed that rule 49 only allows `Pass or Dribble`, `Attack or Hold` and `Shoot or Pass` for `decisionTheme`. V2's pass-target choice still lacks a truthful permitted value under the current design.

At Oliver's request, retain the briefing disagreement as a pilot finding and use new drills for the self-check comparison. [Next evaluation](<../../02 Self-Check vs Independent Review/README.md>)
