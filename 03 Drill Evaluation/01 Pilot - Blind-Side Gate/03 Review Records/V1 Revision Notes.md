# Blind-Side Gate V1 revision notes

V1 retains the seven players, three coloured gates, one live gate per attempt and two-touch passing objective of V0. It uses the same environmental cue. An outlet moves clear of their gate and the receiver reads that opening before the first touch. The changes below respond to the findings in the [V0 review](<V0 Review Report.md>). The second review will determine the outcomes.

| V0 findings | Changes in V1 |
| --- | --- |
| 1. Opener selection and cue timing | The yellow outlet chooses privately before the service and lowers their hand. The selected outlet clears the gate on the server's backswing and stays clear until the attempt ends. |
| 2. Unscanned point, call and release ruling | The waiting receiver awards one point only for a visible look towards the opening, a correct call before contact, a first touch towards the gate and a clean second-touch pass. The gate state at the outgoing pass governs the ruling. |
| 3–4. Restarts, role cascade and tally | Misses, invalid scans, cone contact and defender wins all have a retrieval and restart. The receivers alternate, then everyone moves one station after the pair. Points go into a shared running total. A faulty feed restarts with the same receiver. |
| 5–7. Layout, idle roles and collection | Four extra corners mark the area. Distances fix the ball, defender and waiting receiver's starting spots. The waiting receiver observes and officiates. Closed outlets watch their gates and retrieve loose balls. The opener collects beyond the gate after a complete crossing. |
| 8–10. Age band, duration and concrete round | Setup names Game Training (U15 to U18) and allows 18 minutes including setup. Execution opens with one red-gate example through scoring and preparation for the next service. |
| 11–12. Variations | Harder starts the defender closer. Easier releases the defender on the receiver's first touch. Both keep the same gate cue, timing, equipment, seven roles and reset. |
| 13–15. Metadata and football context | V1 uses the standard metadata format and models build-up from a deeper player to an outlet beyond the press. The wide gates are now 3 m beyond halfway. The `decisionTheme` value is still open under rules 49 and 59. [Pilot Run Record](<Pilot Run Record.md>) |

## Metadata evidence

| Field | Evidence in the drill |
| --- | --- |
| `exerciseType`, `ageGroup`, `durationMinutes` | Setup lists plastic cones, Game Training (U15 to U18) and 18 minutes including setup. |
| `playerInvolvement`, `playersMin / playersMax` | Seven players work as one unit and rotate through seven positions. |
| `gameMoment`, `practiceFormat` | The deeper service, central reception under pressure and pass to a wide or forward outlet rehearse build-up. The exercise uses a receiving and passing pattern, represented by `General / Mixed`. |
| `difficulty` | `Moderate` reflects three possible outlets and live pressure, with a single target in each attempt and two touches. |
| `scanningCategory`, `scanningTier`, `scanningPortability` | A live outlet moving aside opens a gate. The receiver visibly looks away from the incoming ball, reads that opening before contact and uses it for the first touch and pass. The cue comes from a team-mate's changing position and is `intrinsic` to this exercise. |
| `decisionTheme` | Choosing the open passing outlet falls outside the three permitted options in rule 49. The field is blank pending Oliver's confirmation. The pilot copy therefore still has an open metadata acceptance item under rule 61. |

## Briefing and pitch checks

Suggested player briefing, with the coach pointing out the starting spots and rotation order.

> Yellow, point to one outlet before the serve, then lower your hand. Chosen outlet, step clear as the server prepares to pass. Receiver, look over your shoulder and call the open colour before your first touch. Touch towards it and pass through it on your second. Defender, go on the pass and challenge from the first touch. Scorer, give one point for the early look and call and the clean pass. On a miss or a win, reset. Swap receivers, then move along the stations after both have gone.

Check on the pitch that the coach can brief the full drill in under 60 seconds, the receiving player has time to see the gate and call, and the waiting receiver can judge the glance and hear the outlet's crossing call. The serving rule calls for a replay if the ball reaches the box before the outlet clears the gate.

[Blind-Side Gate V1](<../02 Revised Drafts/Blind-Side Gate V1.md>) · [Standards v1.1](<../01 Review Inputs/03_Football_EyeQ_Plastic_Drill_Generation_Standards_v1.1.md>)
