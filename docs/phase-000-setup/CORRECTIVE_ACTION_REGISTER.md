# SET-014 Corrective Action Register

Local fixes below are bounded by the SET-014 corrective review authorization. Existing license, naming decision and publication status are carried forward.

| Action | Finding | Modified paths | Actual change and retest | Status / limit |
| --- | --- | --- | --- | --- |
| CA-01 | REV-F01 | .gitignore | Added exact credential/cookie/browser JSON and Playwright output directory rules. `git check-ignore --no-index -q` passed 18 expected decisions | VERIFIED_FIXED locally. Ignore rules do not remove tracked data |
| CA-02 | REV-F02 | docs/phase-000-setup/EVIDENCE_INFRASTRUCTURE.md | Replaced dead SET-010 status path with SET010_STATUS.md. See revalidation | VERIFIED_FIXED |
| CA-03 | REV-F03 | scripts/verify-environment.ps1 | Centralized version lookup, rejected failure output, removed executable paths from status. PowerShell parse and safe extracted helper success/failure cases passed | VERIFIED_FIXED for helper. Full runtime readiness NOT_RUN in this audit |
| CA-04 | REV-F06 | .gitattributes | Set SVG LF. `git check-attr` confirms SVG text LF, PNG binary unchanged, command script CRLF | VERIFIED_FIXED policy, no renormalization |
| CA-05 | REV-F07 | README.md | Updated public/local snapshot, SET-013 status and evidence directory scope. Preserved prior existing README work | VERIFIED_FIXED local prose, public README unchanged |
| CA-06 | REV-F08 | docs/phase-000-setup/SETUP_TASK_AUDIT.md; PHASE_000_BLOCKER_REGISTER.md; PRE_HANDOVER_READINESS_REPORT.md; current SET-014 records | Updated stale SET-013 approval state from current owner response and artifact evidence; clarified cached versus live GitHub verification; retained historical records | VERIFIED_FIXED locally; current status links checked; no external settings or publication |
| CA-07 | REV-F09 | README.md | Replaced stale owner-selection-pending statement with the selected concept, local-only derivative status and open rights/publication constraints | VERIFIED_FIXED locally; current local link scan covers README; no logo integration, upload, commit or push |
| Deferred | REV-F04/05 | External repository / license decisions | Public baseline or settings require authenticated owner verification, exact commit scope and publication approval | OWNER_APPROVAL_REQUIRED |

No corrective commit was created. See [commit record](../../evidence/000-setup/SET-014/COMMIT_RECORD.md).
