# Evidence Infrastructure

- Status: Initial structure prepared under SET-010; completeness and provenance checks recorded in EVD-000-010.
- Purpose: Keep genuine, traceable project evidence usable throughout phases 000–009 without confusing plans, templates, reports, and raw outputs.
- Canonical policy: `docs/master/CODEX_EVIDENCE_POLICY.md` and `docs/master/MODEL_SELECTION_POLICY.md`; this file explains repository organization, not a replacement policy.

## Structure and identifiers

`evidence/` contains a master index and lifecycle registers, reusable templates under `evidence/templates/`, and phase directories named `000-setup` through `009-submission`. Phase 000 task records use `SET-NNN` folders. Future phase folders are marked planned.

Existing task evidence IDs `EVD-000-001` through `EVD-000-009` are preserved as Phase 000 task-bundle IDs. `EVD-000-010` is the SET-010 bundle ID. For SET-010 individual artifacts only, the project uses the proposed task sequence extension `EVD-{PHASE}-{TASK}-{SEQUENCE}` (e.g. `EVD-000-010-001`). Existing bundle IDs are not retroactively renumbered. Registry uniqueness is checked on registered identifier rows, not repeated mentions inside prose.

## Evidence classification and provenance

Use the source and status labels in `evidence/EVIDENCE_INDEX.md`: captured output, repository record/retrospective report, owner-reported decision, template, planned, not exposed, not run, missing, blocked, and redacted. These labels describe what the artifact actually is. A report may contain actual test results without being a raw terminal transcript; say which it is. Never attribute planning prose to Codex execution unless the actual session record supports that attribution.

## Registers and templates

Use the central usage, model, capability, lifecycle, validation, Git, competition, and gap registers as navigation/traceability summaries. The task-level artifact remains the source for exact outputs. Templates are blank starting points; copying/filling a template creates no proof until actual work and validation occur.

## Limitations and handover

Phase 000 evidence is mostly repository text and selected sanitized command logs. Historical prompts, model/effort metadata, screenshots, authenticated GitHub exports, official competition verification, and some original command output are absent. No encryption/access-control mechanism is claimed. See [Evidence Gap Register](../../evidence/EVIDENCE_GAP_REGISTER.md) and [SET-010 status](SET010_STATUS.md) for status and SET-011 handover requirements.


## Current capture convention (2026-12-04)

Use one task source artifact for detailed output and link central registers to it. Subsequent sessions keep earlier prompt captures and add distinct sequential prompt records. SET-010 now registers -010 for PROMPT_002 and -011 for the current JSON snapshot. Bundle IDs through EVD-000-015 remain intact. Inventory records separate file capture from authenticity of assertions, preserve mixed-session model metadata, and identify scratch/upstream hashes separately from MANORAX commits. Do not treat a filesystem timestamp or local checksum as execution provenance.
