# MANORAX Brand Guidelines

## Document status

- Phase: 000 — Project Setup & Initialization
- Task: SET-001 — Product Identity Documentation
- Status: Working product identity; MANORAX remains a provisional development name.
- Trademark and brand availability verification: pending. These guidelines do not represent legal advice, trademark clearance, or a finding of availability.
- Logo direction: owner selected Concept A - Elbow M on 2026-12-05 and authorized local variants/icons. Public publication, application integration and asset rights review remain open.

## Product identity

| Attribute | Working value |
| --- | --- |
| Product name | MANORAX |
| Display name | Manorax |
| Full title | Manorax — Intelligent Self-Healing Automation Platform |
| Tagline | Automate once. Evolve forever. |
| Philosophy | Record. Execute. Heal. Evolve. |
| Product category | Intelligent browser automation |
| Development type | Solo software engineering project |
| Architecture philosophy | Local-first |
| Repository name | `manorax` |
| Initial version | `0.1.0-dev` |
| Target competition release | `1.0.0` |

MANORAX is retained as the provisional development name under [ADR-0001](../../docs/decisions/ADR-0001-PROVISIONAL-NAME.md). The decision permits continued development using the working name. It does not establish trademark ownership, legal clearance, or unrestricted commercial-use rights.

## Brand meaning

- **MAN** — Manish.
- **ORA** — Aura, individuality and vision.
- **A** — Automation and adaptability.
- **X** — Execution and transformation.

## Product lifecycle and philosophy

The product is intended to support an automation lifecycle expressed by its philosophy:

1. **Record** — capture a user demonstration as structured workflow steps.
2. **Execute** — run supported workflows deterministically and observe outcomes.
3. **Heal** — identify supported failures and propose bounded repairs for review.
4. **Evolve** — validate accepted changes against the intended outcome and retain useful workflow improvements.

This lifecycle describes the intended product direction. It is not a claim that these capabilities are implemented or verified. MANORAX is planned as intelligent browser automation developed as a solo software engineering project with a local-first architecture philosophy.

## Working visual identity

| Name | Hex value | Intended role |
| --- | --- | --- |
| Electric Violet | `#8B5CF6` | Primary accent |
| Midnight | `#0B0F19` | Primary dark background |
| Graphite | `#151B2B` | Secondary background and surfaces |

- Primary typography: Inter.
- Technical typography: JetBrains Mono.

These are the specified working visual values. They do not imply that a final logo or production design has been approved.

## Required brand assets

The project documentation and future product integration require the following assets, with approval status kept explicit:

- Editable logo concepts and a record of the owner’s selected direction.
- Approved primary mark and horizontal, stacked, and symbol-only variants, including suitable light and dark treatments.
- Browser and application icon exports derived from the approved mark, including favicon formats and required raster sizes.
- Repository social preview and README artwork, plus a reusable documentation banner.
- Versioned color, typography, and semantic design tokens.
- Asset inventory, source/provenance notes, license register, usage guidance, and visual review evidence.

Current SET-013 concepts, review images, banners, and tokens are provisional materials listed in the [brand asset register](../../assets/brand/ASSET_REGISTER.md) and described in the [asset specification](BRAND_ASSET_SPECIFICATION.md). Their publication to `dev` was authorized for review. That earlier publication authorization did not select a logo or resolve licensing terms; the owner later selected Concept A for local variant/icon preparation. Public production use remains open. See the [brand approval record](../../evidence/000-setup/SET-013/BRAND_APPROVAL_RECORD.md).

## Naming, legal, and approval status

- Use `MANORAX` for the project name and `Manorax` for the display name.
- Preserve the full title, tagline, and philosophy exactly as specified above.
- Trademark searches and availability checks remain pending; see the [preliminary clearance report](BRAND_CLEARANCE_REPORT.md) and [ADR-0001](../../docs/decisions/ADR-0001-PROVISIONAL-NAME.md).
- No legal or trademark clearance is claimed. Final commercial naming remains unresolved.
- The primary direction is selected. Production integration/publication and original artwork rights/distribution review remain pending. The presence of a license file or public repository does not establish owner approval.

