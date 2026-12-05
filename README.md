# Manorax

**Manorax — Intelligent Self-Healing Automation Platform**

*Automate once. Evolve forever.*

> **Status:** Phase 000 — Project Setup & Initialization. This repository currently contains project documentation and setup records, not a working browser automation application.

## Project identity

- Project name: MANORAX (provisional under [ADR-0001](docs/decisions/ADR-0001-PROVISIONAL-NAME.md)).
- Display name: Manorax.
- Product philosophy: **Record. Execute. Heal. Evolve.**
- Product category: Intelligent browser automation.
- Architecture philosophy: Local-first; concrete architecture remains subject to design approval.
- Initial development version: `0.1.0-dev` (project target, not a released version).
- Target competition release: `1.0.0` (target, not published).

The supplied brand meaning is MAN (Manish), ORA (Aura, individuality and vision), A (Automation and adaptability), and X (Execution and transformation). Working visual guidance is Electric Violet `#8B5CF6`, Midnight `#0B0F19`, Graphite `#151B2B`, Inter, and JetBrains Mono. The owner selected Concept A - Elbow M on 2026-12-05 and authorized local logo/icon preparation; the resulting review assets are documented under `assets/brand/`. Original artwork rights/distribution remain unresolved, and application integration/public release has not been authorized. Trademark verification remains pending under SET-002.

MANORAX remains a provisional development name. Preliminary research and outstanding checks are recorded in the [brand clearance report](docs/phase-000-setup/BRAND_CLEARANCE_REPORT.md). No legal or trademark clearance is claimed.

## Problem and proposed solution

Working problem framing (an inference from the owner-supplied objective, not validated user research): repetitive browser tasks take time to repeat and may be brittle to maintain. Manorax proposes recording user demonstrations as reusable structured workflows, executing supported tasks deterministically, detecting supported failures, proposing controlled repairs, and checking actual outcomes.

These are product goals only. No production functionality or application behavior has been implemented or verified.

## Planned MVP capabilities

The owner-supplied objective anticipates:

1. Record user demonstrations.
2. Generate reusable structured workflows.
3. Execute supported browser tasks deterministically.
4. Detect supported failures.
5. Propose safe and controlled repairs.
6. Verify actual workflow outcomes.

Acceptance criteria, workflow contracts, supported operations, repair limits, and architecture remain pending the original Handbook V3.0 and approved design work. Optional AI integration is proposed, not required or implemented.

## Conceptual system overview

At a goal level, the intended flow is **demonstration → structured workflow → controlled execution → failure handling/repair proposal → outcome verification**. This is a conceptual summary of owner instructions, not an approved architecture, state machine, or implementation diagram. Component boundaries, extension/backend communication, persistence, permissions, and workflow schema remain undecided.

## Proposed technology stack

The owner-supplied proposal lists React, TypeScript, Vite, Tailwind CSS, shadcn/ui, React Flow, Chrome Manifest V3, Python, FastAPI, Playwright, SQLite, SQLAlchemy, Pydantic, optional OpenAI API, Pytest, Vitest, Docker, and GitHub Actions. These are proposals; production dependencies are not locked and application components are not scaffolded. See [Technology Stack](docs/master/TECHNOLOGY_STACK.md) for observed tool status and limitations.

## Development lifecycle

The owner-specified lifecycle has ten phases: 000 Setup & Initialization; 001 Understand; 002 Plan; 003 Design; 004 Build; 005 Test; 006 Review; 007 Deploy; 008 Automate; and 009 Final Submission. Phase 000 is active. Future phase documents are scope/readiness placeholders, not completed plans or evidence. See the [roadmap](docs/master/DEVELOPMENT_ROADMAP.md) and [handover protocol](docs/master/PHASE_HANDOVER_PROTOCOL.md).

## Current status and blockers

- An earlier documentation/setup snapshot exists on public `dev`; current documentation revisions are uncommitted. Phase 000 formal completion remains blocked.
- The original Manorax Complete Development Handbook V3.0 is unavailable; SET-005 is blocked. Handbook architecture, full original MNR backlog, and source-traceable acceptance criteria are not available.
- SET-008 public API review on 2026-12-04 confirmed the public repository defaults to `main`. Remote `dev` matches local committed HEAD `33e29ba`; remote `main` is `b054028`. Current uncommitted documentation changes remain local. Authenticated ownership and restricted security settings remain unverified.
- The repository contains MIT license text, but owner approval has not been located. See [license decision](docs/decisions/LICENSE_DECISION.md); do not assume it was approved.
- SET-002 brand checks, SET-003 ChatGPT Project verification, SET-004 interface settings, SET-006 environment readiness, and SET-007 GitHub identity/editor checks remain open as recorded in the [project status register](docs/master/PROJECT_STATUS.md).

