# Blind-Side Gate · Oliver’s feedback on the pilot report and V2

**Oliver to Arthur · December 2026**

Reply to the [pilot report](<../../Blind-Side Gate Pilot Report.md>) and [Blind-Side Gate V2](<../02 Revised Drafts/Blind-Side Gate V2.md>).

**Pilot decision** · Keep V2 as reviewed. Record the disagreement over the one-minute briefing and compare the generator’s self-check with an independent review on fresh drills.

## Oliver’s email

The six points below reproduce Oliver’s wording in order from the email Arthur supplied. The greeting, meeting arrangements and sign-off are omitted.

> 1. **Direction:** Yes, you're on the right track. Comparing the generator's self-check with an independent check is exactly what I want to learn. Please stop polishing V2 now and put the effort into that comparison on fresh drills. A perfect drill isn't the goal. Finding out whether the AI can be trusted to check its own work is.
>
> 2. **Planted flaws:** The flaws worth testing aren't wording errors. They're drills that read fine but don't work on the pitch. Five to start with:
>
>    1. The scan isn't really needed, because the player can get the answer another way, such as from the server's body shape or a team-mate's reaction.
>    2. The timing can't work, because the cue comes too late to look, decide and still control the ball.
>    3. Most players stand around while one or two do the work.
>    4. A parent coach can't explain it in under a minute.
>    5. It's a reaction game, not football, because the cue says where to go and there's no football problem to solve.
>
>    Please write flawed versions along these lines and send them to me before they go into the test. I'll confirm whether each would really fail on the pitch.
>
> 3. **V2 as a coaching drill:** I don't think a parent coach could run it as written. Step 7 and the seven-role rotation are too much for a one-minute briefing at the side of the pitch. Treat that as a finding for the comparison, not as something to fix.
>
> 4. **The two V1 fixes:** Both were needed. Naming the corners is required by rule 28. The pass that both scored and counted as ball out would have caused arguments on the pitch.
>
> 5. **Comparison set:** The 39 Plastic Cones drills on the website are the right set. The EyeQ drills are out of scope.
>
> 6. **Decision Theme:** General / Unspecified isn't allowed. Rule 49 permits only the three values listed.

## What the feedback means for the pilot

**Could a parent coach explain the drill in under a minute?** The [independent review](<V2 Review Report.md#3-criterion-judgements>) gave B1 a score of **9/10**. It estimated **41–53 seconds** for a briefing of 100–110 words with the coach pointing out positions.

Oliver judged that a parent coach could not cover both the restart rules and the rotation in that time. In V2, step 7 covers when to reset, who retrieves the ball and whether the attempt counts. Step 8 rotates all seven roles after two counted attempts. There is no recorded pitch-side timing.

The AI’s overall verdict was already **Revise** because the `decisionTheme` field was blank. Looking only at that verdict would hide the disagreement over B1. The [pilot run record](<Pilot Run Record.md#olivers-follow-up-on-v2>) preserves the original scores alongside Oliver’s feedback.

| Question from the pilot | Outcome |
| --- | --- |
| Were the two V1 fixes raised in the report necessary? | Yes. Rule 28 requires named corners. In V1, the same pass could earn a point and trigger a ball-out reset. [V2 resolves the conflict](<V2 Revision Notes.md>). |
| Which drills count for C3? | Oliver confirmed the [39 Plastic Cones entries](<../../../02 Research and References/Website Drill Catalogue/README.md#plastic-cones-39-drills>) and excluded EyeQ drills. The comparison set is settled. V2’s distinctiveness against that set remains unverified. |
| Can V2 use `General / Unspecified`? | No. [Rule 49](<../01 Review Inputs/03_Football_EyeQ_Plastic_Drill_Generation_Standards_v1.1.md>) allows only `Pass or Dribble`, `Attack or Hold` and `Shoot or Pass`. None describes choosing which outlet to pass to. |

## How the five concerns map to the next test

The [coach review pack](<../../02 Self-Check vs Independent Review/02 Coach Review/Oliver Review Pack.md>) shows how the five concerns were applied to new drafts after Oliver’s email. Letters identify separate judgements within a single draft.

| Proposed problem in the new drills | Single change | Combined changes |
| --- | --- | --- |
| 1. The feeder’s stance gives away the answer without a scan. | PC-102 | PC-109a |
| 2. Oliver later clarified that the player can only guess because the cue is not yet visible when they scan. | PC-108 | PC-110a (both timings) |
| 3. Most players wait while a few take part. | PC-104 | PC-109b |
| 4. A parent coach cannot explain the drill in under a minute. | PC-107 | PC-110b |
| 5. Colour dictates the action and removes the football decision. | PC-103 | PC-110c |

**As of 14 December 2026**, the three base drills and seven variations await Oliver’s judgement. Record his decisions in the [coach record](<../../02 Self-Check vs Independent Review/03 Review Outputs/Run Log.md#coach-record>) before using any proposed problem as a confirmed test case.
