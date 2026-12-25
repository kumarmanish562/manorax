# MANORAX — Requirements Traceability Matrix

**Document ID:** MANORAX-RTM-001 (proposed administrative label)  
**Version:** 0.1.0-draft  
**Status:** DRAFT — CONDITIONAL PLANNING; Gate B review pending  
**Owner:** Manish  
**Phase / task:** Phase 002 / MNR-005.04 (owner-supplied administrative subdivision)  
**Prepared:** 2026-12-16 (Asia/Calcutta)  
**Requirements baseline:** Not approved  
**MVP baseline:** Not approved; MNR-004.06 owner review remains pending

> This matrix records traceability candidates from the artifacts currently present in the repository. It is not an approved requirements baseline. Formal Phase 002 entry remains NOT MET / NO-GO, Phase 000 acceptance remains OPEN, Phase 001 remains open, and no implementation, product test, or phase progression is authorized by this document.

## 1. Purpose and traceability rules

The matrix links source requirements to candidate product behavior, user interactions, risks, backlog work, planned acceptance, future verification, and actual evidence. Trace links use the status of the underlying sources and must not imply that a proposed relationship or planned test has been approved or performed.

| Status | Meaning in this document |
|---|---|
| `SOURCE-RECORDED` | Identifier/text occurs in a repository source; source may still call it proposed. |
| `PROPOSED` | Candidate relationship prepared for review. |
| `CONFLICTED` | Related sources differ materially; no equivalence is asserted. |
| `MISSING` | Required source or relationship is not present/established. |
| `NOT YET DUE` | Artifact belongs to a later phase/task; no result is claimed. |
| `NOT RUN` | Verification has not been executed for this relationship. |
| `VERIFIED` | Reserved for a relationship/result supported by inspected actual evidence. No product implementation or acceptance relationship is marked VERIFIED here. |

The Handbook functional IDs `FR-01`–`FR-12` and the Phase 002 candidate IDs `FR-001`–`FR-012` are distinct namespaces. Numeric resemblance is not equivalence. `BASE-01`–`BASE-15` are interim administrative labels sourced from owner-supplied master instructions, not original Handbook or MNR IDs. `D-US-*` and `D-UC-*` are document-local review keys. `WP-*` entries are proposed work packages, not live GitHub issues. Risk IDs below are copied from the current master risk register. No control ID registry is currently established in the inspected records.

## 2. Source and artifact inventory

| Source / artifact | Actual repository state | Traceability use and limitation |
|---|---|---|
| Owner-confirmed Handbook V3.0 | External PDF verified by hash and owner-confirmed complete/authoritative 2026-12-14; text/page inspection recorded in `docs/phase-001-understand/HANDBOOK_VERIFICATION.md`; visual rendering not performed. | Source-derived FR/NFR and proposed scope references; source content itself labels many requirements and architecture proposals. |
| `docs/phase-001-understand/REQUIREMENTS_REGISTER.md` | Present; preserves 12 Handbook FR and 7 Handbook NFR summaries; all not implemented/not run and source proposals pending project approval. | Repository-local transcription and source-location index. |
| `docs/master/REQUIREMENTS_BASELINE.md` and existing `docs/master/REQUIREMENTS_TRACEABILITY_MATRIX.md` | Present; BASE-01–15 are explicitly interim labels derived from master instructions; original Handbook/MNR links not inferred. | Governance-only baseline and historical mapping state; not a substitute for source-derived requirements. |
| `docs/phase-002-plan/PRD.md` | Present; 0.1.0-draft, conditional, approval pending; problem and value hypotheses unvalidated. | Product objectives and capability groupings are provisional. |
| `docs/phase-002-plan/PART_B_SECTION_03_FUNCTIONAL_REQUIREMENTS.md` | Present; owner-supplied candidate FR-001–FR-012, draft; editing/management and structured extraction gaps recorded. | Candidate functional requirement detail; not approved. |
| `docs/phase-002-plan/PART_B_SECTION_04_NONFUNCTIONAL_REQUIREMENTS.md` | Present; Handbook-derived NFR-01–NFR-07 preserved as draft; targets unapproved; NOT_IMPLEMENTED / NOT_RUN. | Candidate quality mapping; no measured target or quality result is claimed. |
| `docs/phase-002-plan/USER_STORIES.md` | Present; D-US-001–D-US-069 document-local review keys; P0/P1/P2 remain proposals; no user research validated. | Story relationships are proposed. User need/persona claims remain hypotheses. |
| `docs/phase-002-plan/USE_CASES.md` | Present; D-UC-001–D-UC-030 document-local review keys and candidate scenario mappings. | Interaction relationships are proposed; no scenario executed. |
| `docs/phase-002-plan/PRODUCT_BACKLOG.md` | Present; conditional draft; WP-000-* through WP-009-* proposed planning units. | Backlog relationships are proposed. No live issue links or approved schedule. |
| `docs/master/RISK_REGISTER.md` | Present; 13 open/carry-forward risk rows RSK-001–RSK-013; likelihood often unknown; mitigations proposed unless stated observed. | Risk cross-references only; not a complete MNR-005.03 risk register or accepted risk baseline. |
| `docs/phase-001-understand/DEPENDENCY_REGISTER.md` | Present; DEP-001–DEP-014 current inherited statuses. | Blocker and prerequisite mapping. |
| Design, implementation, and product test records | Reconciled in `REV-004` (`2026-12-24`): Phase 003 design (`PHASE_003_APPLICATION_DESIGN.md`), Phase 004 build (`BUILD-001`–`012`), Phase 005 test (`TEST-001`–`008`), and Phase 006 review (`REV-001`–`004`) exist. | See §6 (`REV-004` Reconciliation) below; `REV-005` full regression pending after `REV-002` cleanup (`1147544`, `ea2d46b`). |
| GitHub issue/project records | Current local records state DEP-007 BLOCKED; MNR-005.02 live Project/issue mapping unverified. | No live issue number, Project item, or milestone is asserted. |

