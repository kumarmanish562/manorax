# SET-001 Identity Verification — EVD-000-001

- Phase: 000 — Project Setup & Initialization
- Task: SET-001 — Finalize Project Identity
- Date: 2026-12-03 (client date)
- Status: PARTIALLY_VERIFIED
- Actual Codex model identifier: NOT_EXPOSED in session metadata
- Actual reasoning effort: NOT_EXPOSED in session metadata
- Commit: none

## Verification matrix

| Identity item | Expected | Observed source/status |
| --- | --- | --- |
| Project/display name | MANORAX / Manorax | Consistent in ADR-0001 and master instructions; README heading is lowercase `manorax` as repository slug. |
| Full title | Manorax — Intelligent Self-Healing Automation Platform | Present in master instructions; newly recorded in Brand Guidelines. |
| Tagline | Automate once. Evolve forever. | Present in master instructions; newly recorded in Brand Guidelines. |
| Philosophy | Record. Execute. Heal. Evolve. | Present in supplied expected identity but absent from previously inspected repository documents; newly recorded. |
| Product category | Intelligent browser automation | Implied by objective; newly explicitly recorded. |
| Development type | Solo software engineering project | Present in master instructions as a solo project; newly explicitly recorded in guidelines. |
| Architecture philosophy | Local-first | Present in project objective; newly explicitly recorded. |
| Repository name | `manorax` | Workspace directory is `manorax`; README uses `# manorax`. |
| Initial/target versions | `0.1.0-dev` / `1.0.0` | Missing from inspected README, ADR, and master instructions; added to guidelines from supplied identity requirements. Package/version metadata not present to independently verify. |
| Brand meaning | MAN / ORA / A / X as supplied | Present in master instructions; transcribed into guidelines. |
| Palette and typography | Violet/Midnight/Graphite and Inter/JetBrains Mono | Missing from inspected project documents; added from supplied identity requirements. No visual asset checked. |
| Provisional status | Retain provisionally under ADR-0001 | Explicitly confirmed in ADR-0001 and master instructions. |
| Legal clearance | No clearance claim | ADR-0001 says not established; brand report calls research preliminary. |
| License status | No MIT approval inferred | A LICENSE file exists; this task did not audit its legal suitability or infer owner approval. |

## Files inspected

- `README.md`
- `AGENTS.md`
- `docs/decisions/ADR-0001-PROVISIONAL-NAME.md`
- `docs/master/MASTER_PROJECT_INSTRUCTIONS.md`
- `docs/phase-000-setup/BRAND_CLEARANCE_REPORT.md`
- `docs/phase-000-setup/PROJECT_STATUS.md`
- Supplied SET-001 identity requirements in the current task prompt.

No previous `BRAND_GUIDELINES.md` or SET-001 verification record existed in the repository inventory.

## Artifacts and actual validation

- Created `docs/phase-000-setup/BRAND_GUIDELINES.md`.
- Created this verification record.
- Exact-value check: PASS; 14 required identity/legal-status strings found in the new guidelines.
- `git diff --check`: PASS (exit 0).
- Model/effort: NOT_EXPOSED.

## Remaining risks and completion checklist

- [x] Core name, title, tagline, and brand meaning checked against available instructions.
- [x] Provisional name decision and no-clearance status checked against ADR-0001.
- [x] Brand guidelines prepared from supplied identity values.
- [ ] Repository version/package metadata independently reviewed when created.
- [ ] MIT/license approval verified by owner; no approval inferred.
- [ ] Final visual assets produced and approved under SET-013.
- [ ] Repository docs reviewed and integrated in a genuine commit.
- [ ] Full identity reviewed against Handbook V3.0 when available.

## Handover to SET-002

Continue the open GitHub namespace, domain, official trademark (including India and relevant international markets), Chrome Web Store, and similar-software checks. Preserve MANORAX as provisional under ADR-0001. Do not claim legal clearance; document direct-check sources and genuine evidence before final commercial naming approval.
