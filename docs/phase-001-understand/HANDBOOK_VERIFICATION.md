# Handbook V3.0 Verification — MNR-001.02 (owner-supplied task label)

## Document control

| Field | Finding |
|---|---|
| Status | Source inspected; requirements baseline prepared conditionally; owner review pending |
| Source | `C:\Users\qmani\Downloads\MANORAX_Complete_Development_Handbook_v3.pdf` (kept outside repository) |
| Internal title/version | MANORAX Complete Development Handbook, Version 3.0 |
| Planning baseline | 3 December 2026, as printed in the PDF |
| Format / size / pages | PDF / 791,418 bytes / 21 pages |
| SHA-256 | `F01D0B201562021E1BC041E99BA0116CC9D843C967C77557148C4395AE912CED` |
| Readability | `pypdf` extracted text from all 21 pages; 69,307 extracted characters |
| PDF metadata | Title: MANORAX – Complete Development Handbook; author: Manorax project; Creator: Writer; Producer: LibreOffice 25.2.3.2; CreationDate `D:20261203064117Z` |
| Authority | Owner confirmed this complete PDF as the authoritative Handbook V3.0 on 2026-12-14; see [owner decision confirmation](../../evidence/000-setup/OWNER_DECISION_CONFIRMATION_2026-12-14.md) |
| Visual inspection | NOT_RUN; no PDF renderer was available and none was installed |
| Prompt | Attachment `41251cac-c70f-4e14-ad64-fc07436803c9/Pasted text.txt` |

The SHA-256 identifies these bytes; it does not establish authorship, authority, or completeness. The printed contents list and extracted text identify nineteen numbered chapters. The PDF was not copied, altered, or added to Git.

## Owner confirmation — 2026-12-14

The actual PDF at the recorded external path was re-hashed on 2026-12-14. Its SHA-256 matched the value above exactly. The owner explicitly confirmed that this PDF is complete and authoritative for MANORAX. The owner decision closes the previously missing authority/completeness confirmation for this copy. The file remains outside the repository; visual rendering was not performed. The separately published competition rulebook and remaining requirements-conflict dispositions are not covered by this confirmation.

## Chapter review

| Ch. | Source page(s) | Extracted content and requirements character | Status / repository relationship |
|---|---:|---|---|
| 1 Identity, vision, charter | 1–2 | Selected name and product objective; proposed charter, stakeholders and constraints. Problem statements are hypotheses. | Reviewed. Conflicts with provisional-name/source records must be reconciled; no legal clearance inferred. |
| 2 Competition and scoring | 2–3 | Owner-provided challenge details, five weighted rubric categories (30/25/20/15/10), expected evidence and submission items. | Handbook itself says challenge rules came from prior owner text and were not independently verified. SET-012 remains open. |
| 3 Product requirements, scope, use cases | 3–5 | Target segments; P0/P1/Future scope; MVP boundaries; FR-01–FR-12; NFR-01–NFR-07; W-01–W-03 and outcome checks. | Requirements extracted to the register. Research claims remain hypotheses; no user evidence inferred. |
| 4 Modules and architecture | 5–6 | Proposed Recorder, Studio, Engine, Heal, Verify, Monitor, Shield, Vault; P1 Scheduler/Intelligence/Insights; future Connect; modular monolith/worker flow. | Proposed only; not an approved architecture or implementation authorization. |
| 5 UI/UX and interaction | 6–7 | Proposed visual system/routes, loading/error/empty states, approval explanations, keyboard access, accessible status and simple ordered editor. | Proposed specifications; no final brand or usability validation. |
| 6 Recorder and workflow schema | 7–8 | MV3 capture contract, event normalization, sensitive-field filtering, structured JSON, origin/action allowlists and schema validation. | Proposed; workflow schema is illustrative, not implemented. |
| 7 Execution, repair, verification engines | 8–10 | Bounded worker, eligible-failure filtering, candidate ranking and thresholds, approval before changed locator side effects, assertions, safe restart; optional AI only after deterministic P0. | Thresholds explicitly uncalibrated; no validated repair performance. Security gates and actual outcomes remain required. |
| 8 Persistence and API | 10–11 | Proposed SQLite entities, immutable versions, runs/steps/repairs/artifacts/permissions/audit, API contracts, status/error semantics. | Proposed data/API model; no deployed service or approved architecture. |
| 9 Security, privacy, reliability | 11–12 | Threat controls for capture, origins, local API, prompt injection, imports, file paths, sessions, resource exhaustion, AI privacy; bounded retries and safe failure. | Requirements direction preserved; runtime control verification is NOT_RUN. |
| 10 Lifecycle/project management | 12–13 | Eight-stage working plan, daily MNR-001–MNR-030 plan, weekly gates and continuous evidence/testing. | Owner-supplied planning labels. Conflicts with prior owner prompts’ MNR-001.02 and MNR-001.03 task titles are recorded; not silently remapped. |
| 11 Environment and GitHub | 13–14 | Suggested tools, repository layout, setup commands, commit practice and release model. | Proposed environment/structure; actual repository differs. No installation or repo restructuring authorized. |
| 12 Codex discipline | 14–15 | Capability/effort selection, inspect-plan-edit-test-review sequence and reusable prompts. | Guidance only; runtime model/effort not exposed in this session. |
| 13 AGENTS.md contract | 15–16 | Example repository-agent instructions for source authority, secure implementation, validation and truthful evidence. | Existing root AGENTS.md is authoritative for this repo; handbook text does not automatically replace it. Conflicts require reconciliation. |
| 14 Testing and productivity | 16–17 | Unit/integration/E2E, mutation benchmark, outcome metrics, consented user study; proposed stretch targets and release gates. | Targets are proposals, not achieved results. No tests/research were run for this task. |
| 15 Originality/research | 17–18 | Named competitor research directions, dimensions and differentiation hypotheses. | No competitor feature or originality claim established by the handbook; independent research not performed here. |
| 16 Deployment/release | 18 | Local-first release, CI/CD and clean-install strategy; actual reports required. | Proposed only; no deployment, CI or release changes authorized/performed. |
| 17 Evidence/submission | 18–19 | Evidence schema, rubric mapping, demo storyboard and submission pack. | Guidance; repository evidence policies remain in force. No official score inferred. |
| 18 Budget/risks/checklist | 20 | Planning estimates, risk register and release checklist. | Prices expressly unverified; risks carried as planning inputs, not facts. |
| 19 Abstract/roadmap/next steps | 20–21 | Proposed abstract, version roadmap, name checks and immediate action sequence. | Future plan; current handbook says some project/repository/user research/implementation are pending. Reconcile against genuine current evidence. |

