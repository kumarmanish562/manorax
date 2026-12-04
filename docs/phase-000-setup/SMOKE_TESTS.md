# SET-006 Smoke Test Results

Only commands actually run are reported as results. No dependency/browser/image downloads were requested or performed.

| Test | Result | Evidence / limitation |
| --- | --- | --- |
| ENV-T01 Node runtime | PASS | `node --version` → v24.21.0; `node -e "console.log('node-smoke', 2+2)"` printed `node-smoke 4`. |
| ENV-T02 Python venv creation | PASS (Python 3.14.7 only) | `python -m venv <unique temp path>` exited 0; venv interpreter reported Python 3.14.7 and exited 0; temp environment removed. Does not verify requested 3.13 runtime. |
| ENV-T03 SQLite in-memory query | PASS | Python `sqlite3` in-memory `select 6*7` returned 42; SQLite 3.50.4. |
| ENV-T04 FastAPI/SQLAlchemy/Pydantic/Pytest/Playwright imports | FAIL / dependencies absent | `find_spec` returned false for all five packages. No installation attempted. |
| ENV-T05 pip check | PASS (empty isolated venv) | Fresh temporary venv: `No broken requirements found`, exit 0; temp environment removed. Does not validate application dependencies. |
| ENV-T06 Playwright Chromium launch | BLOCKED | Playwright package and browser binary absent; downloading requires approval. |
| ENV-T07 Playwright DOM interaction | BLOCKED | Depends on Playwright and browser; not run. |
| ENV-T08 Docker hello-world | BLOCKED / NOT_RUN | Docker Engine is unreachable at the default named pipe; pulling an image would require approval. |
| ENV-T09 Codex environment inspection | PARTIAL | CLI version resolved; model, effort, sandbox, approvals, auth readiness not exposed. No Codex subtask execution attempted. |
| ENV-T10 Chrome extension readiness | PARTIAL / NOT_VERIFIED | Chrome executable found; extension developer mode and Antigravity project setup not inspected. |

Python dependency import observation command: `python -c "import importlib.util as u; print({n: bool(u.find_spec(n)) for n in ['fastapi','sqlalchemy','pydantic','pytest','playwright']})"`.

`scripts/smoke_playwright.py` is prepared but NOT_RUN because Playwright and Chromium are not installed; obtaining them requires approval.
