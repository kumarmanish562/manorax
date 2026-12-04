# MANORAX Brand Accessibility Report

WCAG 2.2 targets in this review are 4.5:1 for normal text and 3:1 for large text or applicable non-text cues. Logotypes are exempt under SC 1.4.3. Concept marks use 3:1 as an internal visual check. Ratios use sRGB linearization and relative luminance. Classification uses the unrounded value. [W3C text contrast](https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html) · [W3C non-text contrast](https://www.w3.org/WAI/WCAG22/Understanding/non-text-contrast.html)

| Foreground | Background | Ratio | Target | Result | Intended use / action |
| --- | --- | ---: | ---: | --- | --- |
| cloud-white `#F8FAFC` | midnight `#0B0F19` | 18.30:1 | 4.5:1 | PASS | Dark body and wordmark. Use Cloud White for readable text on Midnight. |
| cloud-white `#F8FAFC` | graphite `#151B2B` | 16.40:1 | 4.5:1 | PASS | Panel body and headings. Use Cloud White for readable panel text. |
| neutral `#94A3B8` | graphite `#151B2B` | 6.69:1 | 4.5:1 | PASS | Muted dark panel text. Use Neutral for secondary text. |
| slate `#64748B` | graphite `#151B2B` | 3.61:1 | 4.5:1 | FAIL | Muted dark panel text. Use Neutral on dark surfaces. |
| slate `#64748B` | cloud-white `#F8FAFC` | 4.55:1 | 4.5:1 | PASS | Muted light text. Use Slate only for light secondary text. |
| midnight `#0B0F19` | cloud-white `#F8FAFC` | 18.30:1 | 4.5:1 | PASS | Light body and labels. Use Midnight for light-theme text. |
| manorax-violet `#8B5CF6` | midnight `#0B0F19` | 4.52:1 | 4.5:1 | PASS | Small accent text on dark canvas. Use Soft Violet for small accent text. |
| manorax-violet `#8B5CF6` | graphite `#151B2B` | 4.05:1 | 4.5:1 | FAIL | Small accent text on dark panel. Use Soft Violet for small accent text. |
| manorax-violet `#8B5CF6` | cloud-white `#F8FAFC` | 4.05:1 | 4.5:1 | FAIL | Small accent text on light canvas. Use Violet Ink for small accent text. |
| manorax-violet `#8B5CF6` | midnight `#0B0F19` | 4.52:1 | 3:1 | PASS | Concept mark visual target. Use established working accent on dark artwork. |
| manorax-violet `#8B5CF6` | cloud-white `#F8FAFC` | 4.05:1 | 3:1 | PASS | Concept mark visual target. Verify the thin details at actual icon size. |
| soft-violet `#A78BFA` | midnight `#0B0F19` | 7.04:1 | 4.5:1 | PASS | Tagline and accent text. Use Soft Violet on Midnight. |
| soft-violet `#A78BFA` | graphite `#151B2B` | 6.31:1 | 4.5:1 | PASS | Small accent text on dark panel. Use Soft Violet on Graphite. |
| violet-ink `#6D28D9` | cloud-white `#F8FAFC` | 6.79:1 | 4.5:1 | PASS | Small accent text on light canvas. Use Violet Ink on Cloud White. |
| success `#22C55E` | graphite `#151B2B` | 7.53:1 | 3:1 | PASS | Status glyph on dark panel. Pair with explicit text. |
| success `#22C55E` | cloud-white `#F8FAFC` | 2.18:1 | 3:1 | FAIL | Status glyph on light. Use Midnight glyph plus label on light. |
| warning `#F59E0B` | graphite `#151B2B` | 7.99:1 | 3:1 | PASS | Status glyph on dark panel. Pair with explicit text. |
| warning `#F59E0B` | cloud-white `#F8FAFC` | 2.05:1 | 3:1 | FAIL | Status glyph on light. Use Midnight glyph plus label on light. |
| error `#EF4444` | graphite `#151B2B` | 4.56:1 | 3:1 | PASS | Status glyph on dark panel. Pair with explicit text. |
| error `#EF4444` | cloud-white `#F8FAFC` | 3.60:1 | 3:1 | PASS | Status glyph on light. Use Midnight glyph plus label on light. |
| information `#3B82F6` | graphite `#151B2B` | 4.67:1 | 3:1 | PASS | Status glyph on dark panel. Pair with explicit text. |
| information `#3B82F6` | cloud-white `#F8FAFC` | 3.52:1 | 3:1 | PASS | Status glyph on light. Use Midnight glyph plus label on light. |
| repair `#A78BFA` | graphite `#151B2B` | 6.31:1 | 3:1 | PASS | Status glyph on dark panel. Pair with explicit text. |
| repair `#A78BFA` | cloud-white `#F8FAFC` | 2.60:1 | 3:1 | FAIL | Status glyph on light. Use Midnight glyph plus label on light. |
| neutral `#94A3B8` | graphite `#151B2B` | 6.69:1 | 3:1 | PASS | Status glyph on dark panel. Pair with explicit text. |
| neutral `#94A3B8` | cloud-white `#F8FAFC` | 2.45:1 | 3:1 | FAIL | Status glyph on light. Use Midnight glyph plus label on light. |

The base palette stays intact. Use Soft Violet for dark UI accents and Violet Ink for small accent text on Cloud White. Reserve Slate for light surfaces. Use a dark glyph and readable text with light-theme statuses, particularly when a semantic hue is below 3:1. Verify line weights, focus states, text sizing, browser zoom, keyboard and assistive technology behaviour during frontend design and implementation.

Actual conceptual marks were inspected at 16, 24, 32, 48 and 128 px, on dark and light, plus black and white proofs. The smallest version retains the main silhouettes and loses some fine details. Production icon proof awaits owner selection. The README banner remained readable in a 640 px test render. Overall application accessibility is unverified.
