# MANORAX Repository Development Contract

## Project and lifecycle reference

- MANORAX (display name Manorax) is the provisional project name under ADR-0001. Full title: Manorax — Intelligent Self-Healing Automation Platform. Tagline: Automate once. Evolve forever.
- Intended objective: local-first browser automation that records demonstrations, produces reusable structured workflows, executes supported tasks deterministically, detects supported failures, proposes controlled repairs, and verifies outcomes. These are planned capabilities.
- Lifecycle: 000 Setup & Initialization; 001 Understand; 002 Plan; 003 Design; 004 Build; 005 Test; 006 Review; 007 Deploy; 008 Automate; 009 Final Submission. Follow the entry/exit gates in `docs/master/PHASE_HANDOVER_PROTOCOL.md`.
- Proposed technologies and their status are maintained in `docs/master/TECHNOLOGY_STACK.md`; no application architecture or dependency approval follows from that list.
- Git/contribution workflow: `CONTRIBUTING.md` and `docs/phase-000-setup/COMMIT_CONVENTIONS.md`. Select tools and Codex capabilities appropriate to the authorized task; record actual usage, results and limitations under `docs/master/CODEX_EVIDENCE_POLICY.md`.

## Authority and scope

- Follow the approved project requirements, verified Manorax Complete Development Handbook V3.0, accepted ADRs, approved phase handovers, and repository records. Report conflicts; do not silently resolve them.
- This file supplements the master governance instructions in `docs/master/MASTER_PROJECT_INSTRUCTIONS.md`. It does not replace the handbook or approve architecture changes.
- Work only within the active task and phase. Phase 000 is documentation/setup only; do not implement production functionality during Phase 000.
- Preserve the proposed technology stack unless a justified change is explicitly approved and documented.
- Do not claim a task or phase is complete without genuine evidence.

## Engineering and security

- Prefer simple, maintainable, deterministic changes and keep optional features secondary to the MVP.
- Never expose credentials, session information, or personal data. Do not place secrets in source, logs, screenshots, or evidence.
- Never execute unrestricted AI-generated browser code. Browser actions must use validated structured workflows and supported operations.
- Require appropriate user approval for sensitive operations and respect authentication and permission boundaries.
- Validate actual workflow outcomes; do not infer success from a command being issued.
- Preserve meaningful Git history. Do not publish, deploy, push, or perform sensitive external operations without appropriate authorization.

## Change and validation discipline

- Inspect relevant files and instructions before editing. Keep changes bounded to the authorized task.
- Do not silently alter approved requirements or architecture. Record significant decisions with rationale, alternatives, consequences, and approval status.
- Run only validation relevant to the requested work and report commands, results, failures, skips, and limitations accurately. Never fabricate test results.
- Distinguish proposed, drafted, implemented, tested, and verified states in documentation.
- Do not commit automatically. Record a genuine commit SHA only when a commit exists.

## Codex and evidence

- Select the least sufficient available model and reasoning effort for the task. Recommendations are not actual usage evidence.
- Record actual model and reasoning settings when exposed; otherwise write `unknown` or `not exposed`. If not run, say `not run`.
- Significant activity records should include task/phase, date, tool/model/effort, rationale, prompt reference, changed files, validation, limitations, sanitized artifacts, and commit SHA when available.
- Never fabricate research, screenshots, logs, validation, model identifiers, or commits. Follow `docs/master/CODEX_EVIDENCE_POLICY.md`.

## Phase workflow

- Verify required inputs, dependencies, scope, and acceptance criteria before execution. If a prerequisite handover or reference is unavailable, state what is missing and remain in readiness mode.
- Each phase handover records completed and incomplete tasks, artifact paths, decisions, actual validation, Codex evidence, genuine commits, risks, and the authorized next phase.
- Keep unresolved SET-002 naming checks and SET-003 project organization checks open until supported by actual evidence. MANORAX remains provisional under ADR-0001; do not claim legal clearance.

## Documentation and source controls (SET-009 supplement)

- Use `docs/master/MASTER_SOURCE_REGISTER.md` and `docs/master/DOCUMENTATION_INDEX.md` to locate source material and policy. The owner confirmed the complete, authoritative Handbook V3.0 PDF on 2026-12-14; its verified SHA-256, external location, inspection scope, and limitations are recorded in `docs/phase-001-understand/HANDBOOK_VERIFICATION.md` and `evidence/000-setup/OWNER_DECISION_CONFIRMATION_2026-12-14.md`. The PDF remains outside the repository. Never invent content, architecture, acceptance criteria, or task mappings beyond the verified source.
- The source hierarchy in the source register is explicitly proposed pending owner confirmation. When sources conflict, cite both, explain impact, preserve the conflict, and request owner clarification before changing an approved requirement.
- Treat `docs/master/REQUIREMENTS_BASELINE.md` BASE identifiers as interim administrative labels sourced from owner-supplied instructions; do not present them as original MNR or Handbook IDs. Preserve the MNR-001 reference and do not infer later MNR identifiers.
- Treat `docs/master/TECHNOLOGY_STACK.md` as a proposed stack/status record. Do not infer approval, installation, compatibility, or implementation from listing a technology.
- Keep future phase documentation labeled planned/incomplete until its inputs, approved plan, implementation, validation, and handover exist. Phase 000 is documentation/setup only.
- Use `docs/master/ENGINEERING_STANDARDS.md`, `docs/master/DOCUMENTATION_STANDARDS.md`, `SECURITY.md`, and `CONTRIBUTING.md` as repository guidance, subject to higher-authority approved requirements and handbook reconciliation.
- Update the master and Phase 000 status records only from genuine evidence. Preserve all open SET-001 through SET-015 tasks and the SET-005 handbook blocker.
- License text or repository visibility does not prove owner license approval. Preserve the `OWNER_APPROVAL_REQUIRED` state until explicit approval evidence exists.
- Do not claim ChatGPT Project settings, GitHub metadata, account identity, or automatic Codex instruction loading from repository files alone.
- Validate relative links and document status. A planned placeholder is not a completed deliverable; record `NOT_RUN`, `NOT_VERIFIED`, or `BLOCKED` accurately.
