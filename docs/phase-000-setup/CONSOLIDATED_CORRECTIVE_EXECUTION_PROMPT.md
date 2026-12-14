# MANORAX — Consolidated Corrective Execution Prompt

**Status:** Prepared after owner confirmation on 2026-12-14. This prompt is an execution brief, not Phase 000 acceptance or phase authorization.

## Task

Continue the consolidated corrective work from the current repository state. Read `AGENTS.md` first, then use the existing decision record and canonical registers. Do not repeat research or smoke checks whose evidence is already recorded unless freshness is required. Preserve historical records and the current working tree.

## Owner decisions already confirmed

The owner approved the following in the conversation on 2026-12-14. Treat [OWNER_DECISION_CONFIRMATION_2026-12-14.md](../../evidence/000-setup/OWNER_DECISION_CONFIRMATION_2026-12-14.md) as the evidence pointer:

1. **DEP-001 / SET-005:** The owner-supplied Handbook V3.0 PDF identified in the verification record is complete and authoritative. Its current SHA-256 matched the recorded hash. It remains outside the repository. Competition rules are separate.
2. **DEP-013:** Accept MNR-001–MNR-030 as the Handbook work-unit labels; retain fractional MNR labels as organizational subdivisions; use the approved topic-level administrative crosswalk. Preserve conflicts and historical evidence. Do not claim a one-to-one mapping.
3. **DEP-004:** Python 3.14.7 is the selected candidate target, subject to compatibility validation. This is not install approval.
4. **DEP-009:** MIT is approved for original owner-authored software contributions only. Third-party, dependency, font, and artwork rights remain separate. No publication or LICENSE-file change is authorized.
5. **DEP-008 / ADR-0001:** Retain MANORAX provisionally and assess whether a commercial-clearance deferral is permissible. No deferral or clearance is approved.

## Execution instructions

1. Inspect current status, dependency, blocker, acceptance, evidence and phase-gate records. Confirm existing updates against their cited evidence. Keep DEP-002 open, SET-012/DEP-003 unresolved, and Phase 000 blocked unless new evidence supports a change.
2. Reconcile stale summaries using dated continuations. Do not delete or silently rewrite historical observations. Preserve the owner-confirmed Handbook outside Git; do not copy it into the repository.
3. Preserve existing DEP-004 disposable-environment results in `SMOKE_TESTS.md`. Do not rerun successful smoke checks merely for repetition. Distinguish those results from the absent persistent environment and global package imports.
4. Prepare one exact persistent Python environment proposal using Python 3.14.7 and the previously recorded candidate package versions as evidence, not automatic approval. Resolve supported versions, direct dependencies, transitive pins/lock, destination, browser-cache use, and validation commands. Present the exact package and system changes for separate owner approval. **Stop before creating a venv, installing packages, downloading Chromium, changing PATH, or changing Windows settings.**
5. Reconcile the live Git observations with local refs without `fetch`, branch changes, staging, commit, push, tags, or repository-setting changes. The last read-only result on 2026-12-14 was live `main` `6bbfe2fbba5bfd2508b04cd6998a4eeb6224f65a` and `dev` `62234c5bf30e4a6903dfaa76dc8899dbe148c9a0`; local `dev` matched and local tracking `main` was stale.
6. Assess whether any proposed deferral is permitted only after the confirmed Handbook, official competition rules, and applicable acceptance gates are reconciled. Record unresolved rules as blocked; do not approve a deferral for the owner.
7. Keep Phase 001 research/experiments and Phase 002 work gated by formal authorization. No personal workflow, measurements, participant findings, feasibility experiment, or safety result may be inferred from a plan or synthetic fixture.
8. Perform only documentation validation relevant to the changes (for example, `git diff --check` and relative-link checks). Do not install tools or run application tests as part of this prompt unless separately authorized and necessary.

## Strict boundaries

- No software/package/browser installation, system configuration, account creation, external service mutation, or third-party contact.
- No name/logo/domain/trademark changes, commercial-clearance claim, or unauthorized deferral.
- No file changes beyond the decision-related corrections explicitly approved and their necessary status/evidence reconciliation.
- No Git staging, commit, push, fetch, tag, or branch mutation.
- No Phase 000 acceptance, Phase 001 start/closure, or Phase 002 authorization.
- Preserve all unrelated dependencies and blockers; report rather than silently resolve source conflicts.

## Required result

Return the exact files reviewed/changed, actual validation commands/results, updated dependency and blocker statuses with evidence, remaining owner actions, the proposed persistent-environment batch with a separate approval boundary, and the current Phase 000/001/002 determinations. Record model/effort as not exposed if unavailable. State clearly that no install or Git publication occurred.