The source authority record confirms Handbook identity/authority, while `MASTER_SOURCE_REGISTER.md` still labels the proposed source hierarchy and conflict procedure pending owner confirmation. Preserve that distinction. The competition-specific requirements remain unresolved under DEP-003.

## 3. Identifier crosswalk and conflicts

### 3.1 Handbook FR to Phase 002 candidate FR

These are semantic review candidates transcribed from Section 3.5 of the Phase 002 functional requirements document. The relationship classifications are proposed and require owner review; they do not merge namespaces.

| Handbook source ID | Phase 002 candidate ID(s) | Candidate relationship | Status / open question |
|---|---|---|---|
| FR-01 recording | FR-001 | RELATED / likely refinement | Compare approved-tab scope, pause/resume, sensitive capture, and exact recording behavior. `CONFLICTED` pending semantic approval. |
| FR-02 event normalization/schema validation | FR-002 | RELATED / likely refinement | Import and validation coverage must be compared; not an exact equivalence decision. |
| FR-03 workflow CRUD/edit/archive/version | FR-002, FR-009 | SPLITS_INTO candidate | Editing/listing/archive coverage remains open; candidate FR-002/009 do not fully state all Handbook behavior. |
| FR-04 start/observe/cancel execution | FR-003, FR-011 | SPLITS_INTO candidate | Execution and monitoring concerns are separated; cancellation and resource semantics require review. |
| FR-05 output assertions | FR-007 | RELATED / likely refinement | Compare permitted extraction vs output verification; not assumed equivalent. |
| FR-06 eligible locator failure diagnosis | FR-004, FR-005 | SPLITS_INTO candidate | Failure classification and alternative discovery are separate proposed behaviors. |
| FR-07 explained repair and persisted decision | FR-006, FR-008 | SPLITS_INTO candidate | Repair proposal and approval are separated; exact fingerprints/persistence need review. |
| FR-08 repair version and rollback | FR-009, FR-010 | RELATED / split candidate | Compare validated repair persistence and restoration semantics. |
| FR-09 logs, artifact metadata, sanitized diagnostics | FR-011 | PARTIAL_MATCH candidate | FR-011 summarizes monitoring; artifact/log scope may be incomplete. |
| FR-10 local API/site permissions | FR-012 | RELATED / likely refinement | Compare origin, navigation, action, session, local API, and import boundaries. |
| FR-11 structured data extraction on allowed pages | No direct candidate | MISSING_MAPPING | CSV outcome verification is not equivalent to page data extraction. Owner scope decision required. |
| FR-12 optional scheduling and AI assistance | P1 story candidates D-US-059–D-US-060; no direct candidate FR | RELATED only | Optional status and separation from deterministic core require explicit scope and requirement approval. |

### 3.2 NFR, BASE, and task identifiers

| Identifier family | Preserved meaning | Crosswalk status |
|---|---|---|
| NFR-01–NFR-07 | Handbook-derived quality requirement parents. | Same preserved labels appear in the Phase 002 NFR draft; child clauses/targets remain proposed. |
| BASE-01–BASE-15 | Interim owner-instruction trace labels. | Source sections are documented in `REQUIREMENTS_BASELINE.md`; no original Handbook or MNR equivalence asserted. |
| MNR-001–MNR-030 | Owner-approved Handbook project work-unit labels under DEP-013; fractional IDs are organizational subdivisions. | Administrative topic-level crosswalk is approved; do not infer individual fractional IDs as Handbook task IDs or acceptance criteria. |
| SET-001–SET-015 | Supplementary Phase 000 setup tasks. | Preserve as setup task identifiers; no fabricated item-level MNR mapping. |
| MNR-004.01–MNR-005.06 | Owner-supplied Phase 002 task subdivisions in current planning materials. | Organizational planning labels; not presented as original Handbook IDs. |
| WP-* | Phase 002 backlog work-package labels. | Provisional task decomposition; relationship to canonical MNR items is not one-to-one or formally approved. |
| D-US-*, D-UC-* | Review-local keys in story/use-case drafts. | Document-local, provisional; not canonical requirement IDs or live issues. |

