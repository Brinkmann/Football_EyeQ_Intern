# Football EyeQ Drill Review and Revision Workflow

*Discussion draft · 25 November 2026*

The aim is to reduce the number of scanning drills Oliver has to review line by line. Use the six supplied drills as the working model for the coach-facing output. For each draft, check the format and tags, walk through a round on the pitch, and verify that the coach and players can follow the instructions. Then check whether the scanning task serves its stated goal and how it differs from the closest existing drill. [Supplied drill samples](<../02 Research and References/Website Drill Samples>)

## Workflow at a glance

```mermaid
%%{init: {"flowchart": {"nodeSpacing": 28, "rankSpacing": 23, "padding": 7, "wrappingWidth": 210}}}%%
flowchart TB
    A(["Draft"]):::start --> P["Check format and tags<br/>Fix errors, then recheck"]
    P --> B["Review and revise<br/>3 questions at a time"]
    B --> V["Verify repairs<br/>Replay affected scenarios"]
    V -->|Edits needed| R["Fix affected sections"]
    R --> V
    V -->|Ready for review| C["Recheck rules and layout<br/>Score all 12 in a fresh chat"]
    C -->|Pass| J["Release drill<br/>Save review record"]
    C -->|Pending only| I["Keep as trial draft<br/>Get missing reference"]
    C -->|Failure · limit reached| G["Targeted human review"]
    C -->|Failure · retry available| F["Revise<br/>Invalidate old scores"]
    F -.-> V
    I -.->|Reference supplied · new run| C

    classDef start fill:#164e63,stroke:#164e63,color:#fff,stroke-width:2px,font-weight:bold
```

**Pass rule.** Each of the 12 criteria must score **9 or 10**, all mandatory checks must pass, and any pending checks must be resolved. A score of **8 or below** or a failed mandatory check takes the failure route, even if other checks are pending. When all known checks pass and an external reference is still needed, keep the current version as a trial draft. Any edit to a scored draft requires a full reassessment with the same model.

## 1. Initial format and tag check

Check the pilot sections and six tag fields before the grouped review. Fix known format errors and recheck. Record unresolved catalogue requirements as pending and continue the trial review using the working template. Replace the pilot requirements with the official template and tag dictionary once available.

Use a **script** for reliably structured fields where possible. Check names, required values, allowed tags and the number of selections per field against confirmed rules. For free text, use the **same AI model** to locate those fields and flag ambiguities. **D2** checks compliance with the tag dictionary. **D3** checks whether the chosen values describe the actual drill.

Use the English section names and order below for the pilot. The samples place the drill details under `Description` and repeat the title under `Drill Overview`. Follow the export template for those display labels. [Supplied drill samples](<../02 Research and References/Website Drill Samples>)

| Section | What the draft should specify |
| --- | --- |
| ID, title and six tag fields | Identify the drill and show its catalogue metadata at the top. |
| Overview | Summarise who does what, the main cue and the purpose of the drill in one short paragraph. |
| Objective & Scanning Emphasis | Say who looks, when they look, what they pick up and how they show or use that information. |
| Setup & Equipment | Give the space, player count or range, group sizes, roles, starting positions and equipment quantities needed to set up. |
| Cue Rules | State what each relevant cue means and what the player does. Cover cases such as no matching target if they can interrupt the drill. |
| How to Play (Step-by-Step) | Walk through the start and a full round. State the completion, restart, rotation or stopping rules that matter for this drill. |
| Coaching Points | Give the coach observable actions, their timing and a practical prompt for common errors. |
| Progressions and Variations | State what gets easier or harder and update any affected roles, numbers, equipment or rules. Recheck affected tags if a variation is to be catalogued separately. |

**Working tag fields.** The six samples use **Age group**, **Difficulty**, **Decision Theme**, **Player Involvement**, **Game Moment** and **Practice Format**. Values in the samples are provisional examples. A cue can come from equipment such as a SmartCone or from teammates, opponents or open space, as specified by the drill.

**Check the release layout.** Check any rendered draft for legibility in precheck. When PDF is the release format, render the current version and check it before release. Verify that the overview and the next heading are separate and that the coaching points and variations are fully visible. Let the content flow to a second page if needed.

## 2. Review checklist

Use **the same model version** to draft, revise and review. Fix the rubric and applicable references for the run. Review groups A–D in order. Give the reviewer the full current draft and three questions per group. Locate each issue and revise the affected sections together before moving to the next group. On every full scoring pass, start a fresh chat with only the current draft, the fixed rubric, the applicable rules and reference material. Complete all 12 judgements on that version before making edits.

