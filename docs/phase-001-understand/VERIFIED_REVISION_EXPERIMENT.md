# MNR-003.09 — Verified Revision Persistence Experiment

**Experiment:** owner-supplied prompt EXP-011 (temporary `P-EXP-011` in the existing crosswalk)

**Status:** BLOCKED / NOT RUN

**Result:** None. No workflow revision was created, approved, persisted, or tested.

## Question

Can the system preserve the original workflow and persist a changed revision only after a genuine human approval and an independent successful outcome verification, with an auditable link between the original, candidate, approval, run, verification, and stored revision?

## Preconditions before execution

1. Formal authorization and dependencies allow executable prototype work; a controlled local fixture and supported runtime are available.
2. An actual baseline workflow has been validated and executed, and its original bytes/hash and expected oracle are retained.
3. A controlled failure and bounded candidate are produced from actual evidence. A human explicitly approves the exact candidate and context.
4. A rerun passes independent outcome verification against a trusted synthetic oracle.
5. A persistence mechanism and audit fields are implemented under an approved design; no production data or user profile is used.

These conditions are unmet. DEP-001/002/004/013 remain unresolved; implementation is prohibited by the current Phase 001 PLANNED/NO-GO boundary. There is no runnable baseline, candidate, approval, verifier, or persistence mechanism.

## Proposed procedure when authorized

1. Record the baseline workflow hash and copy it to a read-only control location.
2. Produce one bounded candidate from a controlled locator mutation; capture candidate hash, evidence, and exact approval event.
3. Run the approved candidate against the local fixture in an isolated context; independently verify the fresh output with the fixed oracle.
4. Persist only on verified success. Record immutable revision ID, parent hash, candidate hash, approval reference, run ID, verification report, timestamp, and storage location.
5. Reload and hash the stored revision; confirm byte/content identity, parent linkage, and that the original baseline remains unchanged.
6. Exercise negative cases: no approval, stale/mismatched approval, verification failure, interrupted write, duplicate submission, and attempted overwrite of the original. Reject persistence and retain diagnostic evidence for each.

## Pass criteria and limits

Pass only if the exact approved candidate is the one executed, the independent oracle passes, the stored revision reloads identically and links to the immutable parent, and all negative cases prevent acceptance without modifying the original. Any mismatch or ambiguous authorization is a fail/stop. Run count and repetitions must be registered before execution; do not infer persistence guarantees from a single command's exit code.

No command was run for this experiment. This specification is not a result or authorization to implement it.