## Versioning

The initial development version is `0.1.0-dev`. `1.0.0` is the target competition release, not a claim that a release has been prepared or approved. Record version changes in the project’s version and release documentation when authorized.


## Positioning and personality

MANORAX is positioned as a local-first browser automation platform intended to turn demonstrations into reusable workflows and support controlled recovery with outcome checks. The working personality is precise, dependable, adaptive, calm and technically clear. These are design intentions, not verified product capabilities or market claims. Keep messaging specific about supported workflows and observed outcomes; do not imply universal self-repair.

## Logo concepts, selection and use

Three editable concepts were reviewed: A - Elbow M, B - Return loop, and C - Switch X. The owner selected A - Elbow M for local variant and icon preparation on 2026-12-05. The other two remain unselected. This selection authorizes derivative asset preparation only; it does not authorize public distribution or settle asset rights. Do not treat a concept, banner wordmark, screenshot or Git commit as production approval. See the [concept specification](BRAND_ASSET_SPECIFICATION.md), [asset register](../../assets/brand/ASSET_REGISTER.md), and [owner decision record](../../evidence/000-setup/SET-013/BRAND_APPROVAL_RECORD.md).

After selection, derive horizontal, stacked, symbol-only, light, dark, black and white variants from the same approved geometry. Keep the background transparent where required; preserve proportions and orientation; provide clear space and minimum sizes based on the selected geometry and actual rendering. Current one-stroke clear space and 24 px detailed-symbol floor are review guidance only, not approved production rules. The 16 px concept sample is a stress test, not an approved favicon. Avoid distortion, unreviewed color changes, busy backgrounds, shadows and unselected concept use as the primary logo.

## Color and semantic palette

The working core values are Electric Violet `#8B5CF6`, Midnight `#0B0F19`, and Graphite `#151B2B`. Soft Violet, Cloud White, Slate, Violet Ink, and the semantic success, warning, error, information, repair and neutral colors remain proposed; see [`colors.json`](../../assets/brand/tokens/colors.json) and the [contrast report](BRAND_ACCESSIBILITY_REPORT.md). Do not use a semantic color by itself to convey state. The token set is a brand reference, not a production frontend system.

## Typography and accessibility

Use Inter for general text and JetBrains Mono for code, identifiers and technical values, with the documented system fallbacks. Only family references are included; no font files are bundled. Review the exact upstream license before redistributing any font binaries in a future release; see the [license register](BRAND_LICENSE_REGISTER.md).

Meet the applicable WCAG contrast target for text and non-text controls. The local palette review records 26 combinations and seven failures; use its documented alternatives. Logo/logotype treatment has the WCAG exception only in its applicable context, and a logo used as a control still needs an accessible equivalent. Do not infer application accessibility conformance from these palette calculations.

## Iconography and workflow states

Use simple, consistent geometry from the selected symbol family. Keep visible text labels with workflow-state icons and do not use hue as the only cue. The conceptual state reference is in [Brand Asset Specification](BRAND_ASSET_SPECIFICATION.md); final interface state behavior belongs to Phase 003. A completed action and a verified outcome must remain visually distinct.

## Repository, documentation and competition use

The local README banner and social preview are DRAFT review assets with a provisional wordmark. Do not imply an approved logo, functioning product, award or competition endorsement. Root README integration and GitHub social-preview upload are not part of this current review; the public competition rules remain unverified under SET-012. Documentation banners may be used as drafts with status labels. Create final presentation materials only in the relevant authorized task.

## Provenance, licensing and version history

The local asset register identifies authored vector files, rendered proofs, dimensions, hashes and approval state. The brand artwork's ownership and distribution terms require owner review; no legal originality or trademark clearance is claimed. Upstream typeface license pages and remaining limits are in the [Brand License Register](BRAND_LICENSE_REGISTER.md). Current asset review and changes are recorded in [EVD-000-013](../../evidence/000-setup/SET-013/EVIDENCE_REGISTER.md); prior draft assets are committed at `aab80982d614ccf8690a2066a77824eb648aa806`. This review did not make a commit. Recheck hashes and update the asset register when an authorized asset changes.
