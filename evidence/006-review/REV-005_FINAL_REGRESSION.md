# REV-005 — Complete Final Application Regression Evidence

- **Task:** `REV-005` (Phase 006 — Review)
- **Date:** 2026-12-24
- **Tested Frozen Source Revision:** `34458f6` (`34458f681beab98af0398c3fad9bd280286e5850`)
- **Database Schema:** `0.2.0` (unchanged)
- **Codex Model / Effort:** Not exposed (`EVD-R01`). *(Antigravity IDE setting: `Gemini Hydrogen (Medium)`.)*
- **Handbook Limitation:** External Handbook V3.0 remains outside the repository; contents are not fabricated.

## 1. Environment & Dependency Validation
- **Python:** `Python 3.14.7`
- **Node.js / npm:** `v24.21.0` / `11.19.0`
- **`.venv` `pip check`:** `No broken requirements found.` (exit `0`)
- **Clean-Install Venv (`requirements.txt`):** Passed (`CLEAN_ENV_OK schema=0.2.0 chromium=161.0.8219.4`, exit `0`)
- **Frontend `npm ls --depth=0`:** Passed (exit `0`)

## 2. Earlier Failed Full-Suite Attempts (Preserved Honestly)
1. **`task-2508` (on `2c85c55`):** `7 failed, 226 passed, 2 skipped in 1298.14s (0:21:38)` — `OUTCOME_UNKNOWN` / timeout across `test_application_orchestrator.py` (2), `test_frontend_verified_lifecycle.py` (1), `test_functional_acceptance.py` (1), `test_integration_e2e.py` (1), `test_reliability_acceptance.py` (2).
2. **`task-2545` (on `34458f6` after `8765` teardown hardening):** `4 failed, 229 passed, 2 skipped in 1311.95s (0:21:51)` — transient timeouts in `test_api_runs.py` (1), `test_integration_e2e.py` (2), `test_ops_scripts.py` (1). Targeted rerun (`task-2557`) passed `7 passed in 155.13s`, and full sequential rerun (`task-2561`) passed cleanly.

## 3. Clean Final Sequential Regression Results (Frozen Source `34458f6`)
| Suite / Check | Command | Collected / Scope | Passed | Failed | Skipped | Duration | Exit |
|---|---|---:|---:|---:|---:|---:|---:|
| Python (`pytest`) | `.\.venv\Scripts\python.exe -m pytest tests -v -rs` (`task-2561`) | `235` | `233` | `0` | `2` | `1040.27s (17m20s)` | `0` |
| Chrome MV3 (`node`) | `node --test tests/extension/recorder.test.mjs` | `6` | `6` | `0` | `0` | `1482.36ms` | `0` |
| Frontend `typecheck` | `npm run typecheck` (`task-2574`) | `tsc --noEmit` | — | `0` | — | — | `0` |
| Frontend `lint` | `npm run lint` (`task-2574`) | `eslint .` | — | `0` | — | — | `0` |
| Frontend (`vitest`) | `npx vitest run --no-file-parallelism` (`task-2574`) | `30` (`11` files) | `30` | `0` | `0` | `158.16s` | `0` |
| Frontend `build` | `npm run build` (`task-2574`) | `dist/index.html`, `index-D1lzRb2d.css`, `index-B2RsP8FC.js` | — | `0` | — | `19.88s` | `0` |

- **Exact Python Skips (`2`):** `tests/test_artifact_security.py:151` and `tests/test_safety_matrix.py:135` (`NTV-064`: Windows unprivileged symlink restriction `WinError 1314`).
- **Distinct Final Passing Accounting:** `233` (Python) + `6` (Node) + `30` (Vitest) = **`269` distinct passing cases** (`2` skipped, `0` failed, out of `271` total distinct cases). *(Test pass count, not source-code coverage.)*
- **W-01 Lifecycle Validation:** Real Chrome MV3 extension recording (`test_integration_e2e.py`), graphical UI verified lifecycle (`test_frontend_verified_lifecycle.py`), functional acceptance (`test_functional_acceptance.py`), and Option B promoted execution (`test_api_promoted_execution.py`) all passed in `task-2561`.

## 4. Source Consistency & Next Step
- No production or test source files changed after `34458f6`; subsequent `REV-005` commits are evidence/register-only.
- **Next:** Ready for **`REV-006` (Final Engineering Review, Release-Readiness Assessment and Phase 007 Deployment Handover)**.
