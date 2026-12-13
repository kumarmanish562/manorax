# Phase 001 — Decision Handover

This register distinguishes owner decisions about documentation from approval of project requirements or architecture. Task IDs are owner-supplied and source mapping remains unverified.

| Ref | Decision area | Existing decision / actual status | Proposal or alternative | Evidence / rationale | Approval status and impact | Next action |
|---|---|---|---|---|---|---|
| ADR-0001 | Project name | MANORAX retained as provisional development name | None recorded | `docs/decisions/ADR-0001-PROVISIONAL-NAME.md` | Owner decision recorded; no trademark/legal clearance | Complete real checks; keep name provisional until then |
| MNR-001.04 | Charter | Draft 0.1 conditionally accepted; draft 0.2 pending | Charter text remains conditional | `PROJECT_CHARTER.md`; EVD task record | Documentation review acceptance only; no phase/scope approval | Obtain required charter review/reconciliation |
| MNR-002.03 | Target-user documents | Conditional hypotheses accepted at Gate B | Candidate segments/personas remain hypotheses | `TARGET_USER_ANALYSIS.md`; EVD-001-011 | No user validation or market decision | Validate with approved research evidence |
| MNR-002.07 | Comparison matrix | Partial documentary comparison accepted at Gate B; published | No independent numerical rating | `COMPETITOR_COMPARISON_MATRIX.md`; EVD-001-015; commit `c7f87c87d11a162bc0e4e3f12e4de7a3dc90db1b` | Accepts documentation only, not product ranking | Keep scores unknown; resolve research limitations |
| TDR-MNR-003.09 | Technical feasibility | Conditional/inconclusive, experiments pending | Keep proposed decomposition as testable hypothesis | `TECHNICAL_DECISION_RECORD.md`; EVD-001-025 | Proposed record; not architecture approval | Reconsider after accepted source/gates and actual experiments |
| MNR-003.10 | MVP | Conditional recommendation accepted at Gate B and published | Narrow local-first lifecycle; candidate W-01 | `MVP_RECOMMENDATION.md`; EVD-001-026; commit `8974ab63f92cad00250d81ff6fc244e496a8a9d3` | Scope/priorities/architecture remain unapproved | Reconcile requirements and owner scope decision |
| MNR-003.11 | Phase audit | NO-GO — DEPENDENCY BLOCKED; owner accepted audit at Gate B; published | No favorable override proposed | `PHASE_001_CLOSURE_RECOMMENDATION.md`; EVD-001-027; commits `7f57e08bb6b3af4c5319f44f1c36093b3dccef91`, `ab63c80fe0df21b45083903e4dd86d410ec5b4ce` | Audit acceptance is not phase progression | Resolve mandatory blockers and re-audit |
| Source hierarchy | Requirement authority | Hierarchy is proposed pending owner confirmation | Use current repository source-register procedure without ranking conflicting sources silently | `MASTER_SOURCE_REGISTER.md`; HRC-002/004 | Not formally approved | Owner confirms after authoritative Handbook is available |
| Technology/module boundaries | Architecture | Stack and modules are proposed; no production architecture approved | Retain proposal pending formal Design/owner approval | `TECHNOLOGY_STACK.md`; HRC-004/012–014 | No architecture decision | Do not treat listed tools as installed/selected/compatible |
| Experiment identifiers | Technical traceability | Local EXP-001–006 and task-prompt EXP-001–012 conflict | MNR-003.09 used P-EXP-001–012 aliases | `TECHNICAL_EXPERIMENT_PLAN.md`; HRC-011/015 | Crosswalk not approved; none run | Approve crosswalk before experiment run records |
| Phase closure / progression | Governance | No closure decision or Phase 002 authorization | MNR-003.11 recommends NO-GO; MNR-003.12 carries forward | Phase protocol; transition record | Pending explicit owner decision after criteria met | Do not begin Phase 002 |

No alternative is silently adopted. Decisions marked accepted at Gate B accept their stated documents only.
