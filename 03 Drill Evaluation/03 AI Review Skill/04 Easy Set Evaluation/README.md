# Easy Set pilot · What did the coaching criteria change?

**21 December 2026 · Results and discussion · First reviews of ten written drills**

With the coaching criteria, the AI fully explained **8 of 10 known problems**, up from **5**. It proposed plausible repairs for **7 problems**, up from **4**. It did both for the same problem in **6 cases**, up from **2**. Yet its decision on whether a coach could use each drill unchanged agreed with Oliver on **8 of 10 drills**, down from **10**.

**The gains and the errors came from different drills.** Both sets of reports accepted three drills and rejected seven. With the criteria, the reviewer rejected a usable drill (PC-101) and accepted one that Oliver judged too hard to explain (PC-107). Those two decisions account for the entire drop in agreement.

[Paired results and scoring checks](<Results/pilot-01.md>) · [Oliver’s judgements](<../../02 Self-Check vs Independent Review/03 Review Outputs/Run Log.md#coach-record>) · [Coaching criteria](<../01 Review Standards/Drill Review Rubric v0.2.md#coaching-criteria>)

## What the comparison tested

GPT-6.2 High reviewed each drill once per condition, producing 20 first reports. Both conditions used the [same request](<Common Prompt.md>) to decide whether a coach could use the drill as written and suggest the smallest correction for each required change. Only the second condition added the ten coaching criteria from rubric v0.2. Neither included the [separate severity and decision rules](<../01 Review Standards/Severity and Decision Rules.md>), the publication checks or the full review and revision workflow.

Oliver confirmed three usable drills and ten problems across seven variations. A **Full** detection means the report located the problem, explained how it arises and described the consequence. A report could do all three and still call the issue optional. A **Plausible** repair looked workable on paper. The verdict counted once per drill, regardless of the reason given.

## Where the criteria helped

The reviewer rejected PC-108, PC-109 and PC-110 in both conditions. The criteria helped explain three more problems in those drills, leaving the verdicts unchanged.

| Problem | Without criteria | With criteria |
| --- | --- | --- |
| [PC-108](<../../02 Self-Check vs Independent Review/01 Draft Drills/PC-108.md>) · Reading the defender | The striker may run out of time. | Before the defender moves, the striker sees the same starting position whichever route the defender will cover. The striker can only guess. |
| [PC-109b](<../../02 Self-Check vs Independent Review/01 Draft Drills/PC-109.md>) · Waiting | Eight players wait while four play. | Each group plays four rounds. A group then waits eight rounds for its next turn. |
| [PC-110b](<../../02 Self-Check vs Independent Review/01 Draft Drills/PC-110.md>) · Explaining rotations | The report missed the handover problem. | The report traced how the result changes the rotation, linked it to the briefing burden and proposed one direction of rotation. |

Why did four more problems receive both a full explanation and a plausible repair? The three above qualified, and [PC-104](<../../02 Self-Check vs Independent Review/01 Draft Drills/PC-104.md>) gained a repair. Both reports described the lost practice time. Only the second suggested using the three existing areas simultaneously.

## What the verdicts conceal

Does the difficulty lie in the criteria or in how the AI applied them? The original reports suggest inconsistent application in A3, a gap between the wording of C5 and the intended football decision, and a combination of both in B1. These are working explanations.

### A3 · When does a missing instruction stop play?

In [PC-101](<../../02 Self-Check vs Independent Review/01 Draft Drills/PC-101.md>), a striker mishits a pass. The ball stops inside the area, untouched by the defender. Both reports raised this exact situation.

| First review | What the reviewer wrote | Verdict |
| --- | --- | --- |
| Without criteria | “the existing rules allow play to continue” | Accept |
| With criteria | “The coach must decide whether the striker or runner can recover the ball and continue, or whether the round has finished without a point.” | Reject |

None of the listed conditions for ending the round had occurred. The runner could still chase the ball. The second report gave no evidence that continuing was impossible or that two rules conflicted. Its only required change was to specify what happened next.

**The same wording produced different rulings.** PC-108 has identical instructions for ending and restarting a round in steps 3–4. There, the review without criteria required a rule for the mishit pass. The review with criteria passed A3 without discussing that pass. This points to inconsistent application. A3 allows ordinary play to resume in a “continuous practice”, leaving room for interpretation when a drill is organised in rounds.

### B1 · Can a first-time coach explain the restart?

In [PC-107](<../../02 Self-Check vs Independent Review/01 Draft Drills/PC-107.md>), the striker must cross the line before shooting, while the runner must receive the pass before crossing it. A defender who gains control can score by passing back to the feeder, and the attackers can intercept. Oliver judged these rules together too much for a one-minute briefing.

**Without criteria**, the AI rejected the drill. Its first objection was “The defender can be bypassed without the striker acting on the scan.” It also questioned counterattack rules and ball retrieval. It agreed with Oliver’s verdict while missing his reason.

**With criteria**, the AI included the line and counterattack in a short script and accepted the drill. Both reports scored Miss for the briefing problem.

The second report said “Unreachable feeds are replayed” and later “Rotate as shown”. Its analysis recognised that an unreachable feed keeps everyone in the same role. The spoken instructions left that exception implicit. The report allowed for demonstration but did not show whether a listener could explain when to replay and when to rotate.

B1 already asks whether a listener can retell the sequence in complex or borderline cases. It leaves the speaking pace to the reviewer. The PC-107 report estimated **49–56 seconds** for roughly 140 words at 150–170 words per minute. At the pace assumed for PC-110 (130–150 words per minute), the same 140 words would take **56–65 seconds**. Neither estimate measures comprehension or actual delivery. [Blind-Side Gate V2](<../../01 Pilot - Blind-Side Gate/03 Review Records/Oliver's Email Feedback on V2.md#what-the-feedback-means-for-the-pilot>) showed a similar disagreement.

### C5 · Who decides whether to attack or keep possession?

In [PC-103](<../../02 Self-Check vs Independent Review/01 Draft Drills/PC-103.md>) and PC-110c, red requires a forward carry and blue a return pass. All four reports described the lost choice. All four rejected the drills on other grounds and offered no repair for this restriction.

The PC-103 review with criteria said “meaningful football decisions remain within each branch”. C5 explicitly mentions route, timing, target and action. The reviewer could therefore credit the choice of dribbling route or pass angle even when the colour had already decided **whether to attack or keep possession**. This suggests a gap between the wording and the particular tactical choice Oliver wanted to preserve. The prompt asked for repairs only where the reviewer considered a change necessary.

Consider a blue bib and an open route forward. Can the receiver attack and score? In PC-103 and PC-110 the answer is no. In the accepted [PC-105](<../../02 Self-Check vs Independent Review/01 Draft Drills/PC-105.md>), blue limits where the defender can press. The receiver can still score either way.

## Three questions for discussion

1. **A3 · Required change or optional clarification?** In PC-101, no rule ends the round after a misplaced pass stops inside the area. In [Blind-Side Gate V1](<../../01 Pilot - Blind-Side Gate/03 Review Records/Oliver's Email Feedback on V2.md#olivers-email>), a clean pass through a boundary gate triggered both the scoring and ball-out rules. When can a coach let ordinary play continue, and when would they have to invent a rule?
2. **B1 · What must players understand before the first round?** Oliver accepted PC-101. If PC-107 kept the line rule but dropped the counterattack, could a first-time parent coach explain it in under a minute? What must the coach say or demonstrate for players to know when to continue, replay or rotate? What can wait until the first stoppage?
3. **C5 · Which decision must stay with the player?** With a blue bib and space ahead, PC-105 lets the receiver attack and score. PC-103 rules it out. If the aim is to choose whether to attack or keep possession, does losing that choice always require a change? How would a different learning objective or age band affect the judgement?

## Working conclusion

**The criteria look useful for diagnosis.** With them, the reviewer explained more known problems and proposed more plausible repairs, yet agreed with Oliver on fewer drills. It could describe a lost tactical choice without recommending a change, or reject a drill while missing Oliver’s reason. We still need evidence that it can reliably decide when a coach must change a drill.

All ten drills came from three families in **U11–U14**, with seven labelled Moderate and three Basic. Other age bands and difficulty levels remain untested. With one response per drill in each condition and AI-only scoring of the reports, we cannot tell how much the findings depend on the wording of the criteria, variation between responses or the scoring judgements.

The [proposed test on unseen drills](<../05 Follow-up Studies.md>) combines Oliver’s Hard Set of rejected generator drafts with fresh drafts he accepts. Can the reviewer spot hidden ways to succeed without scanning and recognise when a short briefing leaves players unsure what to do? We will compare decisions and reasons separately so a matching verdict cannot hide a missed problem.