Other recorded requirement/task conflicts are preserved in `docs/phase-001-understand/REQUIREMENTS_CONFLICT_REGISTER.md` (HRC-001 onward). This RTM does not resolve them.

## 4. Product objective and capability mapping

Product objective keys below are local trace labels introduced for this matrix because the PRD does not yet provide a stable, approved objective-ID register. They are not canonical IDs.

| Review key | Candidate product outcome | Candidate capabilities / requirements | Source / status |
|---|---|---|---|
| RTM-OBJ-A | Capture a supported demonstration and create reusable workflow data. | Recording and workflow creation; Handbook FR-01/02; candidate FR-001/002. | PRD/FR draft; `PROPOSED`. |
| RTM-OBJ-B | Manage workflow definitions and revisions. | Workflow editing, save/version/restore; Handbook FR-03/08; candidate FR-002/009/010. | Management gap; `CONFLICTED`/`PROPOSED`. |
| RTM-OBJ-C | Execute supported workflow steps predictably and expose truthful state. | Handbook FR-04/09; candidate FR-003/011. | `PROPOSED`; execution not implemented. |
| RTM-OBJ-D | Detect eligible failures and provide bounded repair decisions. | Handbook FR-06/07; candidate FR-004/005/006/008. | `PROPOSED`; no repair control implemented. |
| RTM-OBJ-E | Confirm actual task results. | Handbook FR-05; candidate FR-007. | Oracle and data-extraction boundary unresolved; `PROPOSED`. |
| RTM-OBJ-F | Protect user data and enforce authorized operations. | Handbook FR-10 and NFR-05; candidate FR-001/008/012 and NFR-05. | `PROPOSED`; no product control verified. |
| RTM-OBJ-G | Support local-first, maintainable, reproducible engineering. | NFR-01/02/04/06/07 and BASE-01/11–13/15. | `PROPOSED`; not a quality acceptance baseline. |

The PRD has candidate objectives/outcomes but no approved stable objective IDs. The above group keys are an RTM navigation aid and should be replaced or confirmed by owner review before canonical baseline use.

## 5. Consolidated candidate traceability matrix

Every row is a review-level link. Candidate FR mappings point to `PART_B_SECTION_03_FUNCTIONAL_REQUIREMENTS.md`; Handbook IDs and page/section references point to `REQUIREMENTS_REGISTER.md` and the verified external PDF; NFR mapping points to Section 4. The listed acceptance/verification topics are planning references only.

