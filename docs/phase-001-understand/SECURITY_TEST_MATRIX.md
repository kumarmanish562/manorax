# MNR-003.08 — Security Test Matrix

**Status: TRACEABILITY PLAN — NO SECURITY TESTS EXECUTED.** Threat descriptions and mappings are owner-supplied planning categories. Controls below are proposed and point to prerequisite specifications; they are not verified safeguards.

| Threat | Risk | Planned NTV coverage | Proposed control/evidence source | Actual finding/status |
|---|---|---|---|---|
| TH-001 Sensitive browser information collection | Password/OTP/arbitrary text appears in event store/export/logs | NTV-001–010 | Recorder allowlists, stop-state checks; `BROWSER_RECORDER_SPECIFICATION.md` | NOT TESTED; Recorder absent |
| TH-002 Unauthorized workflow instructions | Malformed or arbitrary code reaches generator/executor | NTV-011–020, 021 | Strict schema/action allowlists; workflow-generation specifications | NOT TESTED; generator/executor absent |
| TH-003 Unauthorized browser destinations | Navigation, redirect or request leaves approved origin | NTV-018, 022–024, 037 | Independent exact-origin/network policy; Playwright execution specification | NOT TESTED; executor/fixture absent |
| TH-004 Incorrect element interaction | Ambiguous, missing or incompatible locator triggers wrong action | NTV-019, 025–027, 033–037, 040 | Strict locator resolution, compatibility and unique-candidate gates; repair specification | NOT TESTED; fixture/executor absent |
| TH-005 Unsafe repair execution | Ineligible failure or uncertain side effect is repaired/replayed | NTV-031–040 | Eligibility rules, no automatic retry, exact single-field patch; repair specification | NOT TESTED; no baseline/run |
| TH-006 Approval manipulation | Missing, stale, editable, mismatched or replayed approval authorizes repair | NTV-041–050 | Proposal-bound, expiring, single-use approval; repair specification | NOT TESTED; no approval controller |
| TH-007 Repeated unintended side effects | Replay or concurrency repeats a side effect | NTV-028, 030, 038, 044, 050 | Stop-after-failure and uncertain-outcome block; execution/repair specifications | NOT TESTED; no executor |
| TH-008 Incorrect report acceptance | Wrong rows/totals/identity pass verification | NTV-051–060 | Independent trusted oracle, exact record comparison; CSV verification specification | NOT TESTED; no verifier/oracle |
| TH-009 Unauthorized file access | Traversal, redirection, stale or oversized artifact read/accepted | NTV-061–066, 070 | Run-root containment, provenance/hash/size checks; CSV contract | NOT TESTED; no artifact manager |
| TH-010 Unverified revision persistence | Failed/blocked verification or changed original workflow becomes accepted | NTV-067–069 | Original hash preservation; VERIFIED/acceptance boundary; repair/CSV specs | NOT TESTED; no revision system |

## Coverage interpretation

Planned matrix rows: 10 threats. Planned linked cases: 70. Executed cases: 0. Threat test coverage is 0/10 tested; do not report the number of mapped tests as tests run. The design and evidence paths are not proof of control effectiveness. Threats outside this finite list are not assessed.
