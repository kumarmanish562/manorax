# MANORAX Brand Asset Specification

## Concepts available for selection

| Concept | Direction | Rationale | Visual observations |
| --- | --- | --- | --- |
| A — Elbow M | Angular monogram | Two rails meet at a central junction. A separate terminal below represents an outcome check. | Strong silhouette and a direct link to the brand initial. The terminal can read as punctuation. |
| B — Return loop | Continuous automation | Two paths turn around a shared core. Their arrowheads trace a controlled return through the same workflow. | Expresses repeat use and repair most clearly. At small sizes the arrows may read as squared tips. |
| C — Switch X | Workflow transformation | One diagonal carries through the crossing. The other breaks at the junction and resumes on the far side. | Shows a change of route with simple geometry. The X has a weaker connection to the name than Concept A. |

The owner selected **A - Elbow M** on 2026-12-05 for local logo-variant and icon preparation. This selection does not approve external publication or settle artwork rights. It gives the clearest initial and the simplest silhouette at 16 px. At this size the terminal on A and the corner accents on C lose detail, while B's arrowheads become hard to distinguish. At 24–32 px the three concepts differentiate more clearly. Actual previews: [full concepts](../../assets/brand/previews/logo-preview.png), [size and mono proofs](../../assets/brand/previews/icon-preview.png), [editable local review](../../assets/brand/previews/brand-preview.html).

## Provisional scale and variant rules

- Use the 96 × 96 concept coordinate system for review. Reserve at least one main stroke width outside the mark's visible bounds as working clearance. Review exact clear space and min sizes once a mark is approved.
- Use 24 px as a provisional review floor for a symbol with detail and 48 px for close reading of the silhouette. Treat 16 px as a favicon stress test. Review any optical simplification with the owner using paired original and revised paths.
- Derive horizontal, stacked, symbol-only, dark, light, black and white variants from the selected geometry. Preserve aspect ratio, orientation and spacing across variants. Keep clear SVG backgrounds. Avoid scaling unevenly, adding shadows, rotating the mark, substituting arbitrary hues or placing it over busy imagery.
- Browser and application exports require the approved symbol. Prepare `favicon.svg`, `favicon.ico`, and 16, 32, 48, 128, 256 and 512 px PNGs after selection. Check ICO frames and genuine alpha with the selected mark. Chrome manifest integration is later-phase work.

## Repository and documentation artwork

The 1280 × 400 README banner and 1280 × 640 social preview include a provisional typographic wordmark, title and tagline. The companion documentation SVG is 1280 × 256. The abstract workflow illustration describes the brand idea. Approved logos and the appropriate README paths can be integrated after owner review. When publication is authorized, in GitHub open the repository **Settings**, under **Social preview** choose **Edit → Upload an image**, choose the PNG, and verify the resulting crop and visibility. The social PNG meets GitHub's recommended 1280 × 640 size and is below its 1 MB upload limit. [GitHub social preview instructions](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/customizing-your-repositorys-social-media-preview)

Use the documentation banner sparingly in design notes, architecture reports and competition material. Keep diagrams and text semantic. Use actual screenshots only when a genuine product is available and the publication is approved.

## Conceptual workflow iconography

| Label | Glyph | Token | Intended meaning |
| --- | --- | --- | --- |
| Recording | ● | `information` | Capturing demonstration steps |
| Workflow ready | ▤ | `neutral` | Structured steps available |
| Executing | ▶ | `information` | Supported steps running |
| Failure detected | ! | `error` | An execution fault was observed |
| Repair proposed | ↗ | `repair` | A change awaits review |
| Approval required | ? | `warning` | An owner decision is needed |
| Repair validation | ◇ | `repair` | Checking the proposed change |
| Outcome verified | ✓ | `success` | Expected result was confirmed |
| Failed outcome | × | `error` | Expected result was not confirmed |
| Inactive or not executed | — | `neutral` | No execution evidence |

Keep text with the glyph. On light surfaces use dark glyphs where the semantic color fails 3:1. Workflow completion and outcome verification are distinct. This is a visual reference for Phase 003 review. See [calculated contrast and limitations](BRAND_ACCESSIBILITY_REPORT.md).


## Owner selection and derivative status - 2026-12-05

Concept A - Elbow M was selected by the owner for local primary, light/dark, monochrome and icon derivatives. The local logo/icon files and rendered proof are indexed in [the asset register](../../assets/brand/ASSET_REGISTER.md). Distribution, root README integration and public GitHub upload were not part of that authorization.