| Source requirement | Objective | Candidate behavior / story and use-case links | Risk / control relationship | Backlog mapping | Acceptance / planned verification | Current trace status |
|---|---|---|---|---|---|---|
| Handbook FR-01; candidate FR-001 | OBJ-A, OBJ-F | D-US-001–005, D-US-050; D-UC-002–005 | RSK-009; permission/privacy constraints BASE-08–10 | WP-004-05–07; WP-005-05 | Authorized scope, ordering, pause/stop, prohibited sensitive capture; tests planned only | `PROPOSED`; not approved/implemented/tested |
| Handbook FR-02; candidate FR-002 | OBJ-A, OBJ-B | D-US-006–012, D-US-051; D-UC-006–011, D-UC-028 | RSK-010; structured input and permission constraints | WP-004-02, WP-004-08–10 | Valid/invalid schema, unsupported actions, no side effects during validation | `PROPOSED`; workflow management gap remains |
| Handbook FR-03; candidate FR-002/009 | OBJ-B | D-US-009–014, D-US-043–045; D-UC-007–011, D-UC-024 | RSK-010, RSK-013; history/integrity are proposed concerns | WP-004-09–10, WP-004-24 | Edit/list/save/version/run association and archive rules require scope reconciliation | `CONFLICTED`; coverage incomplete |
| Handbook FR-04; candidate FR-003/011 | OBJ-C | D-US-013–022, D-US-055/057; D-UC-012–014, D-UC-030 | RSK-010, RSK-011 | WP-004-11–14, WP-005-02–04 | Ordered run, truthful per-step/terminal state, cancellation and bounded behavior | `PROPOSED`; NOT RUN |
| Handbook FR-05; candidate FR-007 | OBJ-E | D-US-018, D-US-038–042; D-UC-021–023 | RSK-011; independent expected-outcome oracle is a proposed safeguard | WP-004-15–17; WP-005-06 | Missing, malformed, stale, incorrect output does not count as success | `CONFLICTED` on extraction vs outcome boundary; NOT RUN |
| Handbook FR-06; candidate FR-004/005 | OBJ-D | D-US-023–028, D-US-032; D-UC-014–016 | RSK-010/011; reject auth/network/permission failure as repair trigger | WP-004-18–19; WP-005-05 | Eligible vs ineligible failure taxonomy, ambiguity abstention | `PROPOSED`; NOT RUN |
| Handbook FR-07; candidate FR-006/008 | OBJ-D, OBJ-F | D-US-029–037; D-UC-017–020 | RSK-010; exact approval and permission separation | WP-004-20–23; WP-005-05 | Proposal bounded; no changed action before current matching human approval; rejection blocks | `PROPOSED`; NOT RUN |
| Handbook FR-08; candidate FR-009/010 | OBJ-B | D-US-043–047; D-UC-024/025 | RSK-010/013; preserve immutable history | WP-004-24–26; WP-005-06 | Prior version unchanged; restoration authorized and traceable | `PROPOSED`; semantics need design; NOT RUN |
| Handbook FR-09; candidate FR-011 | OBJ-C, OBJ-G | D-US-019–022, D-US-026, D-US-053/057; D-UC-013/023 | RSK-009/011; sanitized run/evidence records | WP-004-13–15; WP-005-06 | Run/step outcomes and diagnostics truthful and sanitized | `PROPOSED`; NOT RUN |
| Handbook FR-10; candidate FR-012 | OBJ-F | D-US-001, D-US-015/017, D-US-048–053; D-UC-001/002/009/012/015/018/020/026/028 | RSK-009/010; cross-cutting BASE-08–10 | WP-004-04, WP-004-19/21/22; WP-005-05 | Unauthorized origin/action/import/session is blocked before side effects | `PROPOSED`; no enforcement evidence |
| Handbook FR-11; no direct candidate FR | OBJ-E (conditional) | No direct candidate; D-UC-021 is outcome verification only and is not equivalent | RSK-011; extraction permission/schema controls need definition | No approved mapping; WP-004-15/16 concerns output verification only | Separate allowed-page extraction, schema and row-constraint criteria required if adopted | `MISSING_MAPPING`; owner scope decision required |
| Handbook FR-12; optional P1 candidates | OBJ-C/OBJ-D (conditional) | D-US-059/060; candidate P1 only | RSK-010; scheduler overlap and AI boundaries need separate controls | No dedicated approved WP mapping; P1 backlog treatment pending | Optional schedule/AI behavior must not weaken deterministic core or permission controls | `RELATED`; scope and requirement mapping pending |
| NFR-01 | OBJ-G | D-US-054; D-UC-029 | RSK-009; BASE-08–10 | WP-003-01/07; WP-004-01/04; WP-008-01 | Local-first/network boundary and core independence; measurable conditions not approved | `PROPOSED`; no validation |
| NFR-02 | OBJ-C, OBJ-D | D-US-017/055/057; D-UC-012/030 | RSK-010/011 | WP-003-05/06; WP-004-11–23; WP-005-07 | Bounded run/retry/cancel/restart measures pending baseline and target approval | `PROPOSED`; no benchmark |
| NFR-03 | OBJ-G | D-US-056; UI-oriented use cases | RSK-013 (schedule/quality exposure only; no accessibility incident asserted) | WP-003-09; WP-005-07 (candidate review only) | Keyboard/focus/contrast/status checks; standard/threshold not approved | `PROPOSED`; no product accessibility validation |
| NFR-04 | OBJ-G | D-US-058; D-UC-001 | RSK-005 | WP-000-03; WP-007-01–04 | Supported environment, pinned dependencies, clean install; DEP-004 IN_PROGRESS | `PROPOSED`; environment incomplete |
| NFR-05 | OBJ-F | D-US-048–053; D-UC-026/027/028 | RSK-009/010; BASE-08–10 | WP-003-07; WP-004-04/07/21; WP-005-05 | Secret, permission, unauthorized code/action negative tests; no tests run | `PROPOSED`; no product controls verified |
| NFR-06 | OBJ-B/OBJ-C/OBJ-G | D-US-021/022/037/043–047/053; D-UC-023–025 | RSK-010/011/012; evidence policy and source integrity | WP-004-13/15/24–26; WP-005-06; WP-009-02 | Relationships, version/run/approval/audit consistency; actual retention policy pending | `PROPOSED`; no product data integrity evidence |
| NFR-07 | OBJ-G | D-US-008/055–058 | RSK-005/013 (project delivery context) | WP-003-01–10; WP-004-01–28; WP-005-02/03; WP-006-01/03 | Interfaces, contracts, validation, regression and traceable decisions; criteria unapproved | `PROPOSED`; no implementation review |
| BASE-01–BASE-15 | OBJ-A–OBJ-G and project governance | See `REQUIREMENTS_BASELINE.md` and existing matrix for per-ID source sections | Applies as source governance; not a product risk/control register | SET tasks/WP-000 and later proposals where appropriate | Source review only; each BASE row needs explicit relationship-level review | `SOURCE-RECORDED`; not Handbook IDs, not approved product acceptance |

### 5.1 User story and use-case coverage summary

