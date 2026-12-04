# MANORAX Project Status

## Phase 000 — Project Setup & Initialization

- Overall phase status: BLOCKED from formal completion
- Product name: MANORAX (provisional under ADR-0001)
- Active task: SET-015 — Phase 000 Completion Assessment
- Last updated: 2026-12-04

## Task status

| Task | Status |
| --- | --- |
| SET-001 — Finalize identity | PARTIALLY_VERIFIED; guidelines and verification record prepared; version metadata, license approval, visual assets, and handbook review remain open |
| SET-002 — Verify brand availability | Public-source screening refreshed; owner decision accepted; official registry/platform checks and final commercial review remain open |
| SET-003 — Organize ChatGPT project | Documentation verified/prepared; interface-level project/conversation/source verification OWNER_VERIFICATION_REQUIRED |
| SET-004 — Add project instructions | Repository requirements and contract PARTIALLY_VERIFIED; ChatGPT settings OWNER_VERIFICATION_REQUIRED; handbook reconciliation pending |
| SET-005 — Upload master handbook | Blocked; original Handbook V3.0 unavailable. Interim source records prepared, handbook-dependent extraction not done. |
| SET-006 — Install development tools | In progress; partial smoke checks pass on Python 3.14; Docker Engine unavailable, Python 3.13 absent, verifier reports mandatory readiness failures; approvals and remaining checks pending |
| SET-007 — Configure Git and GitHub | PARTIALLY_VERIFIED; local Git setup and read-only remote `main` ref verified; account authentication/ownership and editor integration pending |
| SET-008 — Create public repository | PARTIALLY_VERIFIED; existing local/remote repository and `main` SHA observed; owner, visibility, metadata, security settings and publication authorization unresolved |
| SET-009 — Initialize documentation | PARTIALLY_VERIFIED; policy/source/phase documentation prepared; handbook-dependent requirements and owner approvals remain open |
| SET-010 — Create evidence structure | VERIFIED for infrastructure; historical evidence gaps remain open |
| SET-011 — Create GitHub Project | BLOCKED; local setup artifacts and public inventory prepared, Projects access and approval pending |
| SET-012 — Verify competition requirements | PARTIALLY_VERIFIED; public candidate program and separate month-long contest found, edition and detailed contest terms pending |
| SET-013 — Create brand assets | OWNER_APPROVAL_REQUIRED; editable concepts, preliminary banners and tokens prepared, final logo pending |
| SET-014 — Review initial files | PARTIALLY_VERIFIED; local review and five corrections verified, authenticated GitHub and environment gaps remain |
| SET-015 — Complete setup handover | VERIFIED (assessment scope); Phase 000 remains BLOCKED; Phase 001 CONDITIONAL_PREPARATION_ONLY |

## Accepted decision

[ADR-0001](../decisions/ADR-0001-PROVISIONAL-NAME.md) records the project owner's decision to retain MANORAX as the provisional development name. This is not legal or trademark clearance and authorizes no claim of trademark ownership.

## SET-002 open verification

The following proposed subtask identifiers supplement the master SET-002 task and remain open:

- SET-002.1 — Verify GitHub namespace.
- SET-002.2 — Verify alternative domain availability.
- SET-002.3 — Complete IP India trademark searches.
- SET-002.4 — Complete international trademark searches.
- SET-002.5 — Verify Chrome Web Store naming conflicts.
- SET-002.6 — Review similar software trademarks.
- SET-002.7 — Review final commercial naming decision.

See [BRAND_CLEARANCE_REPORT.md](BRAND_CLEARANCE_REPORT.md) and [EVD-000-002](../../evidence/000-setup/SET-002/README.md).

## SET-003 verification

The intended conversation registry and setup checklist are in [CHATGPT_PROJECT_SETUP.md](CHATGPT_PROJECT_SETUP.md) and [CHAT_REGISTRY.md](../master/CHAT_REGISTRY.md). The guides do not prove actual organization. All eleven names/memberships, settings, shared instruction access, and genuine project-list evidence remain owner verification items. See [EVD-000-003](../../evidence/000-setup/SET-003/PROJECT_ORGANIZATION_VERIFICATION.md). SET-005 remains blocked because Handbook V3.0 is unavailable.

## SET-004 verification

The supplied Master Project Instructions are integrated in `docs/master/MASTER_PROJECT_INSTRUCTIONS.md`, with repository rules in `AGENTS.md` and evidence policy in `docs/master/CODEX_EVIDENCE_POLICY.md`. The actual ChatGPT project settings have not been changed or verified. Handbook V3.0 reconciliation is pending. See [MASTER_INSTRUCTIONS_AUDIT.md](MASTER_INSTRUCTIONS_AUDIT.md) and [EVD-000-004](../../evidence/000-setup/SET-004/CONFIGURATION_RECORD.md).

## SET-005 status

