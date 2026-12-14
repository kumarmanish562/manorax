# DEP-013 — Original MNR Task Mapping and Handbook Backlog Reconciliation

**Status:** OWNER-APPROVED ADMINISTRATIVE CROSSWALK — topic-level limitations and historical conflicts retained
**Prepared:** 2026-12-13 (Asia/Calcutta)
**Purpose:** evidence-based provisional crosswalk; not an approved backlog baseline or phase authorization.

## Decision boundary

The owner-supplied Handbook V3.0 PDF is now available and was inspected as recorded in [Handbook V3.0 Verification](../../../docs/phase-001-understand/HANDBOOK_VERIFICATION.md). Its bytes are identified there by SHA-256 `F01D0B201562021E1BC041E99BA0116CC9D843C967C77557148C4395AE912CED`. Pages 12–13 contain a day-based MNR-001–MNR-030 plan. The source calls each row a **proposed GitHub issue/work unit** and says to split as needed. This establishes that the labels appear in the supplied copy; it does not establish that the copy is authoritative, complete, approved, or the canonical project backlog.

This approved administrative crosswalk does not replace or amend approved requirements or phase scope. Its rows remain topic-level relationships between fractional organizational labels and Handbook work units. They are **not one-to-one mappings** and do not retroactively relabel prior evidence or close any phase gate.

## Owner decision — 2026-12-14

The owner approved the proposed mapping approach: treat MNR-001–MNR-030 in the confirmed Handbook as the accepted project work-unit labels and retain MNR-001.01–MNR-003.12 as organizational subdivisions for tracking. The owner approved this topic-level administrative crosswalk for traceability. Its classifications remain topic overlap, not a claim that fractional IDs occur in the Handbook or correspond one-to-one to source units. Preserve prior prompts, titles, and evidence; do not retroactively rename historical records. This decision does not approve requirements, architecture, implementation, phase completion, or progression. See [consolidated owner decision confirmation](../../../evidence/000-setup/OWNER_DECISION_CONFIRMATION_2026-12-14.md).

## Source work units in the supplied Handbook

These are concise paraphrases of the day-based plan on pp. 12–13, retaining source status as proposed work units.

| Source ID | Day | Proposed work unit (paraphrase) | Page |
|---|---:|---|---:|
| MNR-001 | 1 | Confirm rules; establish repository, charter, baseline, and AGENTS.md | 12 |
| MNR-002 | 2 | Measure personal task; research competitors; conduct consented interviews | 12 |
| MNR-003 | 3 | Test Recorder and Playwright feasibility on a local fixture | 12 |
| MNR-004 | 4 | Draft PRD, SRS, and acceptance criteria | 12 |
| MNR-005 | 5 | Create issue backlog, evidence template, Git workflow, and CI scaffold | 12 |
| MNR-006 | 6 | Define architecture and workflow schema/action dispatcher | 12 |
| MNR-007 | 7 | Define database, API, permissions, and threat model | 12 |
| MNR-008 | 8 | Prepare UI wireframes and app scaffolding | 12 |
| MNR-009 | 9 | Build MV3 recorder and approved-tab session behavior | 12 |
| MNR-010 | 10 | Normalize, export/import, and filter sensitive data | 12 |
| MNR-011 | 11 | Build Playwright worker, locators, and actions | 12 |
| MNR-012 | 12 | Add assertions, downloads, and artifacts | 13 |
| MNR-013 | 13 | Implement API CRUD, migrations, and queue | 13 |
| MNR-014 | 14 | Integrate dashboard and complete first E2E run | 13 |
| MNR-015 | 15 | Classify failures and produce diagnostics | 13 |
| MNR-016 | 16 | Discover repair candidates and fingerprints | 13 |
| MNR-017 | 17 | Rank candidates and detect ambiguity | 13 |
| MNR-018 | 18 | Add repair approval, safe validation, and monitor UI | 13 |
| MNR-019 | 19 | Add versioning/rollback; optional AI | 13 |
| MNR-020 | 20 | Prepare regression and mutation fixtures | 13 |
| MNR-021 | 21 | Test security and interrupted-run recovery | 13 |
| MNR-022 | 22 | Integrate and run E2E suite | 13 |
| MNR-023 | 23 | Conduct user testing and productivity benchmarks | 13 |
| MNR-024 | 24 | Perform Codex review and fix confirmed defects | 13 |
| MNR-025 | 25 | Review performance, security, and accessibility | 13 |
| MNR-026 | 26 | Prepare Docker/local packaging and installation guide | 13 |
| MNR-027 | 27 | Verify operation in a clean environment | 13 |
| MNR-028 | 28 | Configure CI/CD and release checks | 13 |
| MNR-029 | 29 | Prepare demo and evidence index | 13 |
| MNR-030 | 30 | Final audit, tag, public release, and submission | 13 |

## Provisional topic crosswalk

The right column identifies the closest subject matter in the proposed day-based plan, not an original-ID equivalence. The current fractional labels are owner-prompt/task-tracker labels; title and scope conflicts remain documented in HRC-001 and HRC-008–HRC-017. “No direct match” means the source plan has no distinct work unit with that precise scope; it does not mean the activity is unauthorized or unnecessary.

