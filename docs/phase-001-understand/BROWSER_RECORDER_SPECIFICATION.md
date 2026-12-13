# MNR-003.03 — Browser Recorder Prototype Specification

**Status: CONDITIONAL RECORDER PREPARATION — IMPLEMENTATION BLOCKED.** This is a proposed feasibility prototype specification, not a production architecture or existing extension. Phase 001 remains PLANNED/NO-GO; DEP-001/002 and other readiness dependencies remain open. The MNR-003.02 fixture is documented but not implemented, so browser integration is unavailable.

## Purpose and boundary

Specify a minimal Chrome Manifest V3 recorder for the synthetic W-01 report fixture. It captures a small allowlist of user actions as ordered raw events for a later structured-workflow task. It does not generate executable workflows, run browser automation, infer selectors with AI, record downloads as successful outcomes, heal failures, or contact a backend.

W-01 is a proposed technical demonstration, not a confirmed personal workflow or evidence of user demand. The only proposed origin is `http://127.0.0.1:8765`; it is not presently serving a fixture. Confirm the fixture origin, exact routes and controls before any implementation or browser test.

## Proposed components (not created)

| Component | Proposed responsibility | Current state |
|---|---|---|
| MV3 manifest | Declare only reviewed permissions, popup and worker; scope content script to fixture pages | Not implemented; permission review pending |
| Popup | Explicit start/stop/reset/export controls and current state | Not implemented |
| Content script | Observe only allowlisted interactions on the exact approved origin and route | Not implemented; fixture controls unverified |
| Service worker | Authoritative session state, sender validation, schema validation, ordering, deduplication and export coordination | Not implemented |
| Session storage | Temporary accepted events; enforce explicit size/event limits and safe error handling | Not implemented; persistence behavior unverified |
| Event contract | Strict versioned event allowlist and field/value limits | Proposed in [event contract](BROWSER_RECORDER_EVENT_CONTRACT.md) |

No dependency, application architecture, or broad host permission is approved by this specification. Prefer no package installation; use existing tooling only after inspection and authorization. Avoid permissions for cookies, history, tabs enumeration, downloads, scripting or network access unless a separately reviewed requirement proves them necessary. The fixture's proposed origin matching is not permission to capture other local ports or pages.

## Session lifecycle proposal

`IDLE -> RECORDING -> STOPPED`; an explicit `RESET` returns a stopped or idle session to `IDLE`. An unrecoverable validation/storage/authorization error enters `ERROR` and stops capture. A single session is bound to one user-selected tab and approved fixture route. Start, stop, reset and export are explicit popup actions; closing the popup must not silently stop a recording. The service worker is authoritative, not popup or content-script state.

On start, require exact origin, route, top frame and selected tab; create a fresh session ID and zero sequence. On stop, reject later events and retain the stopped session only for user-initiated JSON export or reset. Starting while a session exists must require an explicit reset/replace decision and never silently overwrite it. Session-restoration guarantees must be tested; do not claim resilience across browser restart or extension reload without direct evidence.

## Capture and privacy rules

- Supported actions are only approved fixture navigation context, changes to `#report-period` and `#report-type`, and clicks on the verified export control. The fixture itself is unimplemented; verify selectors before coding.
- Record only the selected option values from the two known synthetic dropdowns and only the fixed, reviewed control identifiers/labels. Do not capture free-form text, raw keys, pointer movement, clipboard, page text, HTML, DOM snapshots, arbitrary attributes, or URL query/hash values.
- Never read password, OTP, payment, authentication or other sensitive fields. Deny unknown fields by default; filtering after collecting a value is insufficient.
- Content script sends a narrow candidate message. The service worker validates sender tab/frame/origin/route, current session binding, event type, allowlisted target and value, field lengths and message shape before assigning sequence and persisting.
- Sequence numbers are assigned serially by the service worker. Reject malformed messages and replayed event IDs; preserve genuinely repeated user actions as distinct ordered events.
- Leaving the authorized origin/route, changing the bound tab, stopping, quota exhaustion or storage failure stops or suspends recording explicitly. Fail closed and display a reason; never fall back to broader capture.
- Export only a stopped, validated session through a user-initiated action. The exported document is raw event evidence, not a runnable workflow. Do not auto-save recordings into the repository or include them in Git.

## Validation and implementation order (future, not executed)

1. Resolve Phase 001/source gates and verify MNR-003.02 implementation, origin, routes and stable controls.
2. Review permission minimization, exact-origin enforcement and event schema before creating executable files.
3. Implement the contract validator/session controller first; add focused tests for each accept/reject rule.
4. Add content capture and popup only after fixture controls are verified.
5. Validate in a dedicated synthetic profile and approved local fixture; retain sanitized synthetic evidence only.
6. Report actual checks and limits, then stop at the task's human Gate B. No implementation, tests, browser interaction or gate review occurred in this task.

## Readiness status

Conditional preparation is complete. Implementation and all runtime/browser validation remain blocked by Phase 001 PLANNED/NO-GO, unresolved dependencies and the absence of the actual fixture. See [test plan](BROWSER_RECORDER_TEST_PLAN.md), [MNR-003.03 evidence](../../evidence/001-understand/MNR-003.03/EVIDENCE_RECORD.md) and [Phase 001 dependency register](DEPENDENCY_REGISTER.md).
