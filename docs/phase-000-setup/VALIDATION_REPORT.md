# Phase 000 Validation Report

This report consolidates recorded checks and fresh SET-015 read-only checks. Historical outcomes are attributed to their cited records and are not represented as reruns.

| Scope | Actual result | Evidence / limits |
|---|---|---|
| Git state | Current branch `dev`; HEAD `33e29ba66b0fc56dde368189e8e18b895d4faf76`; cached `origin/dev` matches. Local/cached `main` remains `42d8b99cedf8cb79c40be1048024749c39593634`, conflicting with prior live `main=b054028...` | Current SET-015 capture; SET-007/008 public readback dated 2026-12-04; current live read unavailable |
| Git integrity | `git fsck --strict --no-reflogs --no-dangling` passed (exit 0) | Local object integrity only |
| Diff whitespace | Current `git diff --check` and cached equivalent passed (exit 0); Git emitted line-ending normalization warnings | SET-015 continuation; working tree contains previously existing uncommitted work as well as assessment edits |
| Runtime | `node --version` v24.21.0; `npm.cmd --version` 11.19.0; Python 3.14.7; Git 2.56.1.windows.2 | Fresh, version checks only; npm PowerShell shim was blocked by execution policy, `.cmd` succeeded |
| SQLite | Python SQLite 3.50.4; in-memory `select 6*7` returned 42 | Fresh, no app database |
| Environment gates | Docker CLI exists, daemon previously failed; WSL access denied; Playwright absent/not run; proposed Python packages absent | Historical SET-006/014 evidence; not rerun during SET-015 |
| Handbook (2026-12-05 snapshot) | No named Handbook V3.0 file in repository inventory at that snapshot | Later owner confirmation and matching SHA-256 on 2026-12-14 verified an external complete/authoritative copy; shared-source/setup acceptance remains open |
| Remote | Fresh `git ls-remote --heads origin main` failed to connect to github.com:443 | Network restriction, not evidence of remote absence; earlier SET-014 read is historical |

Do not interpret local integrity, static checks, or the historic public-read snapshot as full environment, security, GitHub, or phase acceptance. Detailed historical checks: [validation summary](../../evidence/000-setup/PHASE_VALIDATION_SUMMARY.md).

SET-015 continuation (2026-12-05): Markdown relative-target scan covered 272 Markdown files and found 0 broken targets; this simple path scan does not validate anchors or external URLs. The supplied Prompt_002 attachment and copy have matching SHA-256 `B9C65FAABBE9B6505ACFDC544FE1059E9DFCBDCBE4F3D389E75929B0595AB9D1`. Current JSON evidence capture parsed successfully. No application tests were run; the assessment did not implement application functionality.

## DEP-004 Gate A validation refresh — 2026-12-13

Before the approved documentation updates, tracked files were clean; the only untracked item was the pre-existing DEP-013 draft. Repo branch `dev`, HEAD `6bc462f03c1246f8983b18c2b8697936c856c3ce`.

