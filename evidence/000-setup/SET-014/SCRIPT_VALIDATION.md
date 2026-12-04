# SET-014 Setup Script and Environment Validation

| Check | Actual result |
| --- | --- |
| PowerShell parser | 0 syntax errors initially and after correction |
| Existing helper regression | Executing only the extracted `Read-Version` definition before the change returned stdout from a Node command exiting 7 |
| Corrected helper | Extracted function discarded failed stdout and still returned real Node v24.21.0. Controlled retest exited 0 |
| Python script | `ast.parse` on smoke_playwright.py passed. No package imports or browser launch |
| Node runtime | v24.21.0, runtime expression exit 0 |
| Python and SQLite | Python 3.14.7 available, not in a venv during this audit. SQLite 3.50.4 in-memory SELECT returned 1. Audit exit 0 |
| Package discoverability | fastapi, pydantic, sqlalchemy, alembic and playwright all unavailable in the current interpreter. Pillow available for asset validation |
| Docker | Context inspection exit 0 and local named pipe identified. Read-only server info exit 1, no server response |
| WSL | `wsl --status` exit -1. Status unavailable, no distribution launched |
| PowerShell runtime | Windows PowerShell 5.1.26100.9818 observed. `pwsh` not found |
| Issue forms | Previously approved temporary PyYAML 6.0.4 reused, six forms and config parsed, PR template exists. Exit 0. Rendering on GitHub unverified |

SET-006 previously recorded passing runtime/empty venv and SQLite checks, failed dependency availability and blocked Docker/Playwright readiness. That evidence is retained. The full amended verifier, functional Playwright run, browser/extension setup, Docker container workload and application tests were not run here.
