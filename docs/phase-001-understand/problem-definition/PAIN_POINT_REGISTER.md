# Preliminary Pain-Point Register

**Status:** Conditional hypotheses only. No interview, observation, task timing, error count, market study, or user evidence is recorded. Problem IDs PRB-001–010 were proposed in the owner-supplied MNR-001.03 prompt; they are not verified Handbook IDs.

| ID | Description | Potentially affected segment | Current evidence | Potential impact (unmeasured) | Potential frequency | Existing workaround | Validation method | Evidence class / status |
|---|---|---|---|---|---|---|---|---|
| PRB-001 | Repeating browser actions may require recurring manual effort | Candidate segments in problem statement | Owner objective only | Active time or effort | Unknown | Manual replay, if task is confirmed | Owner task narrative; later consented observation/time study | HYPOTHESIS; unverified |
| PRB-002 | Repeated navigation may add steps to recurring tasks | Same; task-specific | None beyond proposed framing | Navigation effort or missed steps | Unknown | Bookmarks, notes, routine, or manual search are examples only | Elicit actual navigation path; compare repeated runs | HYPOTHESIS; unverified |
| PRB-003 | Manual input may create opportunities for mistakes | Users entering data, if applicable | No observed mistake | Correction effort or incorrect output | Unknown | Existing review/copy-paste practices unknown | Observe authorized task; record errors and denominator | HYPOTHESIS; unverified |
| PRB-004 | Page/selector changes may prevent a workflow finding the intended target | Users of affected workflows | No failure sample or tool study | Failed run or recovery effort | Unknown | Manual correction or rerun are possibilities, not findings | Reproducible authorized interface-change test after approval | HYPOTHESIS; unverified |
| PRB-005 | Automation may require maintenance as sites/workflows change | Automation users/operators | No maintenance history found | Upkeep time and interruption | Unknown | Manual repair or tool/vendor support unknown | Longitudinal maintenance log for a defined task | HYPOTHESIS; unverified |
| PRB-006 | An action may complete without the intended result being verified | Users relying on browser action completion | Owner objective calls for outcome verification | Incorrect/missing output may go unnoticed | Unknown | Human spot-check, if any, must be established | Define expected output and compare actual outcome | HYPOTHESIS; unverified |
| PRB-007 | Configuring automation may be difficult for some users | Candidate users who would automate | No usability data | Setup time or abandonment | Unknown | Existing tools/process unknown | Task-based usability study with recruited participants | HYPOTHESIS; unverified |
| PRB-008 | Users may not understand or trust proposed recovery actions | Users encountering automation failures | Owner instruction emphasizes controlled repair | Rejection, unsafe approval, or extra review effort | Unknown | Stop and perform task manually is a candidate fallback | Explain failure/proposal in study; measure comprehension and choice | HYPOTHESIS; unverified |
| PRB-009 | Sensitive information may be exposed by automation or evidence handling | Users automating sensitive sites | Repository security constraints identify protected data classes | Privacy/security impact; no incident claimed | Unknown | Avoid automation or redact manually; actual practice unknown | Data-flow/threat analysis and authorized synthetic-data tests | REQUIREMENT DIRECTION + HYPOTHESIS; runtime controls unverified |
| PRB-010 | Reliance on external services may concern some users or constrain operation | Users with connectivity, privacy, or policy constraints | Local-first is owner-supplied principle | Availability, privacy, or adoption impact | Unknown | Manual work or local tools are possible alternatives, unverified | User research and dependency/data-flow analysis | OWNER_REPORTED PRINCIPLE + HYPOTHESIS; unverified |

No numeric impact score or frequency is assigned. “Potential workaround” examples are prompts for discovery, not claims about actual users. Current status for every problem: **requires validation**.

## Preliminary root-cause investigation (not findings)

Five Whys is applied to one illustrative question: *If a recurring browser task takes effort, why might it?* The chain below is not based on a real task and must not be cited as an observed cause:

1. **Why might effort recur?** A person may need to repeat multiple browser steps (HYPOTHESIS).
2. **Why might steps repeat?** The task may recur and lack a reusable permitted workflow (HYPOTHESIS).
3. **Why might a reusable workflow be absent?** Existing tools may not fit the task, policy, or user's setup (HYPOTHESIS; competitor/tool research required).
4. **Why might a workflow stop fitting?** Its assumptions about page structure, data, permissions, or state may change (HYPOTHESIS).
5. **Why might that create risk?** The workflow may lack bounded failure handling or a task-specific outcome check (HYPOTHESIS).

This chain is illustrative and non-causal until validated. Alternative explanations include the task being infrequent, manual steps being preferred/required, automation setup exceeding saved effort, the site prohibiting automation, or an existing tool already meeting the need.

| Cause category | Question to investigate | Current classification |
|---|---|---|
| People | Is the task genuinely burdensome, and who performs it? | UNVERIFIED |
| Manual process | Which repeated actions or decisions exist? | UNVERIFIED |
| Technology | What supported automation exists and where does it fail? | NOT_RESEARCHED |
| Workflow configuration | Is setup a barrier for this user/task? | UNVERIFIED |
| Website interface changes | Do observed changes cause reproducible locator failures? | NOT_RESEARCHED |
| Maintenance | How much upkeep occurs over time? | UNMEASURED |
| Outcome verification | What constitutes a correct result for the task? | UNDEFINED |
| Trust | What explanations and approvals do users need? | UNVERIFIED |
| Security | What operations/data are sensitive or prohibited? | Owner policy states constraints; implementation unverified |
| Privacy | What data is collected, stored, transmitted, or retained? | UNDESIGNED |

No contradictory user evidence is available. Alternative explanations above are cautions, not contradictory observations.
