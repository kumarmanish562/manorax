# Proposed Technology Stack

- Status: Owner-supplied proposal; final architecture/dependency approval pending.
- Source: `MASTER_PROJECT_INSTRUCTIONS.md`, §5; Handbook V3.0 unavailable.
- Do not pin production dependencies or treat this list as installed software.

| Area | Proposed technology | Status / notes |
| --- | --- | --- |
| Web interface | React, TypeScript, Vite, Tailwind CSS, shadcn/ui | Proposed; not scaffolded or compatibility-verified |
| Workflow visualization | React Flow | Proposed; architecture/use case pending design |
| Browser integration | Chrome Manifest V3 | Proposed; browser permission model pending design |
| Backend/API | Python, FastAPI, Pydantic | Proposed; no API implemented |
| Automation | Playwright | Proposed; environment availability not verified in SET-006 |
| Persistence | SQLite, SQLAlchemy | Proposed; no schema/database created |
| AI integration | Optional OpenAI API | Proposed optional integration; scope and data boundaries unapproved |
| Tests | Pytest, Vitest | Proposed; no app test suites created |
| Containerization | Docker | Proposed; Engine unavailable per SET-006 |
| CI | GitHub Actions | Proposed; workflows/settings not verified |
| Development | Windows, Antigravity IDE, OpenAI Codex | Owner-specified; installation/integration facts are recorded separately under SET-006/007 |

Use [TOOL_VERSION_REGISTER.md](../phase-000-setup/TOOL_VERSION_REGISTER.md) for observed local tools and versions. Do not confuse those observed tools with project dependencies. Resolve Python/Playwright and Docker compatibility only when source requirements and design are available. No application stack decision is made by this document.

## Historical observed local development tools (SET-006, 2026-12-03)

These are environment observations, not selected application dependencies:

| Tool | Actual observation | Classification / limitation |
| --- | --- | --- |
| Git | 2.56.1.windows.2 | Observed; local repository use passed |
| Node.js | v24.21.0 | Observed and runtime smoke check passed; not evidence React app exists |
| npm / npx | 11.19.0 | Observed via `.cmd`; PowerShell script wrappers restricted |
| Python | 3.14.7 | Observed; outside provisional 3.13 recommendation, compatibility unknown |
| Python 3.13 | No suitable runtime found | Missing; launcher checks exited 103 |
| Python package imports | FastAPI, SQLAlchemy, Pydantic, Pytest, Playwright absent | No installation attempted |
| Docker CLI / Compose | 29.9.3 / v5.7.0 | CLI version checks passed |
| Docker Engine | Unavailable at default named pipe | Configuration required; `docker version` exited 1 |
| Chrome | 158.0.8127.89 | Executable observed; extension developer mode not verified |
| Codex CLI | codex-cli 0.171.0-alpha.13.2 | Binary observed; active IDE integration/model/effort not verified |
| Antigravity | Not independently verified | Owner-specified IDE; active installation/integration not established by this register |
| GitHub CLI | Not found on PATH | Not available for authenticated GitHub checks |

Full environment and smoke-check context is in `ENVIRONMENT_SETUP.md`, `TOOL_VERSION_REGISTER.md`, and `SMOKE_TESTS.md`. Their target versions remain provisional until Handbook V3.0 is verified.


Current observations are maintained in the dated [tool register](../phase-000-setup/TOOL_VERSION_REGISTER.md), [SET-007 review](../../evidence/000-setup/SET-007/GIT_VERIFICATION.md) and [SET-008 review](../../evidence/000-setup/SET-008/REPOSITORY_VERIFICATION.md). For example, the later Codex CLI observation is 0.174.0; the historical row above is not a current version claim. No application dependency approval follows from any tool observation.
