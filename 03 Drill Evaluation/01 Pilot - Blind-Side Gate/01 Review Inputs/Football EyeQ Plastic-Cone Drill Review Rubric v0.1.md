# Football EyeQ Plastic-Cone Drill Review Rubric

*Pilot v0.1 · 3 December 2026*

Use this rubric for the initial calibration of plastic-cone scanning drills. It retains criteria A1–D3, the evidence requirements and the trial pass threshold of 9 or 10 for every criterion. Record the rubric, drill and model versions for each pilot run. Calibrate the rubric against Oliver’s independent judgement of the same drill version before locking it for formal testing.

## 1. Acceptance checks

The *Plastic Drill Generation Standards v1.1* take precedence. The generator project instructions give the drill structure, and rules 46–60 specify the closing `METADATA` block. Write the drill in British English, avoid em and en dashes as sentence punctuation, and use one level of numbered steps in the execution section. Keep the hyphens in the official headings. [Standards v1.1](03_Football_EyeQ_Plastic_Drill_Generation_Standards_v1.1.md) · [Generator project instructions](02_Scanning_Drill_Generator_Project_Instructions.md)

| Mandatory check | Evidence to look for |
| --- | --- |
| Scanning definition and count · Rules 1–7 and 61 | The base version has exactly one scanning element in one declared category. Before acting with the ball, the player actively turns their face away from it, reads a cue that carries information and uses that information to shape the next action with the ball. Examples include the direction of the first touch, the target of a pass and the decision to shield the ball. |
| Consequence of scanning · Rules 10–18 and 24 | The text says how scanning affects which actions are valid or how a player scores. Walk through a repetition in which a player skips the scan and check whether it would still count as successful. Where a call verifies the scan, state what the player must call correctly and when. Judge a pass or shot against the state of the cue when the ball is played. For a coach cue, state how the coach varies its timing. |
| Age band, equipment and activity · Rules 19–23, 34, 36–41 and 61 | State the age band in the drill text and check that the design suits it. When the input gives no band, use Game Training and state it in the drill text. Specify equipment available to a grassroots club, a session of 15 to 20 minutes including setup, and how each role participates and rotates. Plastic drills exclude SmartCones, LEDs and EyeQ hardware. |
| Layout and writing · Rules 21, 27–35 and 61, plus the project formatting requirements | The text lets a reader sketch the positions and orientation of the cones, balls, goals and players. A first-time parent coach can set the drill up in five minutes and explain it to players in under 60 seconds. The execution section begins with a concrete round that names the roles and cue, then gives the general rules. Keep the drill text coach-facing. Check the official structure, British English, sentence punctuation and single-level numbering in the execution section. |
| Progression and regression · Rules 25–26 and 62 | Include one harder and one easier version, both preserving the scanning element. When the exercise changes, update any affected space, roles, equipment or rules. If a breach occurs only in a variation, record the base-version result separately. The full drill can be accepted after the variation is corrected. |
| Tags and metadata · Rules 46–61 | The end block is complete. The first seven fields are website filters and use the exact permitted values. The remaining fields are internal. Check any conditions on values, and verify that player numbers, duration and age band agree with the drill. Record any tag that misrepresents the exercise as a defect. |

Use the full v1.1 standards to check every applicable rule. Avoid designs that make several players switch roles as a consequence of the previous action, or change player identities during play (rule 42). During review, record any ambiguity these designs cause in the walkthrough. For each mandatory check, record the rule number, evidence, result and related criterion ID.

### Drill structure and metadata

Check that the headings run from `DRILL NAME` through `OBJECTIVE`, `SETUP`, `SCANNING ELEMENT`, `EXECUTION (BASE VERSION)` and `COACHING POINTS` to `PROGRESSION - HARDER` and `PROGRESSION - EASIER`, in that order. State the age band in the drill text, for example under `SETUP`. [Generator project instructions](02_Scanning_Drill_Generator_Project_Instructions.md)

Check the closing block against the format in rule 60. The blank entries below show the required fields. Rules 47–59 give the permitted values. Record both numbers for `playersMin / playersMax`. Check the conditions on `gameMoment` and assess `playerInvolvement` for each actual working unit. For a fixed-size drill, enter the same player count for the minimum and maximum. [Standards v1.1](03_Football_EyeQ_Plastic_Drill_Generation_Standards_v1.1.md)

```markdown
**METADATA:**
- exerciseType: plastic
- ageGroup:
- decisionTheme:
- playerInvolvement:
- gameMoment:
- difficulty:
- practiceFormat:
- scanningCategory:
- scanningTier:
- scanningPortability:
- durationMinutes:
- playersMin / playersMax:
```

## 2. Criteria A1–D3