| Check | Review question |
| --- | --- |
| **A1 · On-pitch feasibility** | Do player numbers, roles, groups and rotations add up? For a stated range, walk through the minimum and maximum and show who fills each essential role after rotation. |
| **A2** | Do the space, equipment, tempo and waiting time suit the target players? Check whether players have room to move and whether the layout handles likely congestion or crossing paths. |
| **A3** | Walk through the start, a normal round and a likely interruption for this drill. Can players continue, change role or finish as intended? In a continuous warm-up, returning to space can be the normal way to continue. |
| **B1 · Coach and player clarity** | From the current write-up, can a coach place the equipment, assign roles and talk through the first round? Is any success or stopping condition needed to coach that round clear? |
| **B2** | For each active role, can a player say where to start, when to act and what to do after each relevant cue? Check the Overview, Cue Rules and steps together. |
| **B3** | Can the coach say who to watch, when to watch and what a correct attempt looks like? Is there a short correction the coach can give for a likely error? |
| **C1 · Scanning and distinctiveness** | Does the drill say when to look, what to look for and how the player shows or uses the information? A habit drill can use an observable response such as calling a number before the first touch. If the aim is to choose an action, check how different cues change the choice. |
| **C2** | Do players have a practical window to see the cue and respond? Could they reliably meet the stated success condition by guessing, copying or following a pattern without scanning? |
| **C3** | Identify the closest match in the catalogue and current batch. Which change in scan timing, cues, available choices or opposition changes what players actually do in one round? |
| **D1 · Format and tags** | Are the required English sections present and are base and variation rules clear? Do any variations change roles, equipment or rules that must be updated together? |
| **D2** | Do the six tag fields follow the confirmed catalogue vocabulary and selection rules? Record missing dictionary rules as pending. |
| **D3** | Which details in the drill support each tag? Use the catalogue definitions for terms such as player involvement and difficulty. |

**Compare what players actually do.** Drills 002 and 004 both ask players to dribble towards a changing target. In 002, each player looks for a perimeter cone matching their bib and turns back into space. In the steps for 004, everyone looks for the single lit, unguarded gate while keepers reposition. Record the closest drill ID, the shared pattern and how the change affects a player in one round. Use the supplied samples and the current batch for trial comparisons. Use the project catalogue and its inclusion rule for final decisions. Recheck the whole batch for near-duplicates before submission. [Drill 002](<../02 Research and References/Website Drill Samples/002 - Dribbling Through Chaos.pdf>) · [Drill 004](<../02 Research and References/Website Drill Samples/004 - Dribbling with a Changing Target.pdf>)

## 3. Scoring and release

| Result per criterion | Scoring guide |
| --- | --- |
| **10** | The draft gives clear, complete and consistent evidence for this criterion. |
| **9** | The draft gives enough evidence to use it as written for this criterion. Any suggested edits are optional wording or formatting changes. |
| **8** | A required detail is missing or conflicting. The coach or a player would need clarification before this part of the drill can be used. |
| **6–7** | An omission or contradiction requires reworking part of the roles, rules or sequence. |
| **1–5** | The core objective or sequence cannot be carried out as written, or following it presents a clear risk. |
| **Pending verification** | Leave the criterion unscored when a required external reference is missing and there is no confirmed failure on that criterion. If the draft itself has a substantive defect, score it **8 or below** and record any missing external reference separately. |

- **Run rule checks.** Repeat the mandatory checks on the current version, including the release layout when applicable. Use the results as evidence for D1 and D2. Use code for player totals and exact duplicates where the data permits. Use the rubric to judge feasibility, clarity, tag fit and near-duplicates.
- **Record the evidence.** For each criterion, record the version, criterion ID, score or pending status, section and evidence, and any necessary edit. For a contradiction, cite both instructions. For an omission, name the section and the decision the coach or player would have to make. If one problem affects several scores, record its effect on each criterion and count the underlying defect once in pilot results.
- **Verify repairs before independent review.** The author updates affected sections together. A player count change can affect roles, rotations, equipment and tags. Walk through the repaired scenario and any dependent cases. In the revision record, note each scenario, the expected outcome, the actual outcome under the revised wording and the supporting section or step. Fix failures the author can address and repeat the affected checks in the same editing loop. Record unresolved policy decisions or missing external evidence separately and apply the current rubric to them.
- **Reassess every revision.** Use the verified draft for the mandatory recheck and all 12 judgements in a fresh chat with the fixed references. Retain past records for the pilot and use only the current version’s results for release.
- **Apply the pilot limit.** Count up to **three full scoring passes per run**, including the first. If a failure remains at the limit, send the reviewer the failed criterion, its evidence and the latest draft. For a pending-only draft, record the missing reference. Once it is available, start a new run with the updated references and reassess all 12 criteria on the current draft.
- **Save the review record.** Retain the final drill and its six tags. Keep versioned scores, evidence, rule-check results and closest drill IDs in the review record. Sample auto-approved drills during the pilot to measure missed defects and review time.

### Pilot scoring anchors from the supplied drills

Use these 8 and 9 candidates to test a specific check in an otherwise coherent trial version. Judge each criterion on all its evidence and apply all 12 criteria to any release decision.