The current story document contains 69 temporary keys: D-US-001–058 are core/supporting candidates, D-US-059–064 optional P1 candidates, and D-US-065–069 future P2 concepts. The source itself provides an FR/NFR crosswalk in Section 9; this matrix preserves those groupings and adds no new canonical story IDs. The current use-case register contains D-UC-001–030, grouped in its document into recording, workflow generation/management, execution, failure/repair, outcome verification, history, permission/privacy, and optional-AI scenarios. Both inventories are draft candidates, not evidence of validated user needs. Persona identity is not verified; no participant findings are claimed.

### 5.2 Candidate objective-to-source view

| Objective review key | Handbook FR/NFR | Candidate FR | NFR | User stories / use cases |
|---|---|---|---|---|
| OBJ-A capture and reusable workflow | FR-01/02/03 | FR-001/002 | NFR-05/06/07 | D-US-001–012; D-UC-002–011 |
| OBJ-B workflow management and evolution | FR-03/08 | FR-002/009/010 | NFR-06/07 | D-US-009–014, D-US-043–047; D-UC-007–011, D-UC-024/025 |
| OBJ-C deterministic execution and status | FR-04/09 | FR-003/011 | NFR-01/02/04/06 | D-US-013–022/055/057; D-UC-012–014/023/030 |
| OBJ-D bounded recovery with human control | FR-06/07 | FR-004/005/006/008 | NFR-02/05/06 | D-US-023–037; D-UC-014–020 |
| OBJ-E verified outcome | FR-05; FR-11 mapping unresolved | FR-007 | NFR-02/06 | D-US-018/038–042; D-UC-021/022 |
| OBJ-F privacy, safety, permissions | FR-10 | FR-001/008/012 | NFR-01/05/06 | D-US-001/015/017/033–037/048–053; D-UC-026–028 |
| OBJ-G local-first quality/reproducibility | NFR-01–07 | Cross-cutting | NFR-01–07 | D-US-054–058; D-UC-001/029 |

## 6. Risk, safety, and control traceability

The current `docs/master/RISK_REGISTER.md` contains RSK-001–RSK-013. The most directly related product risks are RSK-009 (sensitive browser data), RSK-010 (unsafe/unintended workflow or repair action), and RSK-011 (unspecified outcome verification). RSK-005 concerns incomplete environment readiness; RSK-012 concerns divergence between local/reviewer-facing repository state; RSK-013 concerns unresolved prior-phase/source/competition blockers. These are existing register statements, not new findings from this task. The remaining risk rows concern project governance, brand, license, competition, or evidence and are not silently assigned to product FRs.

The following controls are requirement-derived candidate constraints, not assigned CTRL IDs and not verified implementations:

| Candidate control statement | Requirement sources | Risk connection | Planned negative verification |
|---|---|---|---|
| Restrict capture to explicitly authorized scope and exclude disallowed sensitive values before persistence. | Handbook FR-01/10, NFR-05; candidate FR-001/012; BASE-09/10. | RSK-009. | Out-of-scope tab, prohibited field, and sensitive-value persistence cases; NOT RUN. |
| Execute only validated structured workflows and supported operations; reject arbitrary generated code. | BASE-08; candidate FR-002/003/012; NFR-05. | RSK-010. | Invalid schema/action and arbitrary-code payload rejection; NOT RUN. |
| Enforce origin/action/session permissions before side effects. | Handbook FR-10, NFR-05; candidate FR-012. | RSK-010. | Unauthorized origin, navigation, import, action, missing/revoked permission; NOT RUN. |
| Do not execute a changed target before fresh, specific, matching human approval; approval cannot expand permissions. | Handbook FR-07; candidate FR-006/008/012. | RSK-010. | Missing/rejected/stale/duplicate/mismatched approval; verify no protected side effect; NOT RUN. |
| Report success only after independent expected-outcome verification. | Handbook FR-05; candidate FR-007/011; BASE-07. | RSK-011. | Missing/malformed/stale/incorrect output and false-success guard; NOT RUN. |
| Preserve workflow history and link each run/decision to the applicable revision. | Handbook FR-03/08/09; candidate FR-009/010/011; NFR-06. | RSK-010/011. | History mutation, stale proposal, and run/version association checks; NOT RUN. |

No explicit `CTRL-*` register exists in the inspected sources, so control references remain descriptive until a controlled identifier set is separately adopted. The eight `SO-*` identifiers mentioned in the task attachment are not present as an authoritative repository register and are not adopted here.

## 7. Backlog, issue, design, implementation, test, and evidence links