## Requirement classification and findings

FR-01–FR-12 and NFR-01–NFR-07 are transcribed into `REQUIREMENTS_REGISTER.md` with PDF page references. They are handbook requirements proposed for owner review, not automatically approved implementation criteria. Product modules, P0/P1/Future boundaries, MVP scope, security controls and performance thresholds retain their source classification. The repair score weights/bands and productivity/test stretch targets are explicitly proposed and uncalibrated in the source.

Material conflicts and open decisions are in `REQUIREMENTS_CONFLICT_REGISTER.md`; unresolved assumptions are in `ASSUMPTIONS_REGISTER.md`. The handbook says its architecture, modules, algorithms, requirements, schedule and acceptance targets are proposed; competition details derive from earlier owner text; visual/brand availability and exact official lifecycle stages remain open. This conflicts with treating every handbook statement as an already approved requirement. Proposed resolution: owner confirms the handbook’s authority and identifies which requirements are binding before planning/design baselines are approved.

## Prior-phase dependencies and readiness

The MNR-001.01 report and Phase 000 handover remain BLOCKED/conditional; SET-005 is now supported by an accessible owner-provided PDF copy, but source authority/completeness and formal Phase 000 acceptance are not thereby satisfied. SET-002 naming, SET-003/004 configuration, SET-012 official competition rules, SET-015 owner acceptance, and other inherited blockers remain open. The new document updates none of the Phase 000 records.

**MNR-001.02 task status: implementation prepared for human review; completion pending. Phase 001 readiness: NO-GO** until the prior-phase gate and owner decisions are resolved. The existing tracker uses MNR-001.02 for competition compliance, whereas this new prompt assigns MNR-001.02 to handbook verification and calls MNR-001.03 competition compliance. Both owner-supplied mappings are preserved; this report does not overwrite the existing mapping.

## Validation

Actual: local file metadata, SHA-256, PDF page count and full-page text extraction via `pypdf`; chapter headings found across all 21 pages; requirements IDs and proposed classifications extracted. Not performed: visual page rendering, owner authenticity/completeness confirmation, independent competition verification, implementation tests, or review approval. See `evidence/001-understand/MNR-001.02/`.
