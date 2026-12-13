# MNR-003.02 — Controlled Local Demo Environment

**Status: CONDITIONAL FIXTURE PREPARATION — IMPLEMENTATION BLOCKED.** This file is a specification and future implementation guide; it does not describe an existing server or working website. Phase 001 remains PLANNED/NO-GO under DEP-001/002. The owner authorized safe task planning and local inspection, but the task brief itself requires checking formal restrictions before code. The [phase handover protocol](../master/PHASE_HANDOVER_PROTOCOL.md) requires readiness mode while mandatory phase-entry inputs/handover are missing. No prototype source, fixture data file, server, or test implementation was created.

## Purpose and authority

Specify a synthetic local report fixture for future browser feasibility work. The scenario is a technical demonstration only; it is not a confirmed personal workflow, user study, business report, or substitute for baseline measurements. The task IDs and exact MVP acceptance criteria are still owner-prompt administrative mappings pending DEP-013 and original Handbook reconciliation.

## Observed repository and environment

| Item | Observed state on 2026-12-12 |
|---|---|
| Repository | `M:\SpringBoot\Project\manorax` |
| Branch / commit | `dev`, `7e191b2 Add technical planning documents for MNR-003.01`; worktree clean at inspection; `dev` matched `origin/dev`. |
| Existing prototype tree | `prototypes/` not present. No prototype code was overwritten. |
| Python | 3.14.7 available. |
| Chrome | File version 158.0.8127.108 found; browser was not launched. |
| Port 8765 | `Get-NetTCPConnection -LocalPort 8765 -State Listen` reported no listener at inspection. This is a point-in-time observation only. |
| Phase / blockers | Phase 001 PLANNED/NO-GO; DEP-001 BLOCKED; DEP-002 OPEN; DEP-004 IN_PROGRESS; DEP-013 UNVERIFIED. |

See [MNR-003.01 environment evidence](../../evidence/001-understand/MNR-003.01/INSPECTION_REPORT.md) for detailed runtime/dependency limitations. A free port observation does not authorize binding a server.

## Proposed directory layout (not created)

```text
prototypes/phase-001-feasibility/
  README.md
  fixture/
    server.py
    index.html
    styles.css
    app.js
    data/synthetic-reports.csv
    expected/
      sales-2026-11.csv
      inventory-2026-11.csv
      sales-2026-12.csv
      inventory-2026-12.csv
  tests/test_fixture.py
```

This is only a proposed location. Confirm against repository conventions and the verified Handbook before creating it. No `prototypes/` directory exists now.

## Proposed service and route contract

Bind only to `127.0.0.1:8765`, never `0.0.0.0` or the repository root. The future server should map explicit routes to fixed assets and never join user input to filesystem paths. No third-party packages, cloud APIs, authentication, database or AI service are needed for this synthetic fixture.

| Route | Method | Purpose / validation |
|---|---|---|
| `/` | GET | Minimal demo landing page with link to the report fixture. |
| `/health` | GET | Fixed readiness JSON/text response; no environment or filesystem disclosure. |
| `/reports` | GET | V1 by default; accept only `v1`, `v2`, `wrong-output`, `ambiguous` variant values. |
| `/reports?variant=v1` | GET | Original report interface and `#export-csv` control. |
| `/reports?variant=v2` | GET | Mutated interface with `#download-report`; `#export-csv` must be absent. |
| `/reports?variant=wrong-output` | GET | Clearly labeled intentional negative scenario; plausible wrong category data. |
| `/reports?variant=ambiguous` | GET | Two deterministic export candidates sharing the documented candidate selector. |
| `/export?period=YYYY-MM&category=sales\|inventory` | GET | Return fixed CSV for validated period/category and selected negative variant; no caller-supplied filename/path. |
| `/assets/styles.css`, `/assets/app.js` | GET | Explicitly serve only fixture asset files. Unknown paths return 404. |

Reject unsupported methods, unknown variants, invalid periods/categories, duplicate/unknown parameters where feasible, malformed paths, traversal strings and routes not on this list. Use fixed `Content-Type`, `Content-Disposition`, encoding and CSV column order. The browser must not choose an output path. Vary output scenario through a validated fixture variant, not arbitrary file selection.

## Proposed report interface and stable selectors

Semantic HTML with accessible labels for reporting period/category, a table with headers, row count, synthetic total, current variant and status message. Keep styling lightweight.

| Element | V1/V2 stable identifier | Notes |
|---|---|---|
| Page heading | `#report-heading` | Text identifies MANORAX Demo Lab and report. |
| Period selector | `#report-period` | Choices limited to `2026-11`, `2026-12`. |
| Category selector | `#report-type` | Choices limited to `sales`, `inventory`. |
| Results table | `#report-table` | Stable structure and accessible header row. |
| Status | `#report-status` | Announces active variant and result/download status. |
| V1 export | `#export-csv` | Original locator. |
| V2 export | `#download-report` | Mutated locator; must preserve semantic action and report result. |

