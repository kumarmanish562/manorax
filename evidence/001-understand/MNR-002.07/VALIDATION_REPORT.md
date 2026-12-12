# MNR-002.07 Local Validation Report

**Date/time:** 2026-12-12 21:45 Asia/Kolkata (UTC+05:30). Validation covers local documentation/data integrity only.

| Check | Result |
|---|---|
| Required seven product shortlist plus distinct Manorax reference | PASS — 8 named products represented; Browserflow is separated into two evidence surfaces under COMP-005 because identity is unverified |
| Comparison dimensions and weights | PASS — 12 unique criteria; weight sum 100% |
| CSV shape | PASS — 108 records: 9 product/surface/reference rows × 12 criteria; 12 unique criteria and 12 rows per group; each criterion has the same weight |
| CSV source references | PASS — all cited CS IDs resolve to the source register and cited CS rows have source URLs; PSRC-012 is a local prompt citation |
| Pricing and AI dependency notes | PASS — currency, billing period and usage limits are recorded where official sources display them; missing price/region/commitment/model costs remain UNKNOWN; no trial/purchase started |
| Unknown/rating handling | PASS — 0 numeric ratings assigned; all rating fields remain blank; UNKNOWN/NOT DOCUMENTED preserved distinctly |
| Documentary classification coverage | PASS — PA 80%, UiPath 40%, Selenium IDE 80%, Bardeen 25%, Browserflow A 40%, Browserflow B 95%, Testim 90%, n8n 60%; Manorax is planned reference and not scored |
| Relative Markdown links | PASS — 20 changed/new Markdown files scanned; 0 missing local targets |
| Markdown trailing whitespace | PASS — 0 trailing-whitespace lines in the same 20 files |
| Git diff whitespace | PASS — `git -c core.whitespace=cr-at-eol diff --check`, exit 0; Git reports only expected CRLF-to-LF normalization warnings on existing tracked files |

The CSV validation also found 9 groups with 12 distinct criteria each, 0 inconsistent criterion weights, 0 invalid CS source IDs, 0 cited CS records without URLs, and 0 non-empty numeric ratings. Weight total is 100 for each group. The Manorax reference is excluded from competitor classification coverage and is not scored.

Coverage counts the weights for criteria with a source-based classification, including a scoped NOT DOCUMENTED result, divided by 100. UNKNOWN criteria are excluded. It is not a quality score or behavioral test coverage. No product tests or independent security assessment were run.
