# MANORAX Phase Entry, Exit, and Handover Protocol

This protocol documents lifecycle governance. It does not enforce ChatGPT permissions or prove any phase has passed a gate.

## Phase entry gate

Before phase execution, record:

1. Prior phase handover is available and approved (except Phase 000).
2. Required inputs and authoritative sources are accessible and verified.
3. Assigned task scope and out-of-scope work are explicit.
4. Dependencies, risks, and owner decisions are identified.
5. Acceptance criteria and validation approach are defined.

If a required handover or source is unavailable, document the gap and remain in readiness mode for dependent work. The owner confirmed the external Handbook V3.0 copy complete and authoritative on 2026-12-14; retain its hash and access limitations in the source record. SET-005 shared-source availability and formal setup acceptance remain separate and incomplete; this confirmation does not satisfy phase entry or exit gates.

## Phase exit gate

Before reporting phase completion, verify:

1. Required tasks satisfy their acceptance criteria with genuine evidence.
2. Required artifacts exist at recorded paths.
3. Actual validation results and failures/skips are recorded.
4. Remaining defects, risks, limitations, and dependencies are explicit.
5. Codex model/reasoning details and genuine Git references are recorded when available; unavailable details are marked honestly.
6. Definition of done is checked against evidence, not intention.
7. Completion is reviewed and the next phase's authorized scope is stated.

## Required handover fields

- Phase ID, title, objective, scope, and status.
- Completed task IDs and evidence supporting completion.
- Incomplete tasks, blockers, dependencies, and risks.
- Actual artifact paths.
- Accepted decisions/ADR references and unresolved decisions.
- Validation commands, results, failures, and limitations.
- Actual Codex model, effort, capabilities, or `NOT_EXPOSED`/`NOT_RUN` as appropriate.
- Genuine commit hashes or explicit `none`.
- Required inputs and authorized scope for the next phase.

## Continuity and authority

GitHub is the version-controlled implementation/documentation record after repository initialization. ChatGPT Project conversations coordinate phase work. Do not rely only on conversational memory. Reconcile against `docs/master/MASTER_SOURCE_REGISTER.md` and report conflicts. Do not invent source content. Keep SET-002 verification open and SET-005 blocked until supported by evidence.