| Criterion | Judgement and evidence |
| --- | --- |
| A1 · Player numbers and rotations | Reconcile the total with the numbers in each working unit and role. Walk through the minimum and maximum player counts. For a fixed count, test it once. Identify who fills each role after a normal round and after a rotation, and check whether the variations still accommodate the stated player numbers. |
| A2 · Space, workload and participation | Use the stated dimensions, distances, equipment and player positions to check whether activities can run at the same time. Identify likely crossing runs, congestion and inactivity. Check that the pace, opposition and waiting time suit the age band. |
| A3 · Running a full round | Walk through the start and a normal finish, then simulate the most likely interruption, such as a mistake or a ball going out of play. The text gives the conditions for completing the round, how the next ball comes into play and how players reset their roles. |
| B1 · Whether the coach can start the drill | Sketch the layout and starting positions from the text. Assign each role and explain the start and the success condition using one concrete round. Judge whether the coach can explain it to players in under 60 seconds and record the basis of that estimate. |
| B2 · Whether players can follow the instructions | For each role, describe where the player starts, when they act, what they do and what follows. Compare the scanning element, execution steps and variations. Cite conflicting instructions or decisions the text leaves unspecified. |
| B3 · Whether the coach can observe and correct | Identify who to watch, when to watch and what a correct attempt looks like. Give a short coaching prompt for one likely error. Check that the coaching points agree with the scoring and action requirements. |
| C1 · Scanning element and action with the ball | In one sentence, say who turns their face where, before which action with the ball, what they read and how it changes their action. Compare what the player does under two different cues. A correct call can verify what the player read and when. Identify how the cue shapes the action with the ball. |
| C2 · Whether scanning is necessary | Check the time available between the cue and the action with the ball. Apply the stated success conditions to a repetition in which a player misses the scan, guesses or follows someone else. Check whether the attempt still succeeds and whether the conditions directly require the scan to be timely and accurate. |
| C3 · Distinction within the catalogue | Compare the drill with the closest entry in the available catalogue. Record its ID, the shared mechanism and the difference that changes what a player does in one round. Treat changes limited to player numbers, space, age band or difficulty as variations of the same drill. A separate entry requires a substantive change in the scanning element, scanning category or decision theme. Apply the pending verification rule when the relevant catalogue is unavailable. |
| D1 · Drill structure and variations | Check the official headings, base-version steps, age band in the drill text, writing requirements and the inclusion of one harder and one easier version. List changes to roles, space, equipment and rules in each variation and verify that the related instructions have all been updated. |
| D2 · Field and value compliance | Use rules 46–60 to check the closing `METADATA` field by field for required values, exact spelling, selection rules and conditional restrictions. |
| D3 · Match between tags and the exercise | Link each tag to a role, action or setting in the drill text. Check the scanning category, actual decision, player numbers, duration, age and difficulty. If the permitted values lack an option that reflects the exercise, record the missing option and relevant rule for Oliver to confirm. |

The C3 inclusion rule comes from Oliver’s project email. Use website samples to discuss evidence and where the distinction between entries lies. Check formal inclusion decisions against the plastic-cone project catalogue.

## 3. Scoring and release

| Score or status | Basis for judgement |
| --- | --- |
| 10 | Evidence is complete, clear and consistent. |
| 9 | The text gives enough evidence to use the drill as written. Any suggested changes concern optional wording or layout. |
| 8 | A required detail is missing or inconsistent, so a coach or player would need clarification. |
| 6–7 | Part of the role allocation, rules or order of play needs rewriting. |
| 1–5 | The core objective or sequence cannot be carried out as written, or the instructions present a clear risk. |
| Pending verification | The current text shows no substantive defect for this criterion, but a decision requires external material that is unavailable. If the text does have a defect, score it 8 or below as appropriate and record any external verification needed. |

- **Pass** requires 9 or 10 on every criterion A1–D3, a pass on every mandatory check and resolution of all pending items. Select **Revise** if any criterion scores 8 or below or any mandatory acceptance check fails. When only external verification is outstanding, record **Pending verification** and keep the drill as a pilot draft.
- For each criterion, record the version, ID, score or status, location and evidence in the text, affected role or action, and required changes. For a contradiction, cite both pieces of evidence. For an omission, say where the detail is missing and who would have to decide. A defect may affect several criteria. Count it once in the defect total.
- Rerun the mandatory checks after each revision. Reassess all 12 criteria in a fresh chat with the current drill and fixed references. The pilot allows up to three full scoring passes. If two human reviews reject the drill for comprehensibility, apply rule 45. [Standards v1.1](03_Football_EyeQ_Plastic_Drill_Generation_Standards_v1.1.md)