| Lifecycle layer | Current trace target | State |
|---|---|---|
| Planning tasks | `PRODUCT_BACKLOG.md` WP-000-* to WP-009-* proposals; detailed build/test mappings cited in Section 5. | `PROPOSED`; scope, estimates, and schedule not approved. |
| Canonical Handbook task | MNR-001–MNR-030 work-unit register and DEP-013 approved administrative crosswalk. | Source unit labels/overall crosswalk accepted; fractional task titles remain organizational and individual task evidence stays separately tracked. |
| GitHub issue/Project item | No current issue references are recorded for these candidate WPs; MNR-005.02 reports DEP-007 BLOCKED and live mapping unverified. | `MISSING`; do not fabricate issue numbers or create issues here. |
| Design artifact | Phase 003 README placeholder and design tasks are future work. | `NOT YET DUE`; architecture not approved by this RTM. |
| Implementation component/code | No implementation-to-requirement mapping is asserted by this planning task. | `NOT YET DUE` / `NOT VERIFIED`. |
| Acceptance criteria | Candidate conditions appear in the FR/NFR and story/use-case drafts; dedicated MNR-005.05 is next. | `PROPOSED`; canonical IDs/thresholds not approved. |
| Test case and result | No product acceptance executions or product test results established. | `NOT RUN`; planned negative coverage is not executed coverage. |
| Evidence | Existing source/evidence paths are cited in parent records; no RTM-specific product result evidence exists. | Planning-source references only; no passed product outcomes. |
| Commit/release | Current repository revision at inspection: `33ecb619a24a5f671d178941a05aec584e74db5e` on local `dev`, per `git log`; this RTM change is uncommitted. No release relationship. | No new commit or release exists. |

## 8. Coverage metrics and gap analysis

Percentages are intentionally withheld because there is no approved requirements denominator, no approved crosswalk, and no implemented/accepted test-result set. The counts below describe inspected draft inventories only.

| Inventory / metric | Observed input | Valid conclusion |
|---|---:|---|
| Handbook-derived parent functional requirements | 12 (FR-01–FR-12) | All 12 appear in the source register; source calls them proposed; project approval pending. |
| Phase 002 candidate functional requirements | 12 (FR-001–FR-012) | All 12 appear in Section 3; candidate and unapproved. |
| Handbook-derived parent NFRs | 7 (NFR-01–NFR-07) | Preserved in requirements register and Section 4; targets unapproved. |
| BASE administrative labels | 15 (BASE-01–BASE-15) | Source-located against Master Project Instructions; not original Handbook IDs. |
| Story review keys | 69 (D-US-001–D-US-069) | Present in user-story draft; all provisional, with optional/future items separately marked. |
| Use-case review keys | 30 (D-UC-001–D-UC-030) | Present in use-case draft; all proposed. |
| Master risk rows | 13 (RSK-001–RSK-013) | Present in master register; status/content inherited, not reassessed as complete risk inventory. |
| Explicit control ID coverage | 0 established IDs in inspected register | Descriptive control relationships only; do not report CTRL coverage. |
| Live GitHub issue coverage | 0 verified references in this RTM | DEP-007 BLOCKED; zero mapping cannot be interpreted as zero existing remote issues. |
| Approved implementation coverage | Unknown / none established | No percentage valid. |
| Executed acceptance coverage | Unknown / NOT RUN for this product baseline | No percentage valid. |
| Evidence-backed passed coverage | None established for these candidate product requirements | No percentage valid. |

### Open traceability gaps

1. Approval and reconciliation of Handbook FR/NFR status and owner-supplied candidate specifications.
2. Semantic decisions for the FR crosswalk, especially workflow CRUD/edit/archive/version, cancellation, structured extraction, run artifacts, and optional scheduling/AI.
3. Workflow management behavior is proposed in stories/use cases/backlog but incompletely specified by candidate FR-002/009.
4. Handbook FR-11 structured page extraction has no direct candidate FR; CSV outcome verification is distinct.
5. Product objectives and capability identifiers lack an approved stable register; local OBJ group keys here are provisional.
6. Persona/story evidence remains hypothetical; no founder problem or participant findings verified.
7. No completed MNR-005.03 task-specific risk/control mapping exists; current master risk register is a carry-forward list, not a full risk/control inventory.
8. No approved `CTRL-*` or safety override (`SO-*`) source register exists in the inspected repository.
9. No approved acceptance/test catalog; test IDs and numeric quality targets remain pending MNR-005.05/owner decisions.
10. No actual issue/Project mapping; DEP-007 remains BLOCKED.
11. No approved Phase 003 design, Phase 004 implementation, Phase 005 product test, Phase 007 release, or Phase 009 submission relationship.
12. Formal Phase 000 acceptance and Phase 001 exit remain unresolved; formal Phase 002 entry is NO-GO.

### Orphan review

An item without a direct FR link is not automatically an orphan. Governance and evidence work may trace to a phase gate, BASE source, MNR work unit, dependency, or quality requirement. Candidate orphan candidates for owner/task review are: Handbook FR-11; optional Handbook FR-12; D-UC-007/008/011 workflow management detail; any WP without an approved canonical parent mapping; and future evidence placeholders without actual result artifacts. No artifact was deleted or marked invalid.

## 9. Traceability change control and later-phase maintenance

For any changed requirement or relationship: identify the controlling source and its approval state; preserve the prior identifier and wording; assess affected product objective, FR/NFR, stories/use cases, risks/controls, backlog tasks, design, code, acceptance, tests, evidence and release; obtain the applicable owner approval; update the source of truth and this matrix; and run structural plus semantic review. Do not silently replace approved text or count proposed links as approved coverage.

Phase maturity rules:

- Phase 002: planned/proposed relationships only.
- Phase 003: link actual approved design artifacts after they exist.
- Phase 004: link actual implementation files/changes after implementation and review.
- Phase 005: link executed test IDs, environment, outputs, failures/skips, and authentic evidence.
- Phase 006–009: link actual review dispositions, runnable release, automation runs, and submission evidence only when verified.

## 10. Inherited dependencies and approvals

Preserve `DEP-001`–`DEP-014` exactly as governed by `docs/phase-001-understand/DEPENDENCY_REGISTER.md`. Important RTM effects include: DEP-001 resolved for source identity/authority but requirements conflicts remain; DEP-002 OPEN; DEP-003 OPEN; DEP-004 IN_PROGRESS; DEP-005 PARTIALLY_VERIFIED; DEP-006 OWNER_VERIFICATION_REQUIRED; DEP-007 BLOCKED; DEP-008 OPEN; DEP-009 scoped owner approval only; DEP-010 OPEN; DEP-011 PARTIALLY_VERIFIED; DEP-012 OPEN; DEP-013 owner-approved administrative MNR crosswalk with task-level conflicts preserved; DEP-014 OPEN. This summary does not supersede the dependency register.

No requirement approval, MVP freeze, schedule approval, risk acceptance, GitHub write, implementation authorization, test acceptance, Git operation, or phase progression is implied by this draft. The owner must review the matrix and separately decide disputed product scope and semantic crosswalks. The reusable approval-message attachment does not substitute for the Gate B review of this actual file.

## 11. Acceptance assessment and task disposition

| Area | Status |
|---|---|
| Actual local source inventory and current status check | PASS for inspected repository files; source-level limitations retained. |
| Historical identifiers and owner-approved administrative MNR mapping | PASS for preservation; semantic FR crosswalk remains proposed. |
| Product objective/capability, FR/NFR, story/use-case relationships | PARTIAL — review mappings prepared; no approved baseline. |
| Risk/control and safety mapping | PARTIAL — existing risks mapped at descriptive level; no authoritative control/SO register. |
| Backlog task mapping | PARTIAL — proposed WP references; no canonical one-to-one MNR or live issue mapping. |
| Design/implementation/test/evidence/release mappings | NOT YET DUE / NOT RUN; no fabricated links. |
| Coverage arithmetic | PASS for counts of source inventories; percentage coverage NOT CALCULATED due invalid/unapproved denominators. |
| Structural validation | To be recorded after authoring; run only documentation/link and diff checks. |
| Semantic validation | PARTIAL; owner decision required for conflicts and missing mappings. |
| Owner approval | PENDING — Gate B review. |
| Formal Phase 002 readiness | NOT MET / NO-GO. |

**Task disposition:** RTM DRAFT PREPARED — OWNER REVIEW PENDING; traceability gaps identified. This is not formal MNR-005.04 closure or Phase 002 completion.

## 12. MNR-005.05 handover

MNR-005.05 may use this draft to prepare test acceptance specifications, subject to owner review and actual requirement reconciliation. Preserve Handbook FR-01–FR-12 versus candidate FR-001–FR-012; NFR-01–NFR-07 are proposed; BASE IDs remain administrative; D-US/D-UC keys remain document-local. Prioritize candidate negative tests for unauthorized origin/action/import, invalid workflow, secret capture, missing/rejected/stale/mismatched approval, ambiguous repair, incorrect/missing/malformed/stale outcome, cancellation/interruption, and immutable history. All are planned only and NOT RUN. Structured extraction (Handbook FR-11) remains a scope/mapping decision; do not silently absorb it into CSV verification. DEP-001–014 and Phase 000/001 gates remain governed by their registers. No test run, issue creation, architecture decision, implementation, commit, push, or automatic execution of MNR-005.05 is authorized by this handover.

## 13. Evidence and Codex activity

- Prompt: owner-supplied MNR-005.04 task brief in the current conversation; companion reusable approval-message attachment used only to interpret routine documentation authorization and Gate B boundary.
- Date: 2026-12-16 (Asia/Calcutta).
- Model/reasoning effort: NOT_EXPOSED / NOT_EXPOSED.
- Capabilities actually used: PowerShell repository inspection, `rg` searches, Git read-only status/log, Markdown authoring and documentation validation.
- Files inspected: `AGENTS.md`; master source, requirements, risk, dependency, backlog and documentation-index records; Phase 001 requirement/conflict/dependency records; Phase 002 PRD, functional/NFR drafts, use cases, stories, backlog and README; task brief and approval-message attachment.
- Files changed: this RTM, Phase 002 README, master documentation index, and `evidence/CODEX_USAGE_LOG.md`.
- Product/application tests: NOT RUN (not relevant to a planning document).
- GitHub changes, Git stage/commit/push: NOT RUN.
- Commit SHA for this work: none; changes are uncommitted.
- Limitations: no external research, authenticated Project inspection, actual user research, phase handover re-approval, product implementation, product tests, or owner decision on this draft.