V2 changes only the export locator/label. No fallback locator may hide the intended V1 locator failure. Do not add shared IDs or alternate selectors that make `#export-csv` match V2.

## Synthetic source dataset

All rows are fictitious test data, not customer or financial records. Preserve record order and fixed values; never add random values or run timestamps.

```csv
report_id,period,category,region,amount
RPT-001,2026-11,sales,North,12500
RPT-002,2026-11,sales,South,9800
RPT-003,2026-11,sales,West,15600
RPT-004,2026-11,inventory,North,4200
RPT-005,2026-11,inventory,South,3500
RPT-006,2026-12,sales,North,14200
RPT-007,2026-12,sales,West,18900
RPT-008,2026-12,inventory,East,6100
```

## Independent expected CSV outputs

Maintain these expected contents as separate fixed fixtures; do not calculate test oracles by calling the production export function. Column count is 5 and record count excludes the header.

### November 2026 sales — 3 records, total 37,900

```csv
report_id,period,category,region,amount
RPT-001,2026-11,sales,North,12500
RPT-002,2026-11,sales,South,9800
RPT-003,2026-11,sales,West,15600
```

### November 2026 inventory — 2 records, total 7,700

```csv
report_id,period,category,region,amount
RPT-004,2026-11,inventory,North,4200
RPT-005,2026-11,inventory,South,3500
```

### December 2026 sales — 2 records, total 33,100

```csv
report_id,period,category,region,amount
RPT-006,2026-12,sales,North,14200
RPT-007,2026-12,sales,West,18900
```

### December 2026 inventory — 1 record, total 6,100

```csv
report_id,period,category,region,amount
RPT-008,2026-12,inventory,East,6100
```

Reconcile this source table with the approved MNR-003.01 feasibility spec before implementation. The arithmetic above is a check of the supplied synthetic values, not a runtime or export test.

## Variant contract

| Variant | Intended behavior | Independent check |
|---|---|---|
| V1 | Original export control and normal report filter/export. | CSV exactly matches fixed period/category expected fixture. |
| V2 | Mutated export locator only; same valid filters/data/export semantics as V1. | `#export-csv` absent; `#download-report` present; equivalent input results byte/record equivalent. |
| Wrong output | Return inventory rows for a November sales request while keeping a plausible CSV filename/headers. | Expected November sales fixture remains unchanged; verifier should detect wrong category/IDs/rows. |
| Ambiguous | Render two export candidates with same explicit candidate class/metadata (for example `.export-candidate`), one per labeled report region. | Querying shared candidate selector deterministically finds two elements; future repair must abstain. Avoid duplicate HTML IDs. |
| Additional negatives (optional) | Malformed, empty, missing-column CSV and simulated missing download. | Add only if needed; preserve distinct expected failure reasons. |

## Startup, use and shutdown procedure (future; not executed)

After formal implementation permission and environment readiness:

1. Confirm the chosen port is free and the exact server code binds only to loopback.
2. From the fixture directory, run the reviewed server entrypoint using the approved Python environment.
3. Request `/health`; then open `/reports?variant=v1` and `/reports?variant=v2` locally.
4. Select fixed filters; request exports; compare downloaded files with the independent expected outputs.
5. Stop only the process started for the fixture using its recorded process handle/normal interrupt; never terminate unrelated port owners.

Illustrative future command: `python .\prototypes\phase-001-feasibility\fixture\server.py`. It must not be run until the code and phase gate are authorized. This URL/command has not been exercised.

## Security constraints

- Loopback bind only; no external origins or outbound calls.
- Explicit route allowlist and fixed asset mapping; never expose `.git`, environment files, repository-root paths or unrelated files.
- Fixed synthetic data; no credentials, accounts, personal information or actual customer data.
- Strict query allowlist and fixed output filenames; reject traversal and unsupported values.
- No arbitrary JavaScript evaluation, shell execution, upload, authentication, payment or CAPTCHA behavior.
- Avoid logs that reveal machine paths or environment variables.
- Treat Python's built-in HTTP server as a local test fixture only, not production server software.

## Readiness and current task status

Implementation is blocked by formal Phase 001 PLANNED/NO-GO and unresolved DEP-001/002; DEP-004 and DEP-013 also remain open. This task's conditional authority allows documentation, not a waiver of these gates. Server code, HTML/CSS/JS, synthetic fixture files, tests, startup, browser interaction and HTTP validation were not performed. See [test plan](LOCAL_DEMO_TEST_PLAN.md), [MNR-003.02 evidence](../../evidence/001-understand/MNR-003.02/EVIDENCE_RECORD.md) and [implementation blockers](../phase-001-understand/DEPENDENCY_REGISTER.md).
