# MNR-002.07 Competitor Scoring Methodology

**Status:** Proposed task-specific rubric prepared; no competitor ratings assigned. The original task brief supplies the dimensions and weights; this document operationalizes them without treating them as industry standards.

## Dimensions and weights

| ID | Dimension | Weight | What counts as evidence for classification |
|---|---|---:|---|
| CM-001 | Browser recording | 10% | Source explicitly describes recording browser interaction or a recorder. |
| CM-002 | Workflow editing and representation | 5% | Describes editable visual/structured steps or workflow definitions. |
| CM-003 | Deterministic execution | 10% | Explicit execution guarantees or evidence of repeatable identical behavior; general workflow replay alone is partial. |
| CM-004 | Failure detection | 5% | Explicit detection/reporting of failed steps or failed assertions; logs alone may be partial. |
| CM-005 | Self-healing and repair | 15% | Distinguishes retries/fallback locators from adaptive selector repair, recommendations, and automatic repair. |
| CM-006 | Explainability and human approval | 10% | Describes repair rationale/review and whether approval is required before changed behavior runs. |
| CM-007 | Actual outcome verification | 15% | Distinguishes configured assertions/output validation from merely reporting successful execution. |
| CM-008 | Local-first execution | 10% | Evidence of local browser/runtime, cloud control plane, self-hosting, and offline boundaries. |
| CM-009 | Security and privacy | 5% | Published controls and data handling only; no security quality rating without independent evidence. |
| CM-010 | Versioning and execution history | 5% | Version/revision behavior and run history/logs; distinguish the two. |
| CM-011 | Ease of use | 5% | Requires usability evidence on comparable users/tasks; marketing descriptors alone are insufficient. |
| CM-012 | Cost and AI dependency | 5% | Dated plan/license/AI requirements and costs; unknown amounts stay unknown. |

**Weight check:** 10+5+10+5+15+10+15+10+5+5+5+5 = **100%**. These are proposed product-objective priorities, not an industry-standard scorecard.

## Classification protocol

Use one or more labels: DOCUMENTED, INDEPENDENTLY TESTED, PARTIAL, PREVIEW, PLAN RESTRICTED, UNKNOWN, NOT DOCUMENTED, VERIFIED UNSUPPORTED, NOT APPLICABLE, MANORAX PLANNED. A claim is DOCUMENTED only when the cited source describes it. INDEPENDENTLY TESTED requires an actual reproducible product test, which was not conducted. Use VERIFIED UNSUPPORTED only with explicit authoritative evidence; absence from reviewed pages remains NOT DOCUMENTED or UNKNOWN. Apply PREVIEW/PLAN RESTRICTED in addition to the capability label. An edition that was not identified is UNKNOWN.

## 0–5 rating anchors (use only after stronger evidence exists)

Numerical ratings measure documented fit to a defined task criterion, not market worth. Each dimension first needs a controlled, comparable task rubric. Minimum evidence for a rating is a reproducible task-specific demonstration or equivalent objective evidence independent of generic marketing. A claim in product documentation may populate the classification matrix but is not by itself a rating justification. No such rating evidence is available here.

| Rating | General anchor | Minimum interpretation |
|---:|---|---|
| 0 | Explicitly verified unsupported for the tested scope | Requires an authoritative explicit limitation or controlled negative test; never infer from missing docs. |
| 1 | Very limited | One narrow sub-capability; frequent manual intervention or strict restrictions. |
| 2 | Basic | Core task works with notable constraints; partial outcome checks or recovery. |
| 3 | Adequate | Meets predefined normal-task criteria, including repeatable execution and relevant checks. |
| 4 | Advanced | Meets normal and defined adverse cases with controlled recovery, history and usable governance. |
| 5 | Meets strongest predefined criterion | Reproducibly meets all defined cases and negative checks with verified outcomes and documented limits. |
| Unassigned | Evidence insufficient or not comparable | Preserve as blank/UNKNOWN; never convert to zero. |

The dimension-specific requirements in the prior table govern before applying these anchors. Ratings must be recorded with product edition, task, procedure, result, source/evidence and reviewer.

For CM-012, record currency, displayed period, annual/monthly billing, included usage, overage/credit model, trial/free tier, AI model/connection cost, region/tax, and whether hosting/support are excluded. Do not normalize prices without matching these terms. This research is a dated plan snapshot only; it is not a cost score.

## Calculation and coverage

If complete, comparable ratings exist:

`weighted score = Σ((rating_i / 5) × weight_i)`

Weights are percentages, yielding a maximum of 100. Report evidence coverage separately:

`rating coverage = Σ(weights for dimensions with justified ratings) / 100 × 100%`

For an incomplete product, report a normalized score over rated criteria as `Σ((rating_i / 5) × weight_i) / Σ(rated weights) × 100`, label rated coverage, and do not rank against materially different coverage. Keep NOT APPLICABLE out of the denominator only when an explicit rationale is documented; otherwise leave UNKNOWN. Unknown ratings are not zero.

This report also uses a separate **documentary classification coverage** measure: sum of criterion weights with a source-based classification, including a scoped NOT DOCUMENTED result, divided by total weight. It indicates coverage of desk research, not behavioral verification. The CSV carries a blank `rating` field for every product because rated weight is 0%; classification coverage is reported in the matrix, not passed off as a product score.

## Limits and approval

Do not publish a definitive ranking from this work. The sources span business RPA, web testing, browser extensions and integration automation, and the task/user sample is not validated. MNR-002.06 source findings and limits are in its source register and findings. Owner Gate B accepted this comparison; any later numeric rating or rubric change requires stronger evidence and owner review before use.
