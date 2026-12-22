# Documentation Inventory — Phase 000

- Snapshot date: 2026-12-03.
- Scope: Authorized workspace root, `docs/`, `evidence/`, root instructions/policies, and setup script paths. Personal directories outside the workspace were not inspected.
- Method: File/path inventory, selective source/status content review, Git tracked/untracked status review, and existence checks. File-system modification timestamps are local metadata and are not treated as approval or source provenance.
- Classification definitions: VERIFIED means inspected for the stated limited purpose; DRAFT means repository-prepared; INCOMPLETE means required content or verification remains; BLOCKED means an unavailable prerequisite; NOT_VERIFIED means no adequate proof.

| Path | Purpose and provenance/version | Status / approval / completeness | Dependencies, corrections, and validation |
| --- | --- | --- | --- |
| `README.md` | Project overview; owner-supplied identity/objective, edited during SET-009 | DRAFT; owner instructions are source, no external approval inferred; application use/setup not applicable | Product claims labeled planned; relative links subject to link scan |
| `AGENTS.md` | Persistent repository rules; pre-existing project contract plus SET-009 supplement | DRAFT; actual Codex runtime loading NOT_VERIFIED | Source hierarchy and handbook caveat made explicit; instructions do not prove ChatGPT settings |
| `SECURITY.md` | Security handling and vulnerability reporting policy; SET-009 | DRAFT; no private contact or implemented runtime control verified | Private reporting path, threat model, retention, controls remain open |
| `CONTRIBUTING.md` | Solo-project task/change workflow; SET-009 | DRAFT; owner-managed | No app setup instructions invented; handbook/design dependencies retained |
| `CHANGELOG.md` | Unreleased change record; SET-009 | DRAFT; no release claimed | Entries limited to prepared local changes; GitHub releases unverified |
| `LICENSE` | Existing tracked MIT license text; initial commit | NOT_VERIFIED for owner approval; content inspected | Preserve pending explicit owner approval; see license decision |
| `.gitignore`, `.gitattributes`, `.env.example` | Root secret/build exclusion, line endings, safe environment placeholder | DRAFT/prepared; ignore probes and Markdown LF attributes checked | No final environment variable contract; evidence directory not ignored |
| `docs/decisions/ADR-0001-PROVISIONAL-NAME.md` | Owner decision to retain provisional project name | VERIFIED as documented decision; no legal clearance | SET-002 checks remain open; no content change in SET-009 |
| `docs/decisions/LICENSE_DECISION.md` | License status from repository inspection and owner approval gap | OWNER_APPROVAL_REQUIRED | Existing MIT text preserved; explicit owner approval missing |
| `docs/decisions/README.md`, `ADR_TEMPLATE.md` | Decision index and reusable format; SET-009 | DRAFT; template is not an accepted decision | Architecture decisions await Phase 003/owner approval |
| `docs/master/MASTER_PROJECT_INSTRUCTIONS.md` | Owner-supplied project instructions, repository copy, v1.0.0 | VERIFIED as accessible copy; ChatGPT configuration unverified | Handbook reconciliation blocked; no replacement of source |
| `docs/master/MASTER_SOURCE_REGISTER.md` | Source provenance and gaps; administrative SRC IDs | DRAFT; hierarchy is explicitly proposed | Handbook V3.0 and official competition rules unavailable |
| `docs/master/PROJECT_OVERVIEW.md` | Objective and problem framing from owner instructions | DRAFT; no architecture approval | Workflow details intentionally withheld pending source/design |
| `docs/master/PROJECT_STATUS.md` | Master summary of SET-001–015 | DRAFT summary based on existing Phase 000 records | Detailed phase status remains in `docs/phase-000-setup/PROJECT_STATUS.md` |
| `docs/master/REQUIREMENTS_BASELINE.md` | Interim BASE requirements from owner instructions | INCOMPLETE; not handbook-derived | Preserve temporary BASE IDs; Handbook V3.0 required |
| `docs/master/REQUIREMENTS_TRACEABILITY_MATRIX.md` | Interim trace rows and blocked handbook mapping | PARTIALLY_PREPARED / BLOCKED for Handbook | No original MNR mapping inferred; exact instruction sections cited |
| `docs/master/MNR_BACKLOG_REGISTER.md` | Original task register evidence | BLOCKED beyond referenced MNR-001 | Original handbook unavailable; do not infer MNR-002 onward |
| `docs/master/HANDBOOK_ARCHITECTURE_REFERENCE.md` | Handbook-dependent architecture placeholder | BLOCKED | Original source required; no architecture invented |
| `docs/master/DEVELOPMENT_ROADMAP.md` | Owner-specified ten-phase sequence | DRAFT; names/focus from supplied instructions/registry | No dates, phase completion, or detailed tasks invented |
| `docs/master/TECHNOLOGY_STACK.md` | Proposed stack with installed/verified distinction | DRAFT; stack remains proposed | SET-006 version/register and design approvals are dependencies |
| `docs/master/ENGINEERING_STANDARDS.md` | Repository standards from owner instructions | DRAFT; Handbook reconciliation pending | No architecture-specific standards approved |
| `docs/master/CODEX_EVIDENCE_POLICY.md`, `MODEL_SELECTION_POLICY.md` | Evidence/model policy from owner instructions and existing repository policy | VERIFIED as repository text; active interface settings NOT_VERIFIED | Actual model/effort only when exposed |
| `docs/master/PHASE_HANDOVER_PROTOCOL.md` | Lifecycle entry, exit, and handover process | VERIFIED as documented policy; no phase gate enforcement asserted | Handbook and owner approvals remain dependencies |
| `docs/master/CHAT_REGISTRY.md` | Intended 11 conversation names | VERIFIED as documentation; actual membership OWNER_VERIFICATION_REQUIRED | Screenshots/exports not supplied |
| `docs/master/RISK_REGISTER.md` | Central open risk record; SET-009 synthesis | DRAFT; risks remain open | Reassess from new evidence; proposed mitigations are not completed work |
| `docs/master/DOCUMENTATION_STANDARDS.md`, `DOCUMENTATION_INDEX.md` | Canonical writing/status/link policy and navigation; SET-009 | DRAFT; index links to actual/planned records | Link scan and ongoing maintenance required |
| `docs/phase-000-setup/BRAND_GUIDELINES.md` | Working identity/visual requirements from owner prompt | DRAFT/working specification; final assets pending | Brand review and SET-013 remain open |
| `docs/phase-000-setup/BRAND_CLEARANCE_REPORT.md` | Preliminary brand research | INCOMPLETE; not legal clearance | Official registry/domain/store checks remain open |
| `docs/phase-000-setup/CHATGPT_PROJECT_SETUP.md` | Intended project/conversation organization | DRAFT; UI state unverified | Owner evidence needed under SET-003 |
| `docs/phase-000-setup/MASTER_INSTRUCTIONS_AUDIT.md` | SET-004 audit | PARTIALLY_VERIFIED | Project settings and handbook reconciliation open |
| `docs/phase-000-setup/HANDBOOK_VERIFICATION_REPORT.md` | SET-005 source availability/integrity review | External source identity/integrity/completeness/authority verified 2026-12-14; shared-source access and formal setup acceptance remain open | Preserve owner/hash evidence; resolve remaining SET-005 gates and separately tracked requirement conflicts |
| `docs/phase-000-setup/ENVIRONMENT_SETUP.md`, `SET006_STATUS.md`, `SMOKE_TESTS.md`, `TOOL_VERSION_REGISTER.md`, `TROUBLESHOOTING.md` | SET-006 setup, tool, and partial smoke-check records | INCOMPLETE / IN_PROGRESS; actual outputs recorded in evidence | Compatibility, Docker Engine, dependency and restricted checks open |
| `docs/phase-000-setup/GIT_CONFIGURATION.md`, `GITHUB_AUTHENTICATION.md`, `GIT_WORKFLOW.md`, `COMMIT_CONVENTIONS.md`, `SET007_STATUS.md` | SET-007 local Git/GitHub and conventions | PARTIALLY_VERIFIED | Account/auth, namespace ownership, editor integration open |
| `docs/phase-000-setup/REPOSITORY_SETUP.md`, `REPOSITORY_SETTINGS.md`, `REPOSITORY_STRUCTURE.md`, `SET008_STATUS.md` | SET-008 existing repository review | PARTIALLY_VERIFIED | Owner, visibility, settings, MIT approval, publication open |
| `docs/phase-000-setup/PROJECT_STATUS.md` | Detailed setup task register and handovers | DRAFT/current task summary | Reconciled with SET-001–008 records; SET-009 updated in this task |
| `docs/phase-000-setup/README.md`, `phase-001...phase-009/README.md` | Phase scope/readiness placeholders based on supplied phase names/registry | Phase 000 IN_PROGRESS; later phases PLANNED/INCOMPLETE | Not task plans, implementation, or approved architecture; required inputs still apply |
| `docs/phase-000-setup/DOCUMENTATION_AUDIT.md`, `DOCUMENTATION_STANDARDS.md`, `SET009_STATUS.md` | SET-009 audit, local application of canonical standard, and status | DRAFT / PARTIALLY_VERIFIED | Final checks recorded in EVD-000-009 |
| `evidence/EVIDENCE_INDEX.md` and `evidence/000-setup/SET-001..SET-009/` | Task evidence records EVD-000-001 through EVD-000-009 | Mixed status; see each record | Evidence paths do not imply task completion; sanitized source records only |
| `scripts/verify-environment.ps1` | Setup/environment verification script | Existing script; not modified in SET-009 | Results and limitations in SET-006 evidence |

This inventory records the current audit snapshot, not a certification of every source claim. Each evidence record retains its actual limitations. See [DOCUMENTATION_AUDIT.md](DOCUMENTATION_AUDIT.md) for corrections and validation results.
