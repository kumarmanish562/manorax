# Contributing to Manorax

## Project model and current scope

Manorax is a solo software engineering project. Contributions are owner-managed. The current work is Phase 000 setup and documentation; production application code is out of scope until approved phase gates and required source material are available.

Primary environment: Windows with Antigravity IDE and OpenAI Codex. Installation of application dependencies is not available yet because architecture and supported versions are pending. Do not invent application setup or run instructions.

For observed tool versions and approved setup boundaries, use [environment setup](docs/phase-000-setup/ENVIRONMENT_SETUP.md) and [smoke checks](docs/phase-000-setup/SMOKE_TESTS.md). These describe development prerequisites, not an application installation procedure.

## Task workflow

1. Confirm the active phase, task scope, source requirements, dependencies, acceptance criteria, and prior handover.
2. Inspect existing documentation and working-tree changes before editing.
3. Keep edits bounded to the authorized task. Record decisions and unresolved conflicts; do not silently reinterpret requirements.
4. Validate only what is relevant and report exact commands, outcomes, failures, and limitations.
5. Update documentation and evidence with actual results, then prepare a handover. Do not report completion from plans or placeholders alone.

## Branches and commits

Branch roles: `dev` is the shared integration branch, `main` is the accepted stable branch, and `prod` is reserved for validated, owner-approved production releases after the applicable release phase. Use short-lived branches from `dev` for bounded changes, such as `docs/phase-000-readme` or `feat/phase-004-workflow-name`. Follow [COMMIT_CONVENTIONS.md](docs/phase-000-setup/COMMIT_CONVENTIONS.md). Preserve meaningful history. Review staged paths and content; explicit owner authorization is required for commits, pushes and merges.

## Engineering, testing, and documentation

- Follow `AGENTS.md`, approved project requirements, accepted ADRs, and the source register. The original Handbook V3.0 remains unavailable; handbook-dependent implementation is blocked.
- Preserve the proposed stack and mark it proposed until design approval. Do not scaffold production frontend, backend, extension, database, or APIs during Phase 000.
- Use maintainable, deterministic code when implementation is authorized. Add tests for actual behavior and verify outcomes; do not fabricate results.
- Document purpose, provenance, status, dependencies, risks, approval, and evidence. Mark planned future-phase material incomplete.
- Select the least sufficient Codex model/effort; record actual values only when exposed. Never include credentials, private browser data, or unsanitized evidence.
- Use structured, validated browser operations only; unrestricted AI-generated browser code is prohibited.

## Review and approvals

The project owner reviews changes. Pull requests are optional and should be used only when they improve the solo workflow or are required by a verified competition rule. Obtain explicit approval for license selection, public publication, external state changes, sensitive security configuration, architecture changes, and other owner-reserved decisions. No particular review or branch-protection configuration is currently verified.

## Definition of done

A task is done only when its stated criteria are met with genuine validation, artifacts and evidence; remaining risks and dependencies are recorded; and its next handover is clear. A generated prompt, template, or plan alone does not satisfy implementation or verification criteria.
