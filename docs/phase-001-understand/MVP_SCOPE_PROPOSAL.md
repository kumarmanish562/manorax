# MNR-003.10 — MVP Scope Proposal

**Status:** Conditional proposal only. No scope changes or phase progression are approved.

## Proposed product outcome

If the project proceeds after prerequisites, demonstrate one local, single-user, bounded browser workflow from recording through structured validation, deterministic execution, controlled failure, explainable repair proposal, explicit owner approval, independent output verification, and retrieval of both the verified revision and preserved original. W-01 report download with a synthetic CSV oracle is the candidate demonstration, not a validated personal workflow.

## Included candidate scope

The proposed candidate P0 inventory MVP-001–MVP-020 in [MVP_FEATURE_REGISTER.md](MVP_FEATURE_REGISTER.md) spans local setup, privacy-conscious recording, workflow generation/validation/management, isolated deterministic execution, origin authorization, history/results, bounded diagnosis/repair, exact human approval, independent CSV verification and verified revision history, plus a reproducible local release. Keep security and correctness controls as part of the lifecycle, not stretch goals.

## Optional and deferred boundaries

Proposed P1 items are listed in the feature register. Future candidate exclusions and their rationale are in [DEFERRED_FEATURES.md](DEFERRED_FEATURES.md). These are planning proposals only; no feature is approved, implemented, or removed from an approved baseline by this document.

## Architecture and module boundaries

Keep the existing provisional local-first and deterministic objective. Retain conceptual Recorder, Studio, Engine, Heal, Shield, Verify, Vault, and Monitor responsibilities only as working boundaries. Do not finalize the proposed React/TypeScript/Vite, Chrome MV3, Python/FastAPI/Playwright/Pydantic/SQLite, or other listed technologies based on their appearance in a proposed stack. MNR-003.09 has no implementation or executed feasibility evidence. Prefer a small single-user local release if a later approved design supports it; no deployment topology is decided here.

### Preliminary interface requirements (proposed)

For a later design review, consider only the screens needed to explain the complete controlled lifecycle: workspace overview; workflow list/details; recording controls and status; workflow inspection; execution controls; step-level results/history; repair-proposal review; explicit approval controls; outcome-verification result; revision history/retrieval; and basic settings for supported actions/origins. Advanced analytics and decorative views remain secondary. This list is a conceptual needs list, not a UI design or architecture approval.

## Proposed release evidence

Require a clean reproducible local install/start, an end-to-end synthetic W-01 flow, independently verified correct output, controlled wrong/stale output rejection, approval enforcement, immutable original and verified revision retrieval, relevant positive/negative regression evidence, sanitized evidence artifacts, and review of unresolved defects. A public live URL is not proposed unless verified competition rules require it and security/owner approvals are obtained. See [acceptance criteria](MVP_ACCEPTANCE_CRITERIA.md).

## Non-goals

No production implementation, complete production architecture, cloud execution, broad browser automation, autonomous repair, unattended scheduling, enterprise integrations, production UI design, Phase 002 schedule, deadline assumption, or commercial claim is established.

## Approval boundary

Owner review of this proposal approves documentation only. Any feature classification change affecting an approved requirement, architecture change, dependency install, phase progression, or implementation requires its applicable separate authorization. No scope-change proposal is currently submitted; see [scope change register](SCOPE_CHANGE_PROPOSALS.md).
