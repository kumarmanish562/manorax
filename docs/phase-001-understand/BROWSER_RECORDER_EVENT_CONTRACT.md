# MNR-003.03 — Raw Browser Recorder Event Contract

**Status: PROPOSED CONTRACT — NOT IMPLEMENTED OR VALIDATED.** This contract describes a narrow synthetic W-01 event format for later review. It is not a finalized workflow schema or permission to collect browser data.

## Session document

The exported JSON has a versioned envelope and ordered `events` array. The example uses illustrative values only; no event was captured.

```json
{
  "schema_version": "0.1.0",
  "session_id": "example-session-id",
  "status": "stopped",
  "allowed_origin": "http://127.0.0.1:8765",
  "event_count": 3,
  "events": [
    {
      "event_id": "example-event-id-1",
      "sequence": 1,
      "event_type": "navigate",
      "timestamp": "2026-12-12T10:00:00.000Z",
      "page": { "path": "/reports", "variant": "v1" },
      "element": null,
      "data": {}
    },
    {
      "event_id": "example-event-id-2",
      "sequence": 2,
      "event_type": "change",
      "timestamp": "2026-12-12T10:00:01.000Z",
      "page": { "path": "/reports", "variant": "v1" },
      "element": { "tag": "select", "id": "report-period", "role": "combobox" },
      "data": { "value": "2026-11" }
    },
    {
      "event_id": "example-event-id-3",
      "sequence": 3,
      "event_type": "click",
      "timestamp": "2026-12-12T10:00:02.000Z",
      "page": { "path": "/reports", "variant": "v1" },
      "element": { "tag": "button", "id": "export-csv", "role": "button" },
      "data": {}
    }
  ]
}
```

## Normative constraints for a future implementation

- Reject unknown envelope/event/element/data keys; enforce exact primitive types, maximum lengths, maximum event count and maximum serialized size. Establish numeric limits before implementation and test boundary values.
- `schema_version` is a fixed supported version. `session_id` and `event_id` are generated locally; sample IDs above are not captured identifiers.
- `event_count` must equal array length. Sequence begins at 1 and increments by exactly 1 in array order. Event IDs are unique. Timestamps are informational; ordering authority is `sequence`.
- `allowed_origin` must equal the separately configured exact origin, including port. Store no full URL, query string or fragment. `page.path` and `variant` are enums verified against the actual fixture route contract.
- `event_type` is limited to `navigate`, `change`, and `click`. `element` is null only for `navigate`.
- Allowed elements are only the verified report period select, report category select, and V1/V2 export buttons. Prefer fixed IDs and roles over user-derived selectors. Do not collect accessible labels or visible text unless a reviewed fixed allowlist requires them.
- Allowed `data.value` values are only `2026-11`, `2026-12`, `sales`, and `inventory`, associated with their matching verified select IDs. All other event data objects are empty.
- A click event indicates only user intent. It does not prove a download or correct report outcome.
- The export envelope has `status: "stopped"`; active/error sessions are not exportable. Reset discards the session only after explicit confirmation if events exist.

## Rejection conditions

Reject and safely stop or report an error for an unauthorized origin/path/tab/frame, unsupported event or element, disallowed field/value, extra property, overlong message, invalid sequence or timestamp, duplicate event ID, message from a sender other than the bound tab/top frame, event after stop, or storage/quota failure. Never attempt to repair malformed input by coercing it into an accepted event.

## Open contract decisions

Confirm the actual fixture route/variant encoding and V2 export identifier from a running authorized fixture. Select and test concrete maximum lengths/counts/bytes. Verify whether navigation context can be safely observed without broad host permission. Decide session retention and reset-confirmation UX. These remain proposals; no schema validator or extension file exists.