| Check | Candidate 8 · Revise | Candidate 9 · Usable as written |
| --- | --- | --- |
| **B2 · Drill 005** | The Overview requires a same-colour partner. The steps say to pass to an available runner when all cones flash and then swap roles. A player would have to ask which partner rule applies. | The Overview, Cue Rules and steps agree. When all cones flash, the dribbler passes to an available runner. The receiver becomes the dribbler and the passer becomes the runner. Between flashes, they continue in their current roles. |
| **A1 · Drill 004** | The drill says 8–12 players, five keepers and a role change after two minutes. It leaves the next keeper group unspecified. With eight players, only three dribblers are available to switch into five keeper roles. | Number the players and take five at a time from that order, starting with players 1–5 and wrapping back to 1 when needed. Advance to the next five every two minutes. Everyone else dribbles. Over three rounds, each player does both roles at every supported count. |

The 005 anchor tests agreement on the cue and role instructions. Check group sizes and competing claims on the same runner separately on the full draft. The 004 anchor tests role rotation in the base drill. Any variation that lights two gates needs its own keeper arrangement. [Drill 005](<../02 Research and References/Website Drill Samples/005 - Warm-Up Ball Control & Awareness Exchange.pdf>) · [Drill 004](<../02 Research and References/Website Drill Samples/004 - Dribbling with a Changing Target.pdf>)

**Use the stated scanning goal · Drill 006.** The Overview asks players to choose a target by colour. Cue Rules say to call out the number on the cone behind them before the first touch. The steps always send the ball to the next station. For **B2**, this is a substantive contradiction. If the goal is a shoulder-check habit, align the Overview with the report-and-pass sequence and make a correct report before the first touch observable. If the goal is target selection, state how each cue changes the next pass and update the steps. Rescore **A1–D3** after the edit. [Drill 006](<../02 Research and References/Website Drill Samples/006 - Follow the Ball – Shoulder Check Passing Pattern.pdf>)

## 4. Pilot evaluation

1. **Build project examples and set aside test drafts.** Start with the supplied drills. Ask Oliver to confirm an acceptable version, a paired version that changes one substantive rule and an equivalent rewording. For example, leave 005’s main steps intact and change just its Overview to require a same-colour partner. Have Oliver and the AI assess the same versions independently, then discuss which evidence determined pass or revise. Record expected findings and hide them from the AI review. Before formal testing, record the rubric, model version, prompts and references. Keep each original and all its variants together so material used for calibration stays out of the test set.
2. **Compare review procedures with one model.** Log initial rule-check findings before fixing them, including any planted flaws caught there. Use the same prechecked drafts for three content-review approaches. Compare self-check without the rubric, all 12 questions before revision, and revision after each group of three. Give both rubric-based approaches the same reference material and reassessment limit. Assess final drafts from all three approaches with the same fresh-chat procedure. Record model calls, elapsed time and changes made.
3. **Measure detection, release quality and human effort.** At each stage, record the number of known defects found out of those present at entry and the share of acceptable drafts incorrectly flagged. Sample final drafts across release outcomes, including AI-approved drafts from each approach. Shuffle the sample and ask Oliver to judge those exact versions before seeing the AI's decisions. Report criterion-level agreement and false approval as the share of checked AI-approved drafts with at least one Oliver-confirmed release-blocking defect. Track defects introduced by revisions, referrals and total human review time, including sampling. Compare that effort with the current practice of reading every drill.
4. **Tune the stopping rule.** Track what each of the first three full passes finds and fixes. Use the results to decide whether groups of three save time and when to refer unresolved issues. Build the tested workflow into the generator’s project instructions. The catalogue target is **100 reviewed, tagged and meaningfully distinct drills**. For other drill types, adapt the domain-specific questions and tag rules to their own samples.

## References

- Project samples for the pilot template and scoring anchors. [Supplied drill samples](<../02 Research and References/Website Drill Samples>)
- Reading notes on evidence-based checks, scoring examples and testing with single changes. [Rubric reference cases and calibration notes](<./Football EyeQ %E8%AF%84%E5%88%86%E6%A0%87%E5%87%86%E5%8F%82%E8%80%83%E6%A1%88%E4%BE%8B%E4%B8%8E%E6%A0%A1%E5%87%86%E7%AC%94%E8%AE%B0.md>)
- Previous meeting material on scanning criteria and evaluation measures. [Week 1 meeting notes](<../04 Meetings and Journal/Weekly Meetings/Week1Meeting.md>)
- Oliver's follow-up on how the review should work and how many rounds might be needed. [Meeting follow-up](thread://01a1e5f0-21d9-7342-988a-cc5630b137b6?hostId=local)
- The project brief on the catalogue template, tags, expert evaluation and the 100-drill target. [Project brief](<../01 Project Overview/Football EyeQ Can AI Check Its Own Work - Trustworthy Self-Assessment of AI-Generated Content.docx>)
