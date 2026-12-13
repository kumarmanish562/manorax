# MNR-003.03 — Browser Recorder Test Plan

**Status: CONDITIONAL TEST PLAN — TESTS NOT IMPLEMENTED OR RUN.** Executable recorder work is blocked by Phase 001 PLANNED/NO-GO. The target fixture is specified but absent. All expected results below are future acceptance criteria, not observed outcomes.

| ID | Scenario | Expected result | Actual status |
|---|---|---|---|
| BRT-001 | Verify authority and fixture prerequisites | Formal permission and actual fixture/route/control inspection recorded before code | BLOCKED; Phase 001 NO-GO; fixture absent |
| BRT-002 | Manifest and permission review | MV3 loads; only justified permissions; no unrelated host access | NOT RUN; extension absent |
| BRT-003 | Start on exact authorized page | One session bound to the selected authorized top-level tab | NOT RUN |
| BRT-004 | Start on wrong origin, port, route, frame or tab | Rejected with no listeners or events accepted | NOT RUN |
| BRT-005 | Initial page context | One bounded navigate event with approved path/variant and no query/hash | NOT RUN |
| BRT-006 | Change reporting period/category | Correct allowlisted synthetic value and element metadata captured once | NOT RUN |
| BRT-007 | Click verified V1/V2 export control | Click intent recorded; no claim that a download succeeded | NOT RUN |
| BRT-008 | Unknown element, field, free text or unsupported event | Value is never collected; message rejected | NOT RUN |
| BRT-009 | Password/OTP/payment/credential input | No value or metadata content captured | NOT RUN |
| BRT-010 | Stop session then interact | No further events accepted | NOT RUN |
| BRT-011 | Concurrent/reordered messages | Background assigns unique contiguous sequences in accepted order without lost writes | NOT RUN |
| BRT-012 | Duplicate event ID/replayed message | Duplicate rejected; repeated genuine actions with new IDs retained | NOT RUN |
| BRT-013 | Malformed/extra/oversized message | Strict rejection; no coercion or partial event storage | NOT RUN |
| BRT-014 | Popup close/reopen and worker suspension | State behavior matches explicitly documented guarantee; accepted events preserved if claimed | NOT RUN |
| BRT-015 | Storage quota/write failure | Recording stops safely with visible reason; no silent event loss claim | NOT RUN |
| BRT-016 | User-initiated export | Stopped-session JSON validates against contract; event count/order consistent | NOT RUN |
| BRT-017 | Reset/replace active or stopped session | Explicit confirmation prevents silent overwrite; reset removes only intended session | NOT RUN |
| BRT-018 | Leave origin or navigate unauthorized | Capture suspended/stopped; no new event accepted | NOT RUN |
| BRT-019 | Session size/count boundaries | At and beyond each reviewed limit behave deterministically and safely | NOT RUN; limits undecided |
| BRT-020 | End-to-end synthetic W-01 capture | Actual sanitized recording contains intended ordered events only | BLOCKED; fixture and extension absent |

## Future validation layers

1. Contract unit tests for valid examples, each rejection reason, bounds, sequencing and deduplication.
2. Service-worker tests for session transitions, tab/frame/origin binding, serialized storage updates, restart behavior, export and reset.
3. Content-script tests against actual verified fixture controls, including V1/V2 locator change.
4. Manual browser checks in a dedicated synthetic profile on the exact loopback fixture. Do not use a personal authenticated profile or external site.
5. Record exact commands, versions, denominators, failures, skips and sanitized synthetic artifacts. A passed unit test alone does not establish browser recording feasibility.

## Stop conditions

Do not implement or run while phase prerequisites are unmet. Stop if capture occurs outside the exact approved origin/tab, a sensitive or unallowlisted value is observed, event order/data is lost, export claims an unverified download, or extension permission scope exceeds the reviewed need. Do not stage, commit or push under this task brief.
