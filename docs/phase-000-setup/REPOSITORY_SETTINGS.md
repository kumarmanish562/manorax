# SET-008 Repository Settings Verification

Evidence: EVD-000-008. Inspection date: 2026-12-03.

| Setting | Intended value | Observed result | Status |
| --- | --- | --- | --- |
| Owner | Verified project-owner GitHub account | Not verified; `gh` unavailable and no authenticated account identity established | NOT_VERIFIED |
| Name | `manorax` | Configured origin path ends in `/manorax.git`; repository page/API could not be inspected | PARTIALLY_VERIFIED |
| Visibility | Public | Not independently confirmed in GitHub UI/API | NOT_VERIFIED |
| Default branch | `main` | Read-only remote refs returned `refs/heads/main`; settings-page default designation not inspected | PARTIALLY_VERIFIED |
| Description | Owner-supplied product description | Not verified/configured through GitHub | NOT_VERIFIED |
| Topics | Proposed set in SET-008 request | Not verified/configured through GitHub | NOT_VERIFIED |
| Issues | Enabled | Not verified | NOT_VERIFIED |
| Projects | Enabled where applicable | Not verified | NOT_VERIFIED |
| Actions | Enabled | Not verified | NOT_VERIFIED |
| Security features | Supported appropriate features | Not verified | NOT_VERIFIED |
| Wiki | Disabled initially unless justified | Not verified | NOT_VERIFIED |
| Website | No URL until deployment | No website URL supplied/configured in inspected local files | NOT_VERIFIED |
| Repository template | No | Not verified | NOT_VERIFIED |
| License | MIT proposed, explicit owner approval required | Existing tracked `LICENSE` contains MIT text; approval record not found | OWNER_APPROVAL_REQUIRED |

No GitHub settings were changed. Repository creation, visibility changes, metadata/topic changes, security setting changes, project setup, and publication were not performed.


## Current review (2026-12-04)

Public API 200 confirms public visibility, default main, all fourteen supplied topics, issues/projects enabled, discussions disabled, template false and empty homepage. Wiki true differs from intended false. Description differs from exact supplied wording. Both branch endpoints report protected=false. Actions permissions HTTP 401; scanning, push protection, Dependabot and other restricted settings NOT_VERIFIED. No remote settings changed; authenticated administration is prerequisite.

See [current EVD-000-008 verification](../../evidence/000-setup/SET-008/REPOSITORY_VERIFICATION.md) and its dated JSON capture for actual results. Earlier sections are historical observations.