The repository and supplied source record were inspected. The original Handbook V3.0 is unavailable, so version/completeness checks, architecture extraction, full MNR backlog extraction, and shared-source validation remain blocked. Interim requirements are sourced only to the owner-supplied Master Project Instructions. See [HANDBOOK_VERIFICATION_REPORT.md](HANDBOOK_VERIFICATION_REPORT.md) and [EVD-000-005](../../evidence/000-setup/SET-005/SOURCE_DISCOVERY_LOG.md).

## SET-006 status

Read-only environment inspection and partial smoke checks are recorded in [SET006_STATUS.md](SET006_STATUS.md) and [EVD-000-006](../../evidence/000-setup/SET-006/ENVIRONMENT_VERIFICATION.md). Node and SQLite checks passed; Python 3.14 needs compatibility review, required Python libraries are absent, and WSL/CIM/Docker-engine/Antigravity configuration checks are incomplete. No installs or system changes were made.

No ChatGPT sidebar settings were changed, and no commit or push was made.

## SET-007 status

Local Git configuration observations, repository-specific line-ending policy, and an isolated local smoke test are recorded in [SET007_STATUS.md](SET007_STATUS.md) and [EVD-000-007](../../evidence/000-setup/SET-007/). A read-only query verified that `origin` responds with a `main` branch ref matching local `HEAD`. The GitHub account used for any access, namespace ownership, credential helper, and Antigravity editor integration remain unverified. No production commit or push was made.

## SET-008 status

An existing local repository and configured `origin` were preserved. A read-only remote query exposed `main` at the existing local `HEAD` SHA; GitHub CLI authentication and repository settings could not be verified. Local initial README, ignore, environment-example, setup, and evidence records are prepared but remain unpublished. An existing tracked MIT `LICENSE` has no located owner approval; see [LICENSE_DECISION.md](../decisions/LICENSE_DECISION.md). SET-008 remains partially verified. See [SET008_STATUS.md](SET008_STATUS.md) and [EVD-000-008](../../evidence/000-setup/SET-008/).

## SET-009 status

The documentation inventory, audit, documentation standards, README/root policies, master reference records, decision templates, and phase scope placeholders are prepared. Internal-link, identity, source/status, and sensitive-pattern checks are recorded in [EVD-000-009](../../evidence/000-setup/SET-009/). SET-009 remains partially verified because the original Handbook V3.0, source-hierarchy confirmation, license approval, external settings, and complete downstream phase artifacts remain unavailable or pending. See [SET009_STATUS.md](SET009_STATUS.md).

## SET-010 status

Evidence infrastructure is verified under [EVD-000-010](../../evidence/000-setup/SET-010/) with central registers in `evidence/`. Historical model, prompt, and session gaps remain open; SET-005 remains BLOCKED. ID/path/provenance/security validation results are recorded in the SET-010 verification artifacts. No prior task completion, commit, or publication is inferred from the new templates.

## SET-011 status

The public repository and its issue, label and milestone inventory were inspected. Local forms, dependencies and the 15 issue drafts are ready for review. The GitHub Project, authenticated access and changes remain blocked. See [SET011_STATUS.md](SET011_STATUS.md) and [EVD-000-011](../../evidence/000-setup/SET-011/).

## SET-012 status

The candidate GeeksforGeeks × OpenAI program and its separate month-long contest are documented. The owner rubric and three deliverables remain the working baseline. Contest identity confirmation, exact rules, eligibility, dates, Codex surface and submission requirements remain open. See [SET012_STATUS.md](SET012_STATUS.md) and [EVD-000-012](../../evidence/000-setup/SET-012/).

## SET-013 status

Three concepts and their local visual proofs are ready for owner selection. Provisional banners and tokens are prepared. Final variants, approved icon exports and publication remain pending. See [SET013_STATUS.md](SET013_STATUS.md) and [EVD-000-013](../../evidence/000-setup/SET-013/).

## SET-014 status

Local history, public branch equality, inventory, security, documentation, evidence, brand assets and scripts were reviewed. Five local corrections were revalidated. Authenticated settings, live Projects and full runtime outcomes remain open. See [SET014_STATUS.md](SET014_STATUS.md), [EVD-000-014](../../evidence/000-setup/SET-014/) and [pre-handover readiness](PRE_HANDOVER_READINESS_REPORT.md).

## SET-015 status

The consolidated assessment is **VERIFIED for assessment scope** under EVD-000-015. Phase 000 remains **BLOCKED** from formal completion because mandatory source, competition, environment and owner-verification dependencies remain. Phase 001 is **CONDITIONAL_PREPARATION_ONLY** and has not formally started. SET-015 commit `136a0586a557ac7ef5a49a4337020db5357ef450` is on local `dev`; no tag or push is recorded yet. Owner acceptance and remote publication remain pending. See the [completion report](PHASE_000_COMPLETION_REPORT.md), [blockers](PHASE_000_BLOCKER_REGISTER.md), and [conditional handover](HANDOVER_TO_PHASE_001.md).