- Node v24.21.0 assertion: `NODE_OK 42`, exit 0. Python 3.14.7 in-memory SQLite query: 42, SQLite 3.50.4, exit 0. Python 3.13 launcher lookup: exit 103. `python -m pip check`: no broken requirements, exit 0, active global environment only.
- Owner-approved temporary Python 3.14.7 venv creation: exit 0. Initial pip dry-run was blocked by sandbox networking (`WinError 10013`). After authorized network escalation, `pip install --dry-run --report ... fastapi uvicorn pydantic sqlalchemy pytest playwright httpx` resolved direct and transitive metadata and exited 0. Direct versions: FastAPI 0.168.0, Uvicorn 0.56.0, Pydantic 2.14.4, SQLAlchemy 2.1.10, pytest 9.2.0, Playwright 1.66.0, HTTPX 0.29.0. No packages were installed; these are not approved production pins.
- Complete pip `Would install` candidate set (26 distributions): `Pygments==2.21.0`, `SQLAlchemy==2.1.10`, `annotated-doc==0.0.7`, `annotated-types==0.8.0`, `anyio==4.16.0`, `certifi==2026.11.20`, `click==8.5.1`, `colorama==0.4.6`, `fastapi==0.168.0`, `greenlet==3.5.6`, `h11==0.16.0`, `httpcore==1.0.9`, `httpx==0.29.0`, `idna==3.22`, `iniconfig==2.3.1`, `opentelemetry-api==1.46.1`, `packaging==26.4`, `playwright==1.66.0`, `pluggy==1.7.0`, `pydantic==2.14.4`, `pydantic_core==2.50.5`, `pytest==9.2.0`, `starlette==1.10.0`, `typing-inspection==0.4.5`, `typing_extensions==4.16.0`, `uvicorn==0.56.0`. This was a proposed install set at Gate A; Gate B installation results are recorded below.
- The temporary venv and pip report were removed after recording the resolver output; the report content is summarized above.
- `python scripts/smoke_playwright.py`: exit 1 at missing Playwright import; browser launch not reached.
- Docker CLI 29.9.3 / Compose 5.7.0 version checks succeeded; `docker version` failed to connect to the default Engine pipe, exit 1. No image/container operation.
- WSL version command reported 3.0.5.0; `wsl --status` and `wsl --list --verbose` were access denied. CIM operating system and CPU queries were access denied; hardware details and disk capacity remain unknown.
- Direct invocation of `scripts/verify-environment.ps1` was blocked by PowerShell execution policy; no bypass or policy change.
- Antigravity displayed the MANORAX workspace, AGENTS.md, and a Codex panel. No Codex operation, credentials, model selection, or effort setting was tested or recorded.
- Microsoft maps Windows build 26300 to Windows 11 26H2; [Vite](https://vite.dev/guide/) runtime minimum is met by Node 24. Python package metadata resolved for 3.14, but no installation/import/API/ORM/Pytest test occurred. Playwright and Docker prerequisites remain pending. References: [Microsoft release information](https://learn.microsoft.com/en-us/windows/release-health/windows11-release-information), [Python venv](https://docs.python.org/3.14/library/venv.html), [Playwright browser setup](https://playwright.dev/python/docs/browsers).

Result at Gate A: core runtime checks partially pass; complete application/toolchain readiness is not established. SET-006/DEP-004 remain IN_PROGRESS; BLK-04 remains open. Package installation, Chromium download, extension loading, Docker execution, system changes, and phase progression remained outside that approval.

## DEP-004 Gate B approved validation — 2026-12-13

The owner approved isolated dependency installation and a Playwright-managed Chromium download for local smoke testing. The exact 26-package candidate set listed above was installed in a disposable Python 3.14.7 venv; `pip check` and imports passed. FastAPI TestClient + Pydantic request validation and an in-memory SQLAlchemy SQLite query passed (`API_ORM_OK`). One isolated Pytest test passed (`1 passed in 0.16s`). Playwright downloaded Chromium 160.0.8195.19 and the repository's local inline-HTML smoke printed `PLAYWRIGHT_OK`. No external site, personal browser profile, production service, or project dependency manifest was used. Starlette produced a deprecation warning recommending `httpx2` for TestClient; this dependency compatibility warning remains for owner/technical review.

The venv and temporary test file were removed after execution; the Playwright-managed browser remains in the user's local cache. Python packages were not installed globally or into the repository. This does not establish application, supported-runtime, production dependency, security, or overall environment acceptance. SET-006 and DEP-004 remain IN_PROGRESS; BLK-04 and the Phase 000/001 prerequisite blockers remain open. Docker/WSL/CIM restrictions, Python 3.13 availability, PowerShell execution policy, extension readiness, hardware checks, and handbook absence remain unresolved. No formal phase progression, commit, or push occurred.
