# SET-005 Source Discovery Log — EVD-000-005

- Task: SET-005 — Master Handbook Verification & Knowledge Configuration
- Phase: 000 — Project Setup & Initialization
- Date: 2026-12-03 (client date)
- Status: Source search documented; handbook unavailable
- Search scope: Current repository file inventory and supplied SET-005 source text
- Handbook checksum: unavailable; original file not present
- Model identifier / reasoning effort: unavailable in session metadata; not recorded
- Commit: none

## Owner-supplied source follow-up — 2026-12-14

The 2026-12-03 repository-only search below remains historically accurate for its scope/date. A complete Handbook V3.0 PDF was subsequently supplied outside the repository, inspected as recorded in `docs/phase-001-understand/HANDBOOK_VERIFICATION.md`, and owner-confirmed authoritative/complete on 2026-12-14. The actual file's freshly computed SHA-256 matched that record. The former source-unavailable status is superseded for current status; the file remains external and the supplied competition rulebook is separate. See [owner decision confirmation](../OWNER_DECISION_CONFIRMATION_2026-12-14.md).

## Search results

Repository inventory included `README.md`, `LICENSE`, `AGENTS.md`, existing project/phase documentation, ADR-0001, and evidence records. No handbook PDF, DOCX, Markdown, text, or archive was present. The user-supplied SET-005 record independently reports that the source was searched for among accessible files/attachments and not found. This log does not claim access to other private attachment stores beyond the supplied content and repository.

## Available-file fingerprints

The initial SET-005 pass captured the following point-in-time fingerprints. The master instructions file was later updated to document owner-specified IDE/agent roles, so its earlier hash is historical and is not the current fingerprint.

| File | SHA-256 |
| --- | --- |
| `README.md` | `612788F061749D807A30E76CAF63513675A8A7CC0B287B544949CE1A63C1FB2E` |
| `AGENTS.md` | `EE6DE61E448D9411309D7AEBC779026CE1F89C28D50EEEC10D572AD1DD8354BF` |
| `docs/master/MASTER_PROJECT_INSTRUCTIONS.md` (initial snapshot) | `43BD14C59AC1C7C4ED73A6A7106ACA00915DB92AB038FE4F70FFC9759F40435B` |
| `docs/decisions/ADR-0001-PROVISIONAL-NAME.md` | `135705F912569259584A67ED2CCF9BF06CAD022F26F3A4380A62B828E4921CD1` |

These fingerprints are point-in-time values and will change if their files change.

### Current follow-up fingerprints

Computed during this SET-005 update for the then-current available files:

| File | SHA-256 |
| --- | --- |
| `AGENTS.md` | `EE6DE61E448D9411309D7AEBC779026CE1F89C28D50EEEC10D572AD1DD8354BF` |
| `docs/master/MASTER_PROJECT_INSTRUCTIONS.md` | `0F6A0B26F739B8957FE7D100A68D9206D9811E7EF0BCECFCE8CC4CC358D76398` |
| `docs/master/MASTER_SOURCE_REGISTER.md` | `20EA20B48E67307588755C7E877A17DF54FA52D118E221453D8068E0DC9AD30D` |
| `docs/master/REQUIREMENTS_BASELINE.md` | `C9C81B3ACC6F9A2EA717506EA4B00C16B8E8489594ACB3E494A5222CC2373EA4` |
| `docs/master/MNR_BACKLOG_REGISTER.md` | `2E8F70B92A64363CC1581FBCF642A08F0C14F2A6F98A68B199198E4F1B7452F6` |
| `docs/decisions/ADR-0001-PROVISIONAL-NAME.md` | `135705F912569259584A67ED2CCF9BF06CAD022F26F3A4380A62B828E4921CD1` |

These hashes fingerprint repository copies only. They do not authenticate a missing handbook.

## Artifacts and limitations

- Interim requirements: `docs/master/REQUIREMENTS_BASELINE.md`.
- Source register: `docs/master/MASTER_SOURCE_REGISTER.md`.
- Backlog register: `docs/master/MNR_BACKLOG_REGISTER.md`.
- Verification report: `docs/phase-000-setup/HANDBOOK_VERIFICATION_REPORT.md`.
- No original handbook, screenshot, or shared-source access evidence captured.
- No tests or cross-phase access validation run.
- No commit created.

## Follow-up search — 2026-12-04

- Tool: repository-local `rg --files --hidden --no-ignore` filename search and `rg -n -i` text-reference search.
- Scope: Current repository workspace; `.git`, `node_modules`, and Python virtual environments excluded. No unrelated personal directories or private attachment stores searched.
- Filename result: No candidate Handbook, Manorax V3, or V3.0 file found.
- Text result: References to the handbook were found in repository instructions, status, and evidence records; no handbook content was found.
- Outcome: SET-005 remains BLOCKED. No version/provenance/structure/hash verification or handbook-dependent extraction was possible.
- Model / reasoning effort for this follow-up: NOT_EXPOSED / NOT_EXPOSED.
