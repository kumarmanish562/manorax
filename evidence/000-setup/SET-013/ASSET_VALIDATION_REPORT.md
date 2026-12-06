# SET-013 Asset Validation Report

| Check | Actual output |
| --- | --- |
| Safe SVG XML parse | 6 SVG roots with matching sizes and viewBox, text alternatives referenced by real IDs, static allowed elements only |
| SVG security | No scripts, DTD, entities, event handlers, external URLs, CSS url references, embedded active or foreign content or sensitive local paths in the six SVGs |
| PNG integrity | Pillow 13.0.0 verified actual PNG bytes and separately decoded each image. Four outputs are RGB, intentionally opaque on a specified background |
| PNG dimensions | README 1280 × 400, social 1280 × 640, logo review 1440 × 635, icon-size review 1440 × 1040 |
| Social image | 35,187 bytes, below GitHub's 1 MB limit |
| Alpha | Browser canvas verified corners alpha 0 and opaque marked pixels alpha 255 in all three concept SVGs at 128 px. Final logo, favicon and application PNG alpha NOT_RUN |
| JSON/CSS | Strict JSON parse with unique keys. 13 colors, typography values and dark/light theme roles match CSS. Browser CSSOM exposed 3 rules and 33 root declarations. Theme backgrounds computed to #0B0F19 and #F8FAFC |
| HTML preview | 46 href/src declarations permitted, local assets resolved, no script, form, embed or external reference. Both concept and size views rendered |
| Raster inspection | Four workspace PNGs and two temporary banner previews visually inspected. Corrected size proof includes the black/white row and both 128 px renderings |
| Asset integrity | 14 SHA-256 entries verified against physical assets |
| Documentation integrity | 180 local targets resolved across 34 documents, 22 unique registered evidence IDs, 10 required SET-013 records and all 24 matrix rows present. Identity and earlier task gates verified |
| Scoped security and Git | Targeted sensitive-pattern and whitespace screens passed. Git diff check exited 0, HEAD unchanged and zero staged files |
| Production formats | Actual logo variants, SVG/ICO favicon and standalone browser/application PNG dimensions NOT_RUN pending owner selection |

The combined local asset validator exited 0. File validation, CSS parsing, visual review and transparency used separate actual checks.

The first identity string assertion was affected by PowerShell converting the em dash at the Python process boundary. The corrected rerun used an explicit Unicode code point and exited 0.

## Independent local revalidation - 2026-12-05

The current review re-parsed all six SVGs as XML, checked for active content, event handlers and non-fragment external references, and found no findings. Pillow decoded four PNGs at their registered dimensions. All 14 SHA-256 entries in the asset register matched current files. Both token JSON files parsed, and all 13 color values occur in the CSS token file. The 26 documented foreground/background contrast pairs were independently recalculated; all reported values/statuses matched (19 pass, 7 fail). The seven failures remain documented; no overall accessibility conformance is claimed. The two existing visual review boards were opened and inspected.

Production logo variants and browser/application icons are absent; ICO/favicon and standalone icon checks are NOT_RUN pending owner selection. The actual current capture is [verification-refresh-2026-12-05.json](verification-refresh-2026-12-05.json). This revalidation was local; it does not certify copyright, ownership, trademark, license rights in the original art, or production accessibility.


## Selected derivative verification - 2026-12-05

Validated 15 SVGs with XML parsing and static checks for scripts, DTD/entities, event handlers, foreign content and non-fragment external references; no findings. Pillow decoded 12 PNG files. The six selected icons are RGBA at exactly 16, 32, 48, 128, 256 and 512 square pixels; each corner is alpha 0 and each file has opaque mark pixels. Pillow reports the ICO frames at 16, 32 and 48 square pixels with alpha. The SVG proof uses the same concept A path geometry. The selected logo and icon proof boards were visually inspected on light/dark surfaces. All 32 asset-register SHA-256 values were verified after the files were updated.

The selected mark's Violet has 4.52:1 against Midnight and 4.05:1 against Cloud White, both exceeding the 3:1 internal non-text symbol target. Primary wordmark text uses Midnight on Cloud White (18.30:1); dark treatment uses Cloud White on Midnight (18.30:1); tagline uses Violet Ink on Cloud White (6.79:1). These values do not resolve the seven other failing palette pairs and do not establish application accessibility conformance.

The official font pages and W3C/GitHub guidance were reviewed in the previous 2026-12-05 continuation. The selected asset preview generation and corrected icon render limitations are described in the creation log. Full current results are in [verification-refresh-2026-12-05.json](verification-refresh-2026-12-05.json).
