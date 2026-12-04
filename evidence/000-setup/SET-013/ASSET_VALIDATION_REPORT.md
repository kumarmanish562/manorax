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
