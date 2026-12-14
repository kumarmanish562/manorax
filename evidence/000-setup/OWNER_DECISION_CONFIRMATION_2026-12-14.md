# Consolidated Owner Decision Confirmation — 2026-12-14

**Status:** The project owner approved all five decisions below in the conversation on 2026-12-14 (Asia/Calcutta). This record captures those decisions and their stated limits. It does not authorize unrelated changes, installation, Git publication, or phase progression.

## Decisions

| Ref | Dependency | Confirmed owner decision | Scope and remaining limits |
|---|---|---|---|
| DEC-C01 | DEP-001 / SET-005 | Confirm Manorax Complete Development Handbook V3.0, the owner-supplied PDF identified below, as the complete and authoritative project handbook. | The file remains outside the repository. The owner confirms provenance/completeness; repository records the inspected copy and exact hash. Competition rules remain a separate source. |
| DEC-C02 | DEP-013 | Accept Handbook work-unit labels MNR-001–MNR-030 and retain fractional task labels as owner-created organizational subdivisions; approve the proposed topic-level crosswalk for administrative traceability. | The crosswalk is not one-to-one equivalence. Preserve historical task evidence and existing conflict records; do not claim the fractional labels occur in the Handbook. |
| DEC-C04 | DEP-004 | Select Python 3.14.7 as the candidate development target, subject to final compatibility validation. | Candidate selection is not final compatibility acceptance and does not authorize installation or persistent-environment creation. |
| DEC-C09 | DEP-009 | Approve MIT licensing for the owner's original software contributions. | This records owner intent for original contributions only. It does not grant rights to third-party material, dependencies, fonts, or brand artwork, nor authorize publication or changes to the existing LICENSE file. |
| DEC-C08 | DEP-008 / ADR-0001 | Retain MANORAX as the provisional development name and assess whether any commercial-clearance deferral is permissible. | No deferral is approved here. No trademark clearance, ownership, or unrestricted commercial-use right is established. |

## Handbook source verification

- File: `C:\Users\qmani\Downloads\MANORAX_Complete_Development_Handbook_v3.pdf` (outside repository; not copied).
- SHA-256 freshly computed on 2026-12-14: `F01D0B201562021E1BC041E99BA0116CC9D843C967C77557148C4395AE912CED`.
- This matches the hash in `docs/phase-001-understand/HANDBOOK_VERIFICATION.md`.
- The existing verification record documents 21 pages and text extraction/review across all pages. Visual rendering was not performed. The owner explicitly confirms this copy is complete and authoritative.
- Hash and owner confirmation establish the accepted source identity for project governance; they do not independently establish legal authorship.

## Authority boundaries

This confirmation authorizes recording these five decisions and preparing the consolidated corrective execution prompt. It does not authorize package installation, system/browser changes, account or external-service changes, file staging, commit, push, publication, or transition into Phase 001 or Phase 002. No Phase 000 deferral is approved. Preserve open competition, environment, GitHub, research, brand-rights, evidence, and phase-acceptance gates unless their own evidence and approval are recorded.

## Actual Codex activity

- Activity: read-only repository and source verification, followed by documentation updates recording this owner confirmation.
- Tools: PowerShell, Git read-only inspection, `rg`, and patch editing.
- Model identifier / reasoning effort: not exposed.
- Handbook verification: actual file SHA-256 compared with the recorded value; exact match.
- Validation: `git diff --check` passed; 153 relative Markdown link targets across 35 changed/new Markdown files resolved. No application tests were run.
- Installations: none performed.
- Git: no staging, commit, fetch, or push.
