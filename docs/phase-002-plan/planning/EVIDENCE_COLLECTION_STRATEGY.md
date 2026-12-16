# MANORAX Evidence Collection Strategy

**Document ID:** MANORAX-EVS-001
**Version:** 0.1.0-draft
**Status:** DRAFT — CONDITIONAL PLANNING; Gate B review pending
**Owner:** Manish
**Phase / task:** 002 — Plan / MNR-005.06
**Prepared:** 2026-12-16 (Asia/Calcutta)

> This strategy describes how evidence should be collected and assessed. It does not establish that planned work occurred, approve requirements, close a dependency, accept Phase 002, or authorize Phase 003.

## 1. Purpose and scope

Use one traceable, privacy-conscious evidence chain from a task's authorized inputs through its actual activity, outputs, validation, review and Git publication. Apply this strategy to project governance, research, design, implementation, testing, review, deployment, automation and final submission. This document is a proposal for owner review; existing repository policies and records remain controlling within their approved scope.

## 2. Governing sources and existing infrastructure

Use `docs/master/MASTER_SOURCE_REGISTER.md`, `docs/master/DOCUMENTATION_INDEX.md`, `docs/master/CODEX_EVIDENCE_POLICY.md`, `docs/master/PHASE_HANDOVER_PROTOCOL.md`, `docs/master/ENGINEERING_STANDARDS.md`, `docs/master/DOCUMENTATION_STANDARDS.md`, `SECURITY.md`, and `CONTRIBUTING.md`. The owner confirmed the complete and authoritative Handbook V3.0 PDF on 2026-12-14; its hash, inspection scope and limitations are recorded in `docs/phase-001-understand/HANDBOOK_VERIFICATION.md`. The source hierarchy remains proposed pending owner confirmation; document conflicts rather than silently choosing a source.

Reuse `evidence/EVIDENCE_INDEX.md`, `CODEX_USAGE_LOG.md`, `MODEL_DECISION_LOG.md`, `CAPABILITY_USAGE_MATRIX.md`, `VALIDATION_REGISTER.md`, `GIT_TRACEABILITY_REGISTER.md`, `LIFECYCLE_COVERAGE_MATRIX.md`, `COMPETITION_EVIDENCE_MATRIX.md`, `EVIDENCE_GAP_REGISTER.md`, `evidence/templates/`, and the phase/task evidence folders. Do not create parallel registries where these serve the purpose. Phase 002 evidence README and task records must be kept consistent with actual inspected files and state.

## 3. Evidence principles and classes

- **Authentic:** derived from an observed source, command, artifact, decision, or review; never inferred from a plan.
- **Traceable:** link each claim to its source, task, date, artifact, validator, and genuine Git reference where available.
- **Scoped:** state what was inspected and what was not; repository-authored narrative is not a raw platform transcript.
- **Reproducible:** preserve safe commands, versions, fixtures, configuration and expected results where appropriate.
- **Privacy-preserving:** collect the least data needed; redact secrets, tokens, personal data and session identifiers before storage or publication.
- **Lifecycle-aware:** distinguish planned, drafted, implemented, tested, verified, owner-reviewed, accepted and published states.

Classify records as: source/authority; owner decision; planning/design; research; implementation; validation/test; runtime outcome; security/privacy; review/acceptance; Git/publication; competition/submission. A single artifact may have multiple classes but must identify its primary purpose and provenance.

## 4. Provenance and identifier governance

Retain existing EVD-000 and EVD-001 identifiers exactly. Follow the existing `EVD-{PHASE}-{TASK}-{SEQUENCE}` extension where a task has multiple artifacts; do not reassign historical IDs. For new Phase 002 entries, use a unique task-scoped EVD identifier only after checking the index; a planned ID is not evidence. Evidence IDs identify registry entries, not proof strength. Artifact paths and task IDs remain distinct from evidence IDs. Preserve the approved administrative MNR crosswalk and all individual task-title conflicts; do not infer missing original Handbook IDs or SET mappings.

