# MNR-003.05 — Playwright Execution Prototype

**Status: CONDITIONAL ENGINE PREPARATION — IMPLEMENTATION BLOCKED.** This document specifies a bounded feasibility executor; it is not an implementation, approved production architecture, or evidence that any workflow ran. Phase 001 remains PLANNED/NO-GO under DEP-001/002. The MNR-003.02 fixture, MNR-003.03 Recorder and MNR-003.04 workflow generator exist only as proposed documentation. No actual workflow is available.

## Purpose and scope

Define how a future Python/Playwright prototype could independently validate structured workflow data and execute only explicitly allowlisted actions in a fresh browser context against an approved synthetic local fixture. The executor must not accept arbitrary code or treat a workflow's own origin declaration as authorization.

The executor is intended only for the W-01 synthetic report demonstration. It does not implement healing, AI instructions, retries of side-effecting actions, full CSV outcome verification (MNR-003.07), production authentication, multi-user or cloud execution, external websites, distributed runs or a dashboard. A run completion result means only that declared actions completed; it does not prove correct report content.

## Readiness and dependencies

| Prerequisite | Observed state | Effect |
|---|---|---|
| Formal Phase 001 entry and source authority | Phase 001 PLANNED/NO-GO; DEP-001 BLOCKED, DEP-002 OPEN, DEP-013 UNVERIFIED | Blocks executable prototype development and formal progression. |
| W-01 site | MNR-003.02 documentation only; no executable fixture/server | No URL, route, selector or download behavior can be inspected or validated. |
| Recorder/workflow inputs | MNR-003.03 and MNR-003.04 documentation only; no code, validator, JSON Schema or actual workflow | Cannot test real contract compatibility or end-to-end integration. HRC-012/013 remain open. |
| Python | 3.14.7 observed | Does not establish supported target compatibility. |
| Playwright Python | Package not installed in inspected Python environment | No install attempted; dependency authorization and compatible version decision remain open. |
| Browser cache | `%LOCALAPPDATA%\ms-playwright` contains `chromium-1248`, `chromium-1255`, headless-shell and support directories | Presence alone does not prove these binaries match an installed package or launch successfully; no binary was launched. |
| Pydantic / pytest | Neither installed | No installation attempted; no tests run. |

The task brief explicitly permits an engine specification and test plan when formal restrictions prohibit code. This conditional path preserves those restrictions; no implementation gate is waived.

## Proposed run architecture (not implemented)

1. **Input gate:** load one workflow JSON and a separate trusted runtime-policy document from approved paths. Reject malformed, unknown-version, oversized, extra-field, or invalid action data before launching a browser.
2. **Independent authorization:** compare every origin, navigation route, action, locator and value against local policy that is not derived from the workflow. A workflow cannot expand that policy.
3. **Run record:** allocate a new run ID and unique task-owned temporary output directory. Record workflow/policy hashes and sanitized version data. Do not reuse an existing download or overwrite an artifact.
4. **Isolated browser:** when separately authorized, launch the approved browser engine in a fresh non-persistent context with downloads enabled. Do not use the user's profile, cookies, saved credentials, browser extensions or authentication state. Install network policy before first navigation.
5. **Sequential dispatcher:** execute only action types explicitly supported by the final accepted MNR-003.04 schema and policy. Execute steps in listed order. A failure stops subsequent steps; no automatic retries, force options, locator fallback or healing.
6. **Artifact/result handling:** save an expected download inside the run directory before context teardown; validate source, status, destination and bounded size. Emit sanitized step-level results. Full CSV content verification belongs to MNR-003.07 and remains separate.
7. **Cleanup:** close context/browser in a guaranteed cleanup path; preserve only explicitly approved synthetic artifacts/results. No screenshots, traces, page dumps or credentials are retained by default.

## Runtime authorization policy