## 6. `REV-004` Implementation & Acceptance Reconciliation (`2026-12-24`)

*(Historical Phase 002 draft rows above are preserved verbatim. This section maps approved P0 W-01 scope to actual Phase 004–006 implementation and validation evidence. Verified on frozen `REV-005` source `34458f6`: `233` Python + `6` Node + `30` Vitest = `269` distinct passing cases, `2` Windows symlink skips.)*

| Req ID | Implementation Path | Primary Test Evidence | Status (`REV-004`) | Remaining Gap / Note |
|---|---|---|---|---|
| `FR-001` | `extension/`, `manorax/schemas.py` | `recorder.test.mjs`, `test_extension_integration.py`, `test_integration_e2e.py` | `PASS` | Bounded to W-01 4-event capture |
| `FR-002` | `manorax/generator.py`, `manorax/api/routers/workflows.py` | `test_schemas.py`, `test_generator.py`, `test_api_workflows.py`, `workflow-import.test.tsx` | `PASS` | Arbitrary step editing (`P0-03`/`D-UC-008`) unresolved/deferred |
| `FR-003` | `manorax/executor.py`, `orchestrator.py`, `execution_worker.py` | `test_execution_worker.py`, `test_application_orchestrator.py`, `test_api_runs.py`, `executions.test.tsx` | `PASS` | Bounded to W-01 allowlist |
| `FR-004` | `manorax/failure_detection.py` | `test_failure_detection.py`, `test_api_runs.py` | `PASS` | Supported preflight failures |
| `FR-005` | `manorax/repair.py`, `repair_service.py` | `test_repair.py`, `test_repair_service.py`, `test_api_repairs.py` | `PASS` | `REP-R01` in-process discovery note |
| `FR-006` | `manorax/repair.py`, `manorax/api/routers/repairs.py` | `test_api_repairs.py`, `repairs.test.tsx` | `PASS` | W-01 V1-to-V2 only |
| `FR-007` | `manorax/verifier.py`, `verification_service.py` | `test_verifier.py`, `test_verifier_security.py`, `test_outcome_integration.py`, `test_api_verification.py`, `verification.test.tsx` | `PASS` | Independent CSV oracle |
| `FR-008` | `manorax/approval.py`, `repair_service.py` | `test_approval.py`, `test_durable_approval.py`, `test_reliability_acceptance.py`, `repairs.test.tsx` | `PARTIAL` | `REP-UI-R01` live UI restart unautomated |
| `FR-009` | `manorax/revision_service.py`, `manorax/authorization.py` | `test_revision_service.py`, `test_api_revision_management.py`, `test_api_promoted_execution.py`, `revisions.test.tsx` | `PASS` | `REV-MNT-01` fixed in `ea2d46b` |
| `FR-010` | `manorax/revision_service.py`, `manorax/api/routers/revisions.py` | `test_security_test003.py`, `test_functional_acceptance.py`, `revisions.test.tsx` | `PASS` | Mandatory CAS binding (`REV-R01`) |
| `FR-011` | `manorax/api/routers/audit.py`, `frontend/src/` | `test_api_audit.py`, `job-polling.test.tsx`, `audit.test.tsx`, `app.test.tsx` | `PASS` | Redacted append-only audit |
| `FR-012` | `manorax/api/security/`, `artifact_service.py`, `authorization.py` | `test_api_security.py`, `test_authorization.py`, `test_safety_matrix.py`, `test_api_artifacts.py`, `artifacts.test.tsx` | `PARTIAL` | `NTV-064`, `ART-R01`, `ART-R04` open |
| `NFR-01` | `manorax/` (zero runtime AI deps) | `test_runtime_independence.py`, `test_network_isolation.py` | `PASS` | — |
| `NFR-02` | `execution_worker.py`, `store.py` | `test_reliability_acceptance.py` | `PARTIAL` | `EXE-R01`, `EXE-R02`, `REV-REL-01` open |
| `NFR-03` | `frontend/src/` | `test_frontend_usability.py` (`45/45` viewport checks) | `PARTIAL` | Full WCAG 2.2 AA (`DEP-010`) open |
| `NFR-04` | `requirements.txt`, `scripts/start-local.ps1` | `test_ops_scripts.py`, `pip check` | `PARTIAL` | `REV-DEP-01` (`REV-005` blocker) |
| `NFR-05` | `manorax/api/security/`, `artifact_service.py` | `57 passed, 2 skipped` (`REV-003`) | `PARTIAL` | `ART-R01`, `ART-R04`, `NTV-064`, vuln scan `NOT RUN` |
| `NFR-06` | `manorax/database.py`, `db_models.py`, `store.py` | `test_api_audit.py`, `test_database_migration.py`, `test_persistence_integration.py` | `PASS` | Schema `0.2.0` |
| `NFR-07` | `manorax/`, `frontend/src/` | `233` Py + `6` Node + `30` Vitest, `typecheck`, `lint`, `vite build` | `PASS` | Verified on frozen `34458f6` |