For each record capture, when applicable: evidence ID; phase/task; activity; date/time and timezone; source type and location; author/tool; sanitized prompt reference; actual model/effort or `NOT_EXPOSED`; artifact paths; validation method and actual result; review/approval status; sensitivity; limitations; Git commit SHA or `none`. Do not retroactively fill missing historical metadata.

## 5. Evidence quality and status vocabulary

Use `PLANNED`, `DRAFT`, `PREPARED`, `IMPLEMENTED`, `TESTED`, `VERIFIED`, `OWNER REVIEW PENDING`, `ACCEPTED WITHIN SCOPE`, `BLOCKED`, `NOT RUN`, and `NOT VERIFIED` only with their literal meanings. A successful documentation/link check proves only that check. A command invocation does not prove an external state change or a workflow outcome. Record failed, skipped, partial and inconclusive results alongside successes. Do not convert a proposed threshold, test, design, research hypothesis or owner-supplied narrative into an observed result.

## 6. Evidence capture by lifecycle

| Phase | Minimum evidence obligations | Current implication |
|---|---|---|
| 000 Setup | Owner decisions, source integrity, environment/configuration, repository and access checks, blocker and handover evidence | Formal acceptance remains blocked; carry forward actual SET/DEP records. |
| 001 Understand | Problem/user research provenance and consent, source/competitor register, experiment protocol/results, technical feasibility and safety evidence, limitations | Research/experiments and feasibility remain incomplete; do not claim validated need or feasibility. |
| 002 Plan | Approved requirements/MVP and backlog when authorized, traceability, acceptance strategy, risk/control mappings, evidence strategy, exit report and handover | Current package is conditional; approvals and entry/exit gates remain open. |
| 003 Design | Approved architecture/design decisions, alternatives, threat/privacy model, component/data/workflow interfaces, traceability and design review | Future obligation; no architecture decision is implied by this handover. |
| 004 Build | Source revisions, dependency/license records, implementation links to approved requirements, review and reproducible build evidence | No production implementation evidence is claimed. |
| 005 Test | Versioned test plan/cases, environment and data provenance, actual outputs, failures, defect links, safety/privacy/security and performance results | No product tests or benchmarks are claimed by this task. |
| 006 Review | Independent review findings, closure evidence, requirements/risk/test coverage and release recommendation | Future obligation. |
| 007 Deploy | Authorized deployment record, exact artifact/configuration, approvals, rollback and post-deployment verification | No deployment or publication is authorized here. |
| 008 Automate | Consent/authorization, validated structured workflow, action logs, approval binding, repair proposal, rollback/version history and actual outcome verification | Preserve human approval and permissions; never treat a proposed repair as successful. |
| 009 Final Submission | Official event/rules/eligibility, approved deliverables, provenance, sanitized demo and submission receipt | Event applicability and rules remain unverified; no compliance or submission claim. |

## 7. Task evidence mapping

For each task, capture: source brief and authority; scope and out-of-scope; prerequisites/dependencies; exact artifacts; decisions and approvals; actual commands/capabilities; validation and limitations; risks/open issues; evidence IDs; review state; Git references. Phase 002's twelve task groups are assessed in `docs/phase-002-plan/PHASE_002_REPORT.md`. A task artifact existing does not by itself satisfy task acceptance. Keep missing items as open evidence gaps, not empty PASS rows.

## 8. Codex, model, reasoning and capability records

Record actual runtime model metadata only when exposed by the environment. Use the exposed model family if that is all available, and `NOT_EXPOSED` for exact identifier or reasoning effort. A recommended model/effort is not usage evidence. Record model-selection rationale in `MODEL_DECISION_LOG.md` when known, including task fit, alternatives and limitations; do not retrospectively manufacture a decision. In `CAPABILITY_USAGE_MATRIX.md`, identify capabilities actually used, not merely available. This task used PowerShell, `rg`, local file inspection, `apply_patch`, and read-only Git inspection; runtime model family GPT-6 was exposed, exact model identifier and reasoning effort were not exposed. Browser, GitHub connector, web research, application execution and test tools were not used for this task.

