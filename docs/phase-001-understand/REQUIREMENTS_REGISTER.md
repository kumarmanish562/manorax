# Handbook Requirements Register — Conditional

**Source:** owner-supplied Complete Development Handbook V3.0 PDF, SHA-256 `F01D0B201562021E1BC041E99BA0116CC9D843C967C77557148C4395AE912CED`. Page references refer to the 21-page supplied copy. The owner confirmed the copy complete and authoritative on 2026-12-14. The source describes its architecture, requirements and acceptance targets as proposed; project approval of individual requirements remains pending. These are not implementation results.

## Functional requirements

| ID (preserved) | Handbook requirement / acceptance summary | Source | Priority/classification | Implementation / verification |
|---|---|---|---|---|
| FR-01 | Record, pause, resume and stop authorized actions; only approved tab captures; pause stops capture. | p.4 §3.3 | Proposed; core/P0 direction | NOT_IMPLEMENTED; verification NOT_RUN |
| FR-02 | Normalize events and validate workflow schema; valid import works and invalid/unsupported actions reject. | p.4 §3.3 | Proposed; core/P0 direction | NOT_IMPLEMENTED; NOT_RUN |
| FR-03 | Create/list/edit/archive/version workflows; edits immutable; runs pin original version. | p.4 §3.3 | Proposed; P0 direction | NOT_IMPLEMENTED; NOT_RUN |
| FR-04 | Start/observe/cancel execution; real step and terminal status; cancellation closes resources. | p.4 §3.3 | Proposed; P0 direction | NOT_IMPLEMENTED; NOT_RUN |
| FR-05 | Explicit output assertions; incorrect/missing output or unexpected state fails run. | p.4 §3.3 | Proposed; P0 direction | NOT_IMPLEMENTED; NOT_RUN |
| FR-06 | Diagnose eligible locator failures and rank candidates; auth/network failures do not invoke selector repair. | p.4 §3.3 | Proposed; P0 direction | NOT_IMPLEMENTED; NOT_RUN |
| FR-07 | Explain repair and old/new fingerprints; persist approval/rejection; reject stale or duplicate approvals. | p.4 §3.3 | Proposed; P0 direction; human approval | NOT_IMPLEMENTED; NOT_RUN |
| FR-08 | Version validated repair and support rollback without mutating prior version. | p.4 §3.3 | Proposed; P0 direction | NOT_IMPLEMENTED; NOT_RUN |
| FR-09 | Provide run logs, artifact metadata and diagnostics without secret exposure. | p.4 §3.3 | Proposed; P0 direction | NOT_IMPLEMENTED; NOT_RUN |
| FR-10 | Enforce local API/site permissions; reject unauthorized origin, navigation, action or import. | p.4 §3.3 | Proposed; P0/security | NOT_IMPLEMENTED; NOT_RUN |
| FR-11 | Extract structured data only from explicitly allowed pages; validate field schema and row constraints. | p.4 §3.3 | Proposed; workflow scope | NOT_IMPLEMENTED; NOT_RUN |
| FR-12 | Optional scheduled runs and AI-assisted proposals; opt-in, no unsafe overlap; deterministic core works without AI. | p.4 §3.3 | Proposed; P1/optional | NOT_IMPLEMENTED; NOT_RUN |

## Nonfunctional requirements

| ID | Requirement / source verification criterion | Source | Classification | Implementation / verification |
|---|---|---|---|---|
| NFR-01 | Local-first; networking limited to target pages and opted-in AI; offline demo beyond local fixtures. | p.4 §3.4 | Proposed | NOT_IMPLEMENTED; NOT_RUN |
| NFR-02 | Bounded execution/resources/retries; one active run; timeout/cancellation/restart checks. | p.4 §3.4 | Proposed | NOT_IMPLEMENTED; NOT_RUN |
| NFR-03 | Keyboard access, visible focus, readable contrast/status; keyboard walkthrough and accessibility review. | p.4 §3.4 | Proposed | NOT_IMPLEMENTED; NOT_RUN |
| NFR-04 | Reproducible install and pinned dependencies; clean environment release test. | p.4 §3.4 | Proposed | NOT_IMPLEMENTED; NOT_RUN |
| NFR-05 | No plaintext secrets, unrestricted code execution or unauthorized browsing; security negative tests. | p.4 §3.4 | Proposed/security | NOT_IMPLEMENTED; NOT_RUN |
| NFR-06 | Trace runs, versions, approvals and audit events; logs/database constraints correspond. | p.4 §3.4 | Proposed | NOT_IMPLEMENTED; NOT_RUN |
| NFR-07 | Maintainable interfaces; typed schemas, focused modules, review/regression coverage. | p.4 §3.4 | Proposed | NOT_IMPLEMENTED; NOT_RUN |

## Scope and traceability notes

- P0/P1/Future lists: handbook pp.3–6. P0 lists recorder, ordered editor, workflow CRUD, replay, failure detection, deterministic repair proposals, outcome validation, approval, version/rollback, dashboard/logs, permissions and artifacts. P1 includes scheduler, optional AI, analytics, import/export UX, notifications, templates and advanced editor. Future includes external integrations, desktop/mobile, collaboration, cloud fleets, enterprise identity, marketplace and autonomous agents.
- MVP boundary: pp.3–4—Chrome-compatible extension, authorized single tab/top-level DOM, supported deterministic actions, separate Playwright context, one active run, controlled demo sites; listed exclusions include cross-origin frames, shadow DOM, multi-tab, payment actions, credential capture, CAPTCHA bypass and arbitrary scripts. Local installation/demo sufficient; public hosting optional.
- Modules: pp.5–6; names and boundaries are proposed, not approved architecture. Proposed stack appears p.6 and is not evidence of installed/approved dependencies.
- Security: pp.7–12; preserve explicit permission, sensitive-data filtering before persistence, structured allowlisted actions, approval for changed locators before side effects, fixed outcome assertions, bounded retries, safe interruption and local API controls.
- Proposed performance values: repair weights/bands pp.8–9 are uncalibrated; stretch metrics pp.16–17 are targets, not achieved results. No metric is accepted as a project commitment here.
- Handbook test identifiers: source test cases are to be captured separately in the traceability matrix only where exact IDs and page text are verified. No new IDs are presented as original.

Approval state for every row: PENDING OWNER REVIEW. No requirement is marked implemented, tested, or verified by this register.
