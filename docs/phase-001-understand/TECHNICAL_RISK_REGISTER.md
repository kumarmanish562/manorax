# MNR-003.01 — Technical Risk Register

**Status:** Planning risks; likelihood and impact ratings are qualitative proposal, not measured.

| ID | Risk | Likelihood / impact (initial) | Mitigation / evidence required | Current state |
|---|---|---|---|---|
| TR-001 | Phase/source authority incomplete causes invalid acceptance criteria. | High / Critical | Resolve DEP-001/002/013 and reconcile Handbook/backlog before implementation. | OPEN; blocks execution. |
| TR-002 | OS registry identity is internally inconsistent (ProductName Windows 10, DisplayVersion 26H2, build 26300); WSL status is access denied; current Playwright Python docs list Windows 11+/Server 2019+/WSL. | High / High | Verify OS identity; establish owner-approved supported Windows/WSL environment; document exact versions before experiment. | SUPPORT STATUS UNVERIFIED / BLOCKING. |
| TR-003 | Chrome MV3 event service worker may stop/restart and lose transient recorder state. | Medium / High | Persist bounded state, register listeners synchronously, test suspend/resume and duplicate prevention. | UNTESTED. |
| TR-004 | Captured locators are unstable or too broad. | High / High | Capture accessible/role/test-id metadata where possible; evaluate uniqueness and fail closed; test locator mutation. | UNTESTED. |
| TR-005 | Recorder captures secrets or private text. | Medium / Critical | Exclude password/OTP/payment and sensitive autocomplete fields at capture; synthetic fixture only; sanitize evidence. | UNTESTED; no personal session authorized. |
| TR-006 | Invalid/untrusted workflow data causes unsafe execution. | Medium / Critical | Strict schema, allowlisted actions/origins, URL validation, bounds on strings/timeouts/steps, reject unknown fields. | UNTESTED. |
| TR-007 | Deterministic replay affected by timing or environment. | High / High | Fixed local fixture, isolated context, explicit state waits, fixed data, bounded timeouts and repeated trials. | UNTESTED. |
| TR-008 | Repair candidate is ambiguous or semantically wrong. | Medium / Critical | Deterministic candidate rules, uniqueness/action/origin checks, abstain on ambiguity, human approval bound to exact hash. | UNTESTED. |
| TR-009 | Stale approval authorizes changed workflow/candidate. | Low / Critical | Bind one-time approval to workflow version/hash, candidate hash, origin/action; invalidate on any change. | UNTESTED. |
| TR-010 | Wrong/stale download passes superficial checks. | Medium / Critical | Per-run empty directory, newly completed download event, independent identity/content oracle and negative fixtures. | UNTESTED. |
| TR-011 | MV3 and Playwright cannot share the intended browser context/permissions safely. | Medium / High | Test integration boundary separately; avoid copying user profiles/cookies; choose one controlled handoff design only after owner review. | UNTESTED. |
| TR-012 | Python/Playwright/Pydantic version compatibility or browser binary mismatch. | Medium / High | Pin only after supported environment and official compatibility check; record package/browser versions; do not infer from installed interpreter. | Dependencies absent; unresolved. |
| TR-013 | Local fixture server is exposed outside loopback or another service owns port. | Low / High | Bind only loopback, choose a checked/dynamic port, verify exact origin, stop server after each run. | Future task prerequisite. |
| TR-014 | Scope expands to production architecture during feasibility work. | Medium / High | Isolated prototype path, no production app integration, explicit exclusions and change approval. | Planning boundary documented. |
| TR-015 | Task-supplied EXP identifiers collide with repository proposal IDs. | High / Medium | Preserve current register IDs; record HRC-011; use temporary task-specific labels until owner Gate B resolves crosswalk. | OPEN. |
| TR-016 | Short or unknown competition timeline makes feasibility plan infeasible. | Unknown / High | Verify applicable official deadline and re-estimate after prerequisites. 34-hour figure is only prompt estimate. | Unknown; SET-012 open. |
| TR-017 | Specifications may be mistaken for demonstrated technical capability, leading to premature architecture or phase decisions. | Medium / High | Keep evidence classes distinct; require traceable executed experiments, actual results, and human review before feasibility claims or phase progression. | OPEN; MNR-003.09 found no implementation or experiment evidence; P-EXP-001–012 NOT RUN. |

Risk ratings are not a security assessment or quantitative FMEA. Any critical safety failure during a future experiment is an immediate stop condition.

MNR-003.09 review (2026-12-12): TR-001–TR-016 remain open/unverified; no control was validated and no likelihood/impact score was recalculated. TR-017 records the evidence/claim gap. This update is not a security conclusion.