## 9. Git, validation and integrity

Record branch, observed HEAD, worktree state, staged state, changed paths, diff checks and real commit/push references. Distinguish the source revision used for review from a later commit. Never invent a SHA or infer a push from a local commit. Preserve unrelated edits and stage only an explicitly approved path set after the appropriate gate.

Validation records name exact command, date, exit/result and scope. For documents, use relative-link, structure/status, whitespace and diff checks as relevant. For software, use approved reproducible tests and preserve raw/sanitized results. A local validation does not approve requirements or prove product behavior. Hash evidence artifacts when integrity or external handoff requires it; retain secure originals separately where policy permits.

## 10. Safety, privacy, sanitization and publication

Capture only evidence needed to show authorization, execution and outcome. Do not store credentials, cookies, authorization headers, private browsing state, unnecessary personal data, raw customer data, or unredacted screenshots/logs. Prefer synthetic fixtures. Sanitize copies before repository inclusion, preserving the evidence meaning; document redactions and retain restricted originals only in an authorized location. Review file history and generated artifacts for accidental secrets before publication.

Repository presence, a license file, or repository visibility does not alone authorize external publication. Apply `SECURITY.md`, contribution rules and owner approvals. Keep sensitive operational artifacts out of public Git; use approved restricted storage and stable sanitized references. Do not publish competition materials until event/rules, eligibility, consent and owner publication approval are verified.

## 11. Competition evidence mapping

Use `evidence/COMPETITION_EVIDENCE_MATRIX.md` as the source of truth. Map each official rule/rubric item to a primary artifact and independent verification when the applicable event is identified. Until then record event, edition, eligibility, dates, rubric, tools, deliverables and submission status as unverified. Owner-supplied categories remain unverified criteria; do not score, claim compliance, or submit based on this proposal.

## 12. Evidence Pack architecture

Use the existing repository structure rather than a duplicate export tree:

```text
evidence/
  EVIDENCE_INDEX.md
  CODEX_USAGE_LOG.md
  MODEL_DECISION_LOG.md
  CAPABILITY_USAGE_MATRIX.md
  VALIDATION_REGISTER.md
  GIT_TRACEABILITY_REGISTER.md
  LIFECYCLE_COVERAGE_MATRIX.md
  COMPETITION_EVIDENCE_MATRIX.md
  EVIDENCE_GAP_REGISTER.md
  templates/
  000-setup/<task>/
  001-understand/<task>/
  002-plan/<task>/
  003-design/<task>/ ... 009-final-submission/<task>/
```

The pack manifest should identify phase/task, release/version, source commit, included IDs/paths, exclusions, sensitivity, checksums if needed, validation scope, approvals and limitations. Do not create an “official pack” until phase/release authorization and contents are reviewed.

## 13. Evidence gaps and maintenance

Track gaps in `EVIDENCE_GAP_REGISTER.md` with ID, affected claim/task, missing evidence, owner, severity, remedy, status and closure proof. Preserve historical gaps. Capture model/effort and execution details contemporaneously. On every handover reconcile task register, evidence index, validation, decisions, dependencies, risks and Git references; resolve duplicate IDs and broken links without rewriting historical claims. Review this strategy when evidence policy or lifecycle gates change.

## 14. Review and limitations

This draft is based on repository records and local inspection on 2026-12-16. It is not an independent security audit, legal opinion, official competition interpretation, external backup, source-of-truth approval, or proof of product behavior. Owner review is pending. No requirements, architecture, phase completion, or Phase 003 progression are approved by this strategy.

## 15. Approval record

| Gate | Status | Scope |
|---|---|---|
| Gate B | PENDING | Review this evidence strategy and associated MNR-005.06 draft package. |
| Gate C | NOT REQUESTED | No staging or commit authorization. |
| Gate D | NOT REQUESTED | No push/publication authorization. |
