# MNR-003.04 — Workflow Schema Specification

**Status: PROPOSED DOCUMENTATION CONTRACT — NO JSON SCHEMA OR VALIDATOR IMPLEMENTED.** The structure below is a planning specification for owner review. It is not approved as an application API and must be reconciled with an actual Recorder export, HRC-012, the verified Handbook and accepted phase handover before implementation.

## Top-level fields

| Field | Proposed type / rule | Purpose |
|---|---|---|
| `schema_version` | Exact supported version string; initially proposed `0.1.0` | Contract compatibility. Unknown versions reject. |
| `workflow_id` | Bounded stable identifier | Workflow identity; generated deterministically from approved source/config or assigned by a separate policy. |
| `name` | Bounded plain text from approved metadata/config | Human-readable label; never executable. |
| `version` | Positive integer | Workflow revision. |
| `source_session_id` | Bounded identifier from stopped input session | Provenance. |
| `allowed_origins` | Nonempty list drawn from independent policy; W-01 candidate is exact `http://127.0.0.1:8765` | Destination constraint, not authorization by itself. |
| `steps` | Nonempty ordered action list with strict type-specific fields | Structured actions. |
| `verification` | Strict independent oracle reference and constraints | Outcome verification configuration; not inferred from recorded interactions. |
| `metadata` | Bounded allowlisted object | Generator/schema provenance and source-event traceability. |

Reject unknown top-level keys unless a later version explicitly adds them. Reject duplicate JSON keys, wrong primitive types, non-finite numbers, excessive nesting, oversized documents/lists/strings, nulls where prohibited, and unsafe values. Exact byte, depth, list and string limits must be approved and tested before implementation; no numerical limits are claimed here.

## Proposed action shapes

Only action types explicitly mapped by the approved W-01 policy may be accepted. Candidate shape table:

| Action | Required fields | Constraints |
|---|---|---|
| `navigate` | `id`, `action`, `url`, `source_events` | URL must be composed from an exact approved origin plus allowlisted route/variant; no credentials, fragments or free-form destinations. |
| `select_option` | `id`, `action`, `locator`, `value`, `source_events` | Locator must resolve from approved fixture policy; value must be allowed for that specific select. |
| `download` | `id`, `action`, `locator`, `artifact_id`, `source_events` | Only an exact fixture-approved export control can map to download; artifact ID is an enum. Click does not imply successful download. |

Potential future actions `click`, `fill`, `wait_for`, and `assert` are not supported by this W-01 draft. They require explicit approved semantics, bounded fields and separate tests. In particular, the proposed Recorder v0.1.0 does not support `input_commit`; do not add `fill` based on an abbreviated task example alone.

### Locator object

Proposed fields: `type` from an explicit locator enum and `value` resolved from fixture policy, with optional bounded alternatives retained as non-executable metadata only. Candidate types are CSS ID, test ID, and role/name. The policy should select exactly one primary locator deterministically. Reject empty, malformed, overlong, unauthorized or nonunique/unknown locator definitions. Uniqueness cannot be verified by this offline generator without a real fixture; implementation must separately check or explicitly defer that property.

### Source-event traceability

Each action carries an ordered `source_events` list of `{session_id, event_id, sequence}` references. Every reference must resolve to exactly one event in the validated input. Sequence references must be increasing and no source event may be silently dropped. A mapping combining multiple events must document its named transformation rule; the W-01 draft does not combine events.

Top-level metadata should include an explicit input classification such as `synthetic_fixture` or `recorder_export`, source schema version, transformation contract version, policy ID/version and bounded generation metadata. Synthetic examples must remain labeled synthetic. Do not store timestamps/random run IDs in canonical action content used for determinism comparisons.

## Verification object

The W-01 candidate `verification` object may include:

- `type: "csv"`;
- a fixed `artifact_id` linked to the download action;
- expected filename and fixture/report identity from a separately reviewed policy;
- required header names and order;
- expected row count, period and category;
- reference to independently maintained full expected rows/oracle;
- optional total as a secondary check, never a substitute for full expected-record equality.

Reject missing, unknown or inconsistent verification references for any workflow marked eligible for a later execution review. The generator itself does not inspect downloaded files or assert outcomes.

## Validation gates

1. Parse and validate entire recording before transformation; no partial workflow on failure.
2. Confirm supported schema/status, unique event IDs, exact event count, contiguous sequence and session consistency.
3. Authorize origin/page/event/target/value against independent policy, not data supplied by the recording.
4. Map each event via a closed allowlist; reject unknowns rather than omit them.
5. Resolve policy-owned locators and action-specific fields.
6. Check source references, step order/IDs, destination safety and verification configuration.
7. Serialize deterministically; parse the serialized result again with the same strict output validator.

No failed mandatory gate may produce an execution-eligible workflow. Validation does not authorize running it.

## Synthetic illustration only

The MNR-003.04 brief includes an illustrative four-event W-01 example and generated workflow. It is not generated output. The existing proposed MNR-003.03 event-contract example has a different shape and event count; HRC-012 is open. Do not use either example as integration evidence or silently adapt between them. A future synthetic fixture may be constructed only under separate implementation authorization and must carry an explicit synthetic classification.