## Repository structure

The following is the current documentation/setup structure; it is not an application architecture.

```text
manorax/
├── README.md
├── AGENTS.md
├── SECURITY.md
├── CONTRIBUTING.md
├── CHANGELOG.md
├── LICENSE                         # Existing MIT text; owner approval pending
├── .gitignore
├── .gitattributes
├── .env.example                    # Safe comments only; no application contract yet
├── docs/
│   ├── decisions/                  # ADR-0001 and decision templates/records
│   ├── master/                     # Governance, requirements, roadmap, risk, standards
│   ├── phase-000-setup/            # Active Phase 000 documentation
│   ├── phase-001-understand/       # Planned scope placeholder
│   ├── phase-002-plan/             # Planned scope placeholder
│   ├── phase-003-design/           # Planned scope placeholder
│   ├── phase-004-build/            # Planned scope placeholder
│   ├── phase-005-test/             # Planned scope placeholder
│   ├── phase-006-review/           # Planned scope placeholder
│   ├── phase-007-deploy/           # Planned scope placeholder
│   ├── phase-008-automate/         # Planned scope placeholder
│   └── phase-009-submission/       # Planned scope placeholder
├── evidence/
│   ├── EVIDENCE_INDEX.md
│   └── 000-setup/                 # Phase 000 task evidence and planned handover slots
└── scripts/                        # Setup/environment verification scripts only
```

The tree above summarizes the documentation areas. Additional existing paths include `assets/brand/` (provisional review materials) and `.github/ISSUE_TEMPLATE/`. No `.github/workflows/` directory is present. Future phase folders do not yet contain complete task plans, implementations, or handovers.

## Development environment and usage

The owner specifies Windows, Antigravity IDE, and OpenAI Codex. Installed tools and actual checks are recorded in [SET-006 environment records](docs/phase-000-setup/ENVIRONMENT_SETUP.md); IDE integration and several dependencies remain unverified.

There are no application installation, launch, or usage instructions because no application package exists yet. The repository is currently documentation/setup material. Do not run frontend, backend, extension, or automation commands as if implemented.

## Security principles

Protect credentials, cookies, browser profiles, authentication state, local data, and personal information. Keep browser actions structured and validated; unrestricted AI-generated browser code is prohibited. Sensitive operations require appropriate approval, and real workflow outcomes must be verified. Controls are not yet implemented. See [SECURITY.md](SECURITY.md) for reporting limits and planned security responsibilities.

## Testing and verification strategy

SET-006 contains genuine setup smoke-check results. No application unit, integration, browser automation, or end-to-end tests exist. Planned test tooling includes Pytest and Vitest, subject to design. Future tests must validate actual behavior and outcomes and record commands, results, limitations, and defects; no coverage or CI badge is claimed.

## Codex engineering method

Use the persistent repository rules in [AGENTS.md](AGENTS.md), verify task scope and sources, choose the least sufficient model/effort, preserve actual results, and hand over evidence with unresolved work. The actual Codex model and reasoning effort are recorded only when exposed; repository evidence may correctly state `NOT_EXPOSED`. Root instructions do not prove ChatGPT Project settings were changed or that instruction loading is observable.

## Competition requirements

The owner-supplied instructions list the following judging weights and deliverables; these have not been independently verified against official rules (SET-012):

| Category | Owner-supplied weight |
| --- | ---: |
| Lifecycle Coverage and Depth | 30 marks |
| Codex Capability Use and Fit | 25 marks |
| Model and Reasoning-Effort Discipline | 20 marks |
| Working Result and Engineering Craft | 15 marks |
| Problem Worth Solving and Originality | 10 marks |

The stated mandatory deliverables are a public GitHub repository with authentic history and `AGENTS.md`, a Codex Evidence Pack, and a live URL or runnable release. No live URL or runnable product release is available at this stage.

## Documentation navigation

- [Documentation Index](docs/master/DOCUMENTATION_INDEX.md)
- [Project Overview](docs/master/PROJECT_OVERVIEW.md)
- [Project Status](docs/master/PROJECT_STATUS.md)
- [Source Register](docs/master/MASTER_SOURCE_REGISTER.md)
- [Interim Requirements](docs/master/REQUIREMENTS_BASELINE.md) and [traceability](docs/master/REQUIREMENTS_TRACEABILITY_MATRIX.md)
- [Risks](docs/master/RISK_REGISTER.md)
- [Phase 000 status](docs/phase-000-setup/PROJECT_STATUS.md)
- [Evidence Index](evidence/EVIDENCE_INDEX.md)

## License

The tracked `LICENSE` file contains MIT text, but approval of that selection has not been verified. No broad open-source reuse permission is claimed by this README. See [LICENSE_DECISION.md](docs/decisions/LICENSE_DECISION.md).
