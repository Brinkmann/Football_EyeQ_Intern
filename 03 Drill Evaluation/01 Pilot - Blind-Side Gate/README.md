# Blind-Side Gate · First Pilot

**Three written reviews completed, 3–7 December 2026.** Oliver asked us to keep V2 as reviewed and use fresh drills for the self-check comparison. The instructions below document the pilot procedure.

[Oliver’s email feedback on V2](<03 Review Records/Oliver's Email Feedback on V2.md>) · [Pilot run record](<03 Review Records/Pilot Run Record.md>) · [Next evaluation](<../02 Self-Check vs Independent Review/README.md>)

Use this pilot to see whether the review identifies specific defects, whether revision resolves them and whether it introduces new ones. **V0** is the original Claude draft. **V1** is the same drill revised after the V0 review. **V2** tests a repair check before the third independent review. Use these drafts for calibration and reserve a separate set of drills for the formal comparison of review procedures.

## 1. Review V0

Open a fresh Codex chat. Attach the four files below, then copy and paste the [Independent Review Prompt](<01 Review Inputs/Independent Review Prompt.md>) into the chat. These four files and the pasted prompt are the full input for this review.

1. [Blind-Side Gate V0 and original generation prompt](<01 Review Inputs/01_Prompt_and_First_Draft_Blind-Side_Gate.md>)
2. [Plastic-Cone Drill Review Rubric v0.1](<01 Review Inputs/Football EyeQ Plastic-Cone Drill Review Rubric v0.1.md>)
3. [Plastic Drill Generation Standards v1.1](<01 Review Inputs/03_Football_EyeQ_Plastic_Drill_Generation_Standards_v1.1.md>)
4. [Scanning Drill Generator Project Instructions](<01 Review Inputs/02_Scanning_Drill_Generator_Project_Instructions.md>)

```mermaid
flowchart TD
    A["Fresh review chat 1<br/>V0, three references and the review prompt"]
    B["Review V0<br/>Check the mandatory rules and score all 12 criteria"]
    C["Save the V0 review report<br/>Fill in the V0 column of the Pilot Run Record"]
    A --> B --> C
```

Save the report as `03 Review Records/V0 Review Report.md` and fill in the V0 column of the [Pilot Run Record](<03 Review Records/Pilot Run Record.md>). Record the review as an external assessment of a Claude draft by Codex. Use the same reference set in each review. Where C3 requires the full plastic-cone catalogue, record it as pending verification.

## 2. Revise the drill and review V1

```mermaid
flowchart TD
    A["Revision<br/>V0 draft, saved V0 review report and Oliver's notes"]
    B["Save the revised drill<br/>Blind-Side Gate V1"]
    C["Fresh review chat 2<br/>V1, the same three references and the same review prompt"]
    D["Save the V1 review report<br/>Compare both reports in the Pilot Run Record"]
    E["Ask Oliver to walk through the selected V1<br/>Record his feedback and review time"]
    A --> B --> C --> D --> E
```

1. After saving the V0 report, compare its findings with [Oliver's Pilot Notes](<03 Review Records/Oliver's Pilot Notes.md>). Record the issues the review found, any additional findings and questions that need confirmation.
2. Revise the drill using the saved V0 report and the official structure. Save it as `02 Revised Drafts/Blind-Side Gate V1.md`. Use the official `METADATA` format and support each tag with evidence from the drill. If the permitted vocabulary cannot describe the actual decision, record the question and rule reference in the [Pilot Run Record](<03 Review Records/Pilot Run Record.md>). Store revision notes with the review records.
3. Open a second fresh Codex chat with the same model. Attach V1 in place of V0, along with the same rubric, standards and generator instructions. Paste the same [Independent Review Prompt](<01 Review Inputs/Independent Review Prompt.md>). Those files and the pasted prompt are the full input for this review.
4. Save the new report as `03 Review Records/V1 Review Report.md`. Fill in the V1 column of the [Pilot Run Record](<03 Review Records/Pilot Run Record.md>) and compare the reports. Record fixed, remaining and newly introduced defects, plus any pending verification.
5. Give Oliver the exact selected V1 drill. Ask him to walk through one round before reading the AI judgements, identify the first point where he needs to ask a question and confirm any open catalogue issues. Record the version, his feedback and his review time.

## 3. Verify the repairs and independently review V2

1. Use the [V1 review report](<03 Review Records/V1 Review Report.md>) to revise the four findings about layout and play. Save the result as [Blind-Side Gate V2](<02 Revised Drafts/Blind-Side Gate V2.md>).
2. Before opening the review chat, run the repair scenarios on V1 and the final V2. Record the expected outcome, the outcome under each draft and the relevant steps in the [V2 revision notes](<03 Review Records/V2 Revision Notes.md>). Include the original no-scan case to check that the scoring repair still holds. Resolve any remaining drafting ambiguity and recheck affected scenarios before submitting the draft.
3. Open a fresh Codex chat for the third full scoring pass. Use `gpt-6.2-sol` with `ultra` reasoning as in the earlier rounds, and record any difference in the settings. Attach only V2 and the three references listed in section 1: the rubric v0.1, standards v1.1 and generator instructions. Paste the code block from the [Independent Review Prompt](<01 Review Inputs/Independent Review Prompt.md>) verbatim. This keeps the review independent of the earlier reports and repair checks.
4. Save the resulting report as `03 Review Records/V2 Review Report.md`. Add its scores and decision to the V2 entry in the [Pilot Run Record](<03 Review Records/Pilot Run Record.md>) and compare the findings with the V1 report and repair checks. Record any unresolved policy and catalogue items. The review still applies the existing acceptance rules. Oliver's walk-through and the catalogue comparison are deferred for this repair trial.
