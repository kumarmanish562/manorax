# MNR-003.02 — Local Demo Test Plan

**Status:** Conditional test specification only. Tests are not implemented or executed because executable fixture work is blocked by formal Phase 001 restrictions.

| ID | Scenario | Proposed expected result | Actual result / status |
|---|---|---|---|
| LDV-001 | Verify implementation permission | Record phase/source gates and permitted scope before code. | Phase 001 NO-GO; code implementation BLOCKED. |
| LDV-002 | Start local server | Server starts without error on approved loopback host/port. | NOT RUN — no server code. |
| LDV-003 | Verify binding | Listener address is exactly `127.0.0.1`, never wildcard/interface LAN. | NOT RUN — no server. |
| LDV-004 | V1 route/interface | V1 page and original IDs are present. | NOT RUN — no fixture. |
| LDV-005 | V2 route/interface | V2 page exposes mutated control and equivalent report filters. | NOT RUN — no fixture. |
| LDV-006 | Original locator absent from V2 | `#export-csv` count is zero; `#download-report` count is one. | NOT RUN — no fixture. |
| LDV-007 | Synthetic data determinism | Fixed source rows/order and totals remain identical across repeated exports. | NOT RUN — no exporter. |
| LDV-008 | Correct November sales CSV | Exactly five columns, three rows, expected IDs/values, total 37,900. | NOT RUN — no export. |
| LDV-009 | V1/V2 parity | Equivalent filters produce equivalent correct CSV values in both variants. | NOT RUN — no variants. |
| LDV-010 | Wrong-output negative | Plausible but wrong category rows differ from independent oracle. | NOT RUN — no variant. |
| LDV-011 | Ambiguous control negative | Documented shared selector deterministically matches two controls. | NOT RUN — no fixture. |
| LDV-012 | Invalid parameters | Unknown category/period/variant rejected with controlled 4xx response. | NOT RUN — no server. |
| LDV-013 | File isolation | Traversal/unknown paths cannot access repository or machine files. | NOT RUN — no server. |
| LDV-014 | Fixture test suite | Actual standard-library `unittest` cases execute and pass; record each result. | NOT RUN — no test code and code work blocked. |
| LDV-015 | Startup procedure | Actual start/health/stop instructions match tested behavior. | NOT VERIFIED — no server run. |
| LDV-016 | MNR-003.03 handover | Only hand over stable locators/working fixture after tests; otherwise document blocker. | BLOCKED — working fixture absent. |

Additional cases, if later approved: malformed/empty/missing-column CSV, missing download, unknown route, repeated identical export, invalid method, server shutdown and no listener after cleanup. Actual browser rendering/download behavior also needs browser validation; it is not implied by unit or HTTP checks.

## Stop conditions

Do not implement/run until formal phase restrictions are resolved and a supported environment is confirmed. Stop immediately if the server binds outside loopback, serves arbitrary paths, changes data unexpectedly, or attempts any external request. Do not terminate another process that occupies the port.
