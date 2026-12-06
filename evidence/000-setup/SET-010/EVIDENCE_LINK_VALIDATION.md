# Evidence Link Validation — EVD-000-010-004

- Status: PASS for local evidence artifact references.
- Scope: Evidence Markdown relative targets and registered artifact paths. External URLs, remote availability, and heading anchors are not established by local file checks.
- Date: 2026-12-03.

## Actual results

- Command: recursive PowerShell scan of Markdown links under `evidence/`, resolving local relative file/directory targets from each evidence file.
- Markdown files scanned: 79.
- Local relative link targets checked: 16.
- External links skipped: 0.
- Missing targets: 0.
- Exit code: 0.
- Artifact inventory: 39 pre-existing SET-001–009 artifacts resolve; all 9 SET-010 artifacts exist. Evidence directory inventory found 84 files at the time of validation.
- No external URLs were fetched; external URL reachability and content are not validated. This check verifies local path existence only.


## Current scan (2026-12-04)

Final measured counts and missing targets are in evidence-refresh-2026-12-04.json. Scope: Markdown under evidence and the four evidence setup documents. Relative destination existence checked outside fenced code; external URLs and anchor destinations skipped. Backtick paths in canonical index are additionally validated for newly registered individual artifacts. No external URL or upstream authenticity check implied.


Final measured local checks (2026-12-04): 151 evidence files inventoried; 35 required infrastructure artifacts present; ten phase README directories; fifteen SET directories; ten explicitly marked templates; 26 unique index rows (15 bundles + 11 SET-010 artifacts), 0 duplicate registrations and 11/11 individual artifact paths present. 184 relative evidence/policy links resolve; 13 external URLs skipped; 382 repository-prefixed code paths examined. One known absent SET005_STATUS.md reference is explicitly a recorded failed lookup, not registered available evidence. No unresolved missing target was accepted. Targeted token/key/credential-URL and personal-path screens: 0 findings. Seven local project commit objects verified; other hash contexts recorded separately. git diff --check exit 0; index empty; no new commit. Snapshot hashes precede final notes. These results validate local infrastructure, not historical source authenticity or application behavior.