| Current fractional label | Current tracked title (concise) | Closest source work unit(s) | Classification |
|---|---|---|---|
| MNR-001.01 | Phase 000 handover verification | MNR-001 | Broad topical overlap only |
| MNR-001.02 | Competition compliance verification | MNR-001 (confirm rules) | Broad topical overlap; title conflict preserved |
| MNR-001.03 | Problem definition | MNR-001 / MNR-002 | Broad overlap; no one-to-one source task |
| MNR-001.04 | Project charter and documentation review | MNR-001 (charter) | Topic overlap only |
| MNR-001.05 | Personal problem definition | MNR-002 (personal task measurement) | Topic overlap only |
| MNR-001.06 | Research and evidence infrastructure | MNR-002 (research) / MNR-005 (evidence template) | Topic overlap only |
| MNR-002.01 | Personal repetitive task identification | MNR-002 | Topic overlap only |
| MNR-002.02 | Manual task baseline measurement | MNR-002 | Topic overlap only |
| MNR-002.03 | Target User Identification | MNR-002 (consented interviews) | Topic overlap; tracker/prompt title conflict remains |
| MNR-002.04 | User Research Preparation | MNR-002 (consented interviews) | Topic overlap; tracker/prompt title conflict remains |
| MNR-002.05 | Actual User Research Analysis | MNR-002 (interviews) / MNR-023 (user testing) | Topic overlap only; not evidence of research completion |
| MNR-002.06 | Competitor Research | MNR-002 (competitor research) | Direct subject overlap; not an approved identifier mapping |
| MNR-002.07 | Competitor Comparison Matrix | MNR-002 (competitor research) | Topic overlap only; source has no separate matrix work unit |
| MNR-002.08 | Market Gap Analysis | MNR-002 (competitor research) | Adjacent topic; no distinct market-gap work unit |
| MNR-003.01 | Technical feasibility planning | MNR-003 | Topic overlap only |
| MNR-003.02 | Controlled local demo environment | MNR-003 (local fixture) | Topic overlap only |
| MNR-003.03 | Browser Recorder Prototype | MNR-003 / MNR-009 | Topic overlap only |
| MNR-003.04 | Structured Workflow Generation | MNR-006 / MNR-010 | Topic overlap only |
| MNR-003.05 | Playwright Execution Prototype | MNR-003 / MNR-011 | Topic overlap only |
| MNR-003.06 | Selector Mutation and Controlled Repair | MNR-015–MNR-018 / MNR-020 | Multi-unit topic overlap only |
| MNR-003.07 | CSV Outcome Verification | MNR-012 | Adjacent outcome/artifact topic; no explicit CSV unit |
| MNR-003.08 | Negative Testing and Safety Validation | MNR-020–MNR-022 | Topic overlap only |
| MNR-003.09 | Technical Feasibility Evaluation | MNR-003 / MNR-025 | Topic overlap only |
| MNR-003.10 | Evidence-Based MVP Recommendation | MNR-004 / MNR-005 | Adjacent planning topic; no distinct MVP recommendation unit |
| MNR-003.11 | Phase Review and Evidence Audit | MNR-024 / MNR-030 | Adjacent review topic; no distinct phase audit unit |
| MNR-003.12 | Phase 001 Handover | MNR-005 / MNR-030 | Adjacent backlog/final audit topics; no explicit phase handover unit |

## Phase 000 supplementary identifiers

The source register records a supplied Phase 000 plan as saying SET-001–SET-015 **supplement MNR-001**. The full plan file is not present in the repository inventory. This supports, at most, a group-level supplemental relationship as reported by that source record. It does not support assigning any individual SET item to a particular proposed MNR-001–MNR-030 work unit. SET identifiers remain administrative setup identifiers, not original MNR IDs.

## Reconciliation findings

1. The owner-supplied PDF contains MNR-001–MNR-030 labels and a 30-day proposed work plan, but its authority/completeness remains pending in SRC-002 and the Handbook verification record.
2. The PDF explicitly frames its rows as proposed work units that may be split; it does not define a formally approved backlog schema or the current 26 fractional labels.
3. The tracker’s MNR-001.01–MNR-003.12 labels are not present as such in the supplied plan. Several current labels conflict with earlier tracker labels; preserve HRC records and historical evidence.
4. The supplied Phase 000 source says SET-001–SET-015 supplement MNR-001 at group level; no evidenced item-by-item mapping is available.
5. No mapping in this draft authorizes implementation, changes approved requirements, proves task completion, resolves Phase 000 entry/exit, or authorizes Phase 001/002 progression.

## Remaining traceability limits

- The owner approved MNR-001–MNR-030 as accepted Handbook work-unit labels and fractional labels as organizational subdivisions.
- The full Phase 000 plan cited in source records is still not present in the repository; no SET-001–SET-015 item-level mapping is inferred.
- Existing task-title conflicts in HRC-001 and HRC-008–HRC-017 remain preserved; resolve individual impacts when relevant without changing historical evidence.
- The approved crosswalk does not authorize implementation or phase progression.

## Validation and activity record

- Repository inspection: `TASK_TRACKER.md`, `TASK_REGISTER.md`, `MASTER_SOURCE_REGISTER.md`, `MNR_BACKLOG_REGISTER.md`, `DEPENDENCY_REGISTER.md`, `REQUIREMENTS_CONFLICT_REGISTER.md`, `HANDBOOK_VERIFICATION.md`, and Phase 001 review records.
- Source basis: owner-supplied PDF metadata, hash, text/page review are recorded in `HANDBOOK_VERIFICATION.md`; task descriptions above are paraphrases of pp. 12–13. No independent source research was performed for this mapping.
- Runtime model: GPT-6 family exposed by session; exact model build not exposed. Reasoning effort: not exposed.
- Tools: PowerShell and `rg` for local repository inspection; no external access or package installation.
- Validation: confirmed 30 proposed Handbook work-unit rows and 26 fractional tracker crosswalk rows; checked all relative Markdown links (0 broken); `git diff --check` passed. No tests or application behavior were run.
- Commit: none. No files staged, committed, or pushed.
- Remaining status: owner approval for the administrative crosswalk is recorded; update canonical traceability references and retain remaining individual task-title conflicts. Other phase blockers remain open.
