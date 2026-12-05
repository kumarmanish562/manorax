# SET-013 Asset Creation Log

2026-12-03, EVD-000-013. The authorized workspace had no `assets/brand/`, logo, icon, design-token or font package before this task. Policy, guideline and ADR records described working identity only. Git `HEAD` was `42d8b99cedf8cb79c40be1048024749c39593634` on `main`. Existing setup work and modified README were present.

| Operation | Actual tools / output | Exit or status |
| --- | --- | --- |
| Inspect workspace, source notes and renderer availability | PowerShell, rg, Git, attachment and workspace reads. Pillow 13.0.0 and installed Edge 158.0.4370.45 found | 0 on successful reads and version checks |
| Construct vectors and tokens | Codex-authored path/rect geometry, three JSON/CSS token files, local HTML proof and editable banners | Files created |
| Initial rendering | Edge headless with isolated temporary user data. Four screenshot attempts produced no PNG under the default sandbox | Edge 2147483651, combined exit 1 |
| Approved local render | Edge headless in isolated temporary user data, Pillow optimized validated PNGs. Four PNGs produced | Edge 0 on each, combined exit 0 |
| Proof adjustments | Light previews now use the original Violet. First 790 px proof image cropped the monochrome row. Increased height to 1040 px and visually checked all rows | Corrected proof rendered, Edge 0 |
| CSSOM verification | Edge loaded local CSS and resolved both theme surface properties. First assertion expected 36 declarations. Actual 33 matched the token spec and was verified on rerun | Initial wrapper exit 1; corrected CSS subcheck Edge 0 |
| Review documentation and reduced banner | 1280 × 256 documentation and 640 × 200 reduced README captures opened and inspected. These are temporary inspection proofs | Edge 0 on both |
| Transparency validation | Headless screenshot RGB assumption did not verify alpha and the combined assertion failed. Separate offscreen canvas sampled each SVG at 128 px | Three corner samples alpha 0 and max alpha 255, combined canvas check exit 0 |
| SVG, PNG, token, HTML and hash checks | Python XML/JSON/HTML parsers, Pillow PNG decode and asset digest comparison | Combined exit 0. See [asset validation](ASSET_VALIDATION_REPORT.md) |

The visual concepts were authored directly as SVG. PNG files are actual local render outputs. Fonts were referenced by family name with local fallbacks. No third-party artwork or font binaries were added.


## Owner-selection derivative generation - 2026-12-05

The owner selected Concept A - Elbow M for primary-logo derivatives and icon preparation. Eight editable SVG files were created under `assets/brand/logos/` from the selected concept path and rounded terminal. The selected lockups use local font-family references `Inter, Segoe UI, Arial, sans-serif`; Inter was not installed in the rendering OS, so the proof uses Segoe UI as the actual system fallback. No font binary was bundled. `favicon.svg` reuses the symbol geometry.

Six transparent RGBA PNGs were rasterized from the selected source path at 16, 32, 48, 128, 256 and 512 px using Python/Pillow 13, 8x supersampling, BOX downsampling at 16px and Lanczos at larger sizes. A three-frame ICO was made from the 256px PNG with 16/32/48 frames. A first raster attempt used an incorrect source-to-output scale; contact-sheet inspection exposed clipped, oversized silhouettes. The scale was corrected to map the SVG 96-unit viewBox to each requested output, icons were regenerated, and the corrected light/dark contact sheet was viewed. The initial supersampled 16px Lanczos pass showed faint alpha at the canvas boundary; BOX filtering was used for the corrected 16px export and the alpha bounds now retain clear transparent padding.

A headless Edge screenshot attempt returned process code 2147483651 before a screenshot was produced. No browser render is claimed from that attempt. The selected logo proof was instead rasterized from the SVG geometry and SVG text layout using Pillow with the installed Segoe UI fallback, saved as `selected-logo-preview.png`, and visually inspected. The icon proof composites the actual PNG exports over Midnight and Cloud White. Existing static `brand-preview.html` links were updated to show the selected derivatives; the HTML was not browser-rendered during this continuation.
