# Handbook Requirements Traceability Matrix — Conditional

Source and authority: owner-supplied Handbook V3.0 PDF, 21 pages, SHA-256 `F01D0B201562021E1BC041E99BA0116CC9D843C967C77557148C4395AE912CED`. Source page references and requirement identifiers are preserved. The handbook labels detailed requirements/proposed architecture as proposed. This matrix is not an approved SRS or implementation plan.

| Requirement IDs | Source | Proposed capability/module association | Acceptance evidence specified by source | Repository implementation / validation | Dependencies / state |
|---|---|---|---|---|---|
| FR-01–02 | p.4 §§3.3, 6.1–6.2 pp.7–8 | Recorder; workflow schema | Approved-tab recording controls; pause capture; normalized valid import; reject unsupported/invalid schema | NOT_IMPLEMENTED / NOT_RUN | Source approval, phase gates, schema/permission design |
| FR-03 | p.4 §3.3; data model p.10 | Studio, Vault | CRUD/archive/version; immutable versions; runs pin version | NOT_IMPLEMENTED / NOT_RUN | Persistence/retention decisions |
| FR-04 | p.4 §3.3; runtime p.9 | Engine, Monitor | Real step/run status; cancellation closes resources | NOT_IMPLEMENTED / NOT_RUN | Worker/runtime design |
| FR-05 | p.4 §3.3; verification pp.9–10 | Verify | Incorrect/missing output and unexpected state fail; artifact content checked | NOT_IMPLEMENTED / NOT_RUN | Define workflow-specific outcome oracle |
| FR-06 | p.4 §3.3; repair pp.8–9 | Heal | Eligible locator issue diagnosed; auth/network errors excluded; candidate rationale | NOT_IMPLEMENTED / NOT_RUN | Calibrate only with approved fixture and evidence |
| FR-07 | p.4 §3.3; repair pp.8–9 | Shield, Heal, Monitor | Persisted approval/rejection; stale/duplicate approval rejected; approval before side effects | NOT_IMPLEMENTED / NOT_RUN | Human approval/security policy |
| FR-08 | p.4 §3.3; data model/API pp.10–11 | Vault, Studio | Validated repair becomes new version; rollback creates version, history immutable | NOT_IMPLEMENTED / NOT_RUN | Versioning/migration decision |
| FR-09 | p.4 §3.3; logging p.12 | Monitor | Actual diagnostic/run results; no secrets | NOT_IMPLEMENTED / NOT_RUN | Sanitized log schema/retention |
| FR-10 | p.4 §3.3; schema/security pp.8,11–12 | Shield, API | Unauthorized origin/navigation/action/import/API request rejected | NOT_IMPLEMENTED / NOT_RUN | Threat model, allowlist/token design |
| FR-11 | p.4 §3.3; workflows p.5 | Engine, Verify | Explicit allowed-page fields/schema/row and fixture assertions | NOT_IMPLEMENTED / NOT_RUN | Data minimization and output contract |
| FR-12 | p.4 §3.3; AI/scheduler pp.10, 6 | Scheduler/Intelligence (P1) | Opt-in, no unsafe overlap, deterministic operation without AI | NOT_IMPLEMENTED / NOT_RUN | Defer until P0; privacy/cost/approval decisions |
| NFR-01 | p.4 §3.4; flow p.6 | Overall | Offline local fixture demo without AI/network dependency | NOT_IMPLEMENTED / NOT_RUN | Data-flow architecture |
| NFR-02 | p.4 §3.4; runtime pp.9,12 | Engine | Timeout/cancel/restart test; bounded retries/resources; one active run | NOT_IMPLEMENTED / NOT_RUN | Runtime acceptance thresholds unspecified |
| NFR-03 | p.4 §3.4; UX pp.6–7 | Studio/Monitor | Keyboard walkthrough/accessibility review, visible focus and statuses | NOT_IMPLEMENTED / NOT_RUN | UI implementation and review |
| NFR-04 | p.4 §3.4; release p.18 | Delivery | Locked versions and clean-install validation | NOT_IMPLEMENTED / NOT_RUN | Stack/version approval and environment readiness |
| NFR-05 | p.4 §3.4; security pp.11–12 | Shield/Vault/whole system | Sensitive-data, malicious import, origin/path, unsafe-code negative tests | NOT_IMPLEMENTED / NOT_RUN | Security design and approved tests |
| NFR-06 | p.4 §3.4; data model pp.10–11 | Vault/Monitor | DB/log consistency for run, version, approval and audit records | NOT_IMPLEMENTED / NOT_RUN | Persistence model and privacy retention |
| NFR-07 | p.4 §3.4; stack p.6 | Modules | Typed schemas, focused modules, review and regression coverage | NOT_IMPLEMENTED / NOT_RUN | Architecture remains proposed |

## Cross-cutting source mappings

- Minimum workflows W-01 report download, W-02 read-only extraction, W-03 sandbox form: p.5. W-01 outcome requires actual CSV with expected headers/row count/report identity; the form example forbids duplicate submission. These are proposed fixture scenarios, not authorized experiments.
- Proposed components and priorities: pp.5–6; exact stack/version compatibility remains open. No architecture approval follows from the handbook’s presence.
- Security and safe repair constraints: pp.7–12. Changed locator approval, safe validation, fixed expected outcome, rejection of stale/ambiguous candidates and no retry of uncertain side effects remain requirements direction.
- Test plan and target metrics: pp.16–17. Targets are proposals; denominators, fixtures and acceptance thresholds require owner review. No result is recorded.
- Competition/submission obligations: pp.2–3, 18–20 derive partly from prior owner-provided rules; handbook itself says official stage names, attendance/date/deadline and eligibility require confirmation. SET-012 remains open.

Exact source-test IDs, where present, must be added only after their printed identifier and criterion are transcribed from the source. This matrix intentionally does not invent test IDs. Requirements retain owner-review status; no implementation or verification is claimed.