- **Origin:** exact scheme, host and port from independent approved policy. Current W-01 candidate is `http://127.0.0.1:8765`; it is not a running service. Reject redirects and navigation outside the exact allowlist.
- **Routes and parameters:** allow only routes and query parameters verified against the actual fixture. Do not trust `allowed_origins` or URLs supplied by workflow JSON as policy. Reject URL credentials, fragments, unknown query keys and path traversal.
- **Network:** default deny destinations outside the fixture origin. Install interception before navigation. Explicitly reject/handle redirects, popups, new pages, frames, WebSockets and unsupported resource loads. Routing alone is not claimed as a comprehensive security sandbox.
- **Actions:** accept only action names and action-specific fields from the final workflow schema plus independent policy. No `eval`, JS execution, shell, Python snippets, arbitrary filesystem operations or dynamic handlers.
- **Locators:** resolve only one reviewed primary locator. Use strict locator behavior; reject ambiguity. Never use `.first()`, `.last()`, `.nth()`, forced interaction or automatic alternative-locator fallback. Preserve the original locator so the future MNR-003.06 mutation remains observable.
- **Values:** allow only synthetic policy-approved values for the specific control. Reject secrets and unsupported fields before dispatch. Do not log values that may be sensitive.
- **Timeouts:** every navigation, action, download and wait has a finite policy-bounded timeout. No fixed sleeps unless a later tested requirement justifies them; no unbounded polling.
- **Side effects:** never retry a side-effecting action automatically. If an action times out after it may have happened, report an unknown outcome and stop.
- **Downloads:** use a user-approved fixed run directory and safe artifact ID/name mapping; reject path traversal, unexpected source URLs and excessive size. Save before context close. Do not assume a click or downloaded file means a correct report.

## Proposed W-01 action profile

The MNR-003.04 schema is only a proposal and HRC-013 remains open. Candidate W-01 sequence from owner-supplied examples: navigate to approved reports V1; select `2026-11` on `#report-period`; select `sales` on `#report-type`; download through the verified export control mapped to artifact `report`. Candidate actions are `navigate`, `select_option` and a policy-mapped `download`. `click`, `fill`, `wait_for` and `assert` are not executable by this profile unless the accepted workflow schema and policy explicitly add and test them. A raw click maps to download only for the exact verified export element.

The example expected artifact is `sales-2026-11.csv`; the proposed fixture says three rows, five columns and total 37,900. Those values are not reconciled to an implemented fixture and are not execution results. MNR-003.07 owns complete CSV outcome verification.

## Structured run result proposal

Record run ID, workflow ID/version/hash, policy ID/version, input classification, start/end times, overall status, ordered step results, source-event references, bounded elapsed time, artifact IDs/relative paths/hashes, sanitized failure codes and evidence references. Per-step statuses may include `pending`, `running`, `passed`, `failed`, `blocked` and `outcome_unknown`. Do not record secrets, complete page contents, cookies, raw headers, arbitrary URLs, or unredacted exception text. A failure result must identify the action/step and reason without silently continuing.

## CLI and future validation

The task's command-line interface is a proposal only; choose actual package conventions after authorization. A future `run` command should require explicit workflow, trusted policy and run-output paths, validate fully before browser launch, avoid overwriting existing output and return nonzero on validation or execution failure. A separate `validate`/dry validation command should never launch a browser.

Future validation must distinguish unit/schema tests, synthetic workflow execution, actual MNR-003.04-to-executor integration, browser/runtime security checks and MNR-003.07 content verification. Synthetic pass results cannot establish Recorder integration. Record exact versions, run denominator, workflow/policy/fixture hashes, every failure/skip and sanitized artifacts.

## Current disposition

Conditional engine documentation is prepared; code, dependency installation, tests and browser execution are blocked. Resolve Phase 001 entry prerequisites, HRC-012/HRC-013, actual fixture/Recorder/workflow contracts and supported environment before implementation. See [test plan](PLAYWRIGHT_EXECUTION_TEST_PLAN.md) and [EVD-001-021](../../evidence/001-understand/MNR-003.05/EVIDENCE_RECORD.md). Do not begin MNR-003.06 automatically.
