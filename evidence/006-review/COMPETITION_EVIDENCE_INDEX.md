# MANORAX — Competition Evidence Index (Phase 006 Snapshot)

- **Updated:** 2026-12-25 (`REV-006`)
- **Branch / Baseline:** `feat/manorax-mvp` at `34458f6` (tested source) / `REV-006` closure
- **Notice:** Phases 007–009 are **PENDING**. No competition scores are predicted or awarded, and submission readiness is **NOT YET MET**.

## 1. Judging Criteria Mapping (Owner-Supplied 100-Mark Baseline)

| Criterion | Weight | Supporting Repository Evidence | Key Commits | Gaps / Next Action |
|---|---|---|---|---|
| Lifecycle Coverage & Depth | 30 | `docs/phase-000-setup/`, `docs/phase-001-understand/`, `docs/phase-002-plan/`, `docs/design/`, `evidence/004-build/BUILD-001`–`012.md`, `evidence/005-test/TEST-001`–`008*.md`, `evidence/006-review/REV-001`–`004*.md` | `226e765`..`1ee1d0c` | Phases 007–009 pending; formal gates `BLK-02/03/05/07/08`, `DEP-002` open |
| Codex Capability Use & Fit | 25 | `evidence/CODEX_USAGE_LOG.md`, `evidence/CAPABILITY_USAGE_MATRIX.md`, `evidence/004-build/`, `evidence/005-test/`, `evidence/006-review/` | `137` commits on `feat/manorax-mvp` | `EVD-R01`: plugin model/effort metadata unexposed |
| Model & Reasoning-Effort Discipline | 20 | `evidence/MODEL_DECISION_LOG.md`, `evidence/CODEX_USAGE_LOG.md` | — | `EVD-R01`: actual Codex model/effort unexposed in Phase 004–006; capture owner screenshots/logs if available |
| Working Result & Engineering Craft | 15 | `manorax/`, `frontend/`, `extension/`, `fixture/`, `scripts/`, `tests/` (`234` Python, `6` Node, `30` Vitest) | `2f5cdc4`, `87efc61`, `1147544`, `ea2d46b` | `REV-DEP-01` clean install & `REV-005` full regression pending |
| Problem Worth Solving & Originality | 10 | `docs/PROBLEM_STATEMENT.md`, `docs/phase-002-plan/PRD.md`, `manorax/authorization.py`, `manorax/verifier.py` | — | Founder task/user interviews unvalidated; bounded to W-01 MVP |

## 2. Mandatory Deliverable Readiness

| Deliverable | Status | Notes |
|---|---|---|
| Public GitHub repository (`kumarmanish562/manorax`) | `PARTIAL` (`NOT VERIFIED` live) | `BLK-05` / `BLK-12`: local branch `feat/manorax-mvp` ready; remote push/visibility check pending |
| Authentic Git commit history | `READY` | `137` authentic commits by `Manish Kumar` |
| `AGENTS.md` | `READY` | Present at repository root and enforced across phases |
| Codex Evidence Pack | `PARTIAL` | `evidence/` structured across Phases 000–006; `EVD-R01` & Phases 007–009 pending |
| Actual lifecycle evidence | `PARTIAL` | Phases 000–006 covered; Phases 007–009 pending |
| Actual model & reasoning-effort evidence | `BLOCKED` (`EVD-R01`) | OpenAI Codex plugin model/effort not exposed; owner capture required |
| Live URL or runnable release | `NOT YET CREATED` | Pending `REV-005` clean-install validation and Phase 007 deployment |
