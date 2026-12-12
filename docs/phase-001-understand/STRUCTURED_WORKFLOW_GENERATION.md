# MNR-003.04 — Structured Workflow Generation

**Status: CONDITIONAL WORKFLOW GENERATION PREPARATION — IMPLEMENTATION BLOCKED.** This is a proposed transformation contract, not a generator, approved architecture, executable workflow, or Recorder integration result. Phase 001 remains PLANNED/NO-GO under DEP-001/002. The MNR-003.02 fixture and MNR-003.03 Recorder are documented only; neither exists as executable software.

## Objective and boundaries

Define a deterministic, fail-closed transformation from a finalized, validated, synthetic Recorder session into a structured workflow document for later review and eventual use by a separate execution component. Workflow generation does not run browser actions, validate business outcomes, approve execution, or authorize MNR-003.05.

No actual recording was supplied. Any sample in this document set is illustrative/synthetic and cannot establish Recorder-to-Workflow integration or user workflow evidence. The original Handbook V3.0 and formal Phase 000 handover are unavailable/unaccepted; supplied MNR identifiers remain owner-prompt mappings under DEP-013.

## Required inputs and readiness

| Input | Current evidence/status | Effect |
|---|---|---|
| Approved requirements and phase handover | DEP-001 BLOCKED; DEP-002 OPEN; Phase 001 NO-GO | Blocks executable implementation and formal phase progression. |
| Actual MNR-003.03 Recorder/schema | No extension or validator; only proposed event-contract Markdown exists | Cannot claim compatibility or integration. Reconcile proposed contract and resolve HRC-012 before implementation. |
| Actual stopped recording | None supplied or captured | Actual integration is NOT EXECUTED. |
| MNR-003.02 fixture/config/oracle | Specification only; no server or stable controls verified | W-01 origin/locators and independent expected-output configuration remain proposed. |
| Python | Python 3.14.7 observed in this task | Does not establish target support/compatibility. |
| Pydantic / pytest | Neither installed in inspected environment | No installation attempted; no dependency authorization or support decision. |

## Proposed transformation architecture

1. Parse a bounded JSON document; reject malformed JSON and unexpected keys.
2. Validate the complete raw session against one explicitly supported Recorder schema version, stopped status, event count, unique event IDs, contiguous ordered sequences and strict field/value allowlists.
3. Compare the raw origin, page, variant and target metadata with a separately supplied, independently approved fixture policy. A recording's own declared origin is never authorization.
4. Normalize each supported event using a deterministic mapping table. Reject an unsupported event; never silently skip it and emit a seemingly complete workflow.
5. Resolve each target through a deterministic fixture-policy locator map. Choose one primary locator; alternative metadata is informational and cannot trigger fallback execution.
6. Construct a versioned workflow with stable action IDs and source session/event references. Keep timestamps and generated-at values outside canonical workflow content so equivalent input/configuration has deterministic content.
7. Validate the complete output, including action-specific shapes, origin restrictions, verification policy and traceability. Report a draft only; no execution is authorized.

## Supported W-01 mappings (proposal)

| Validated input event | W-01 requirement | Proposed output | Conditions |
|---|---|---|---|
| `navigate` | Approved `/reports` page and known `v1`/`v2` variant | `navigate` to a URL assembled from an independently approved origin/route/variant map | Never trust arbitrary input URL; preserve only approved path/variant. |
| `change` on `report-period` | Value is `2026-11` or `2026-12` | `select_option` with policy-resolved locator and exact value | Reject any other element/value pair. |
| `change` on `report-type` | Value is `sales` or `inventory` | `select_option` with policy-resolved locator and exact value | Reject any other element/value pair. |
| `click` on verified export control | Control/variant has a fixed export mapping in approved fixture policy | `download` with fixed artifact ID | A click indicates intent, not success; do not infer downloads for arbitrary buttons. |
| `click` on any other element | No W-01 mapping currently approved | Reject pending a bounded approved mapping | Do not make a generic click handler executable in a future executor by implication. |
| `input_commit`, unknown, malformed or sensitive event | Not in proposed MNR-003.03 v0.1.0 supported event set | Reject | A future explicit schema/policy revision is required before supporting fill actions. |

These mappings are conditional design proposals, based on owner-supplied task details and the proposed local fixture/Recorder documents. They are not validated against a working fixture or Recorder.

## Locator and authorization policy

- Resolve locator candidates from a separate, reviewed fixture policy keyed by approved page variant and semantic fixture control. Do not accept a selector string as authority merely because it appears in recording JSON.
- Proposed preference: reviewed stable element ID; approved test identifier; approved role/name pair; other narrowly bounded selector only when separately justified. The proposed Recorder v0.1.0 captures only bounded tag/id/role metadata, so test IDs and accessible names are unavailable unless the Recorder contract is explicitly revised.
- Require one approved primary locator. Preserve bounded alternatives only as metadata. Never silently retry alternatives or generate repair behavior; repair is outside scope.
- Build destinations only from a fixed allowlist containing `http://127.0.0.1:8765` and approved fixture routes. Reject scheme/host/port/path changes, credentials, fragments, unknown query keys, external destinations and arbitrary URL text.
- Verify origin independently again in any future executor. A valid generated workflow is data, not execution permission.

## Verification configuration

The workflow may reference a separate fixture-side oracle, but the generator must not derive expected output from the recording or downloaded file. The conditional W-01 example is November 2026 sales, expected filename `sales-2026-11.csv`, five headers, three rows, period/category values and total 37,900. These values are copied from the proposed synthetic fixture specification; there is no implemented fixture/oracle artifact, so they remain unverified proposals. Exact row-by-row expected content must be independently pinned before any execution experiment.

If a recording lacks enough approved information to produce a complete workflow and verification reference, reject generation or report a clearly non-executable draft. Never mark it execution-ready by filling gaps with guesses.

## Determinism, diagnostics and CLI (future proposals)

Identical validated recording plus identical policy/version should produce equivalent canonical workflow content and action order. No AI, external API, network request, Playwright import or browser side effect is needed for transformation. Diagnostics should identify the failing event/field and safe reason without echoing sensitive values.

The owner-supplied CLI proposal uses `python -m workflow.cli generate --input ... --config ... --output ...` and a separate `validate` operation. It is not implemented or verified. Future CLI behavior should reject overwrite absent explicit authorization, write validated output atomically where practical, and return nonzero on invalid input. Repository package conventions and dependency policy must be checked before implementation.

## Readiness and next work

Conditional documentation is prepared. Executable schema/model/validator/generator/CLI and tests remain blocked by Phase 001 NO-GO. HRC-012 records the mismatch between the MNR-003.03 proposed event contract and MNR-003.04 abbreviated examples; settle the contract before code. Resolve the original source/phase gates, then inspect an actual authorized fixture and Recorder export before implementation. See the [schema specification](WORKFLOW_SCHEMA_SPECIFICATION.md), [test plan](WORKFLOW_GENERATION_TEST_PLAN.md), and [task evidence](../../evidence/001-understand/MNR-003.04/EVIDENCE_RECORD.md).
