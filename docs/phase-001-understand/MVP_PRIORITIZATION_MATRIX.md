# MNR-003.10 — MVP Prioritization Matrix

**Status:** Method prepared; feature ratings unassigned. This is a proposed engineering prioritization method, not the competition scoring rubric or approved scope.

## Proposed criteria and weights

| Criterion | Weight | 0 anchor | 3 anchor | 5 anchor |
|---|---:|---|---|---|
| User problem relevance | 20% | Direct evidence shows no relation or contradicts need | Multiple traceable observations in the defined sample support the need | Strong, repeated direct evidence across a clearly defined sample, including counterexamples/limits |
| Core lifecycle importance | 20% | Demonstrably outside the required workflow and not a safeguard | Supports a necessary stage but has a safe bounded workaround | Required for the complete proposed workflow or a mandatory safety/correctness control |
| Demonstrated technical feasibility | 20% | Authorized, controlled experiment demonstrates failure against a valid criterion | Implemented capability passes defined isolated tests but lacks full E2E evidence | Reproducibly passes all applicable bounded E2E criteria and negative cases |
| Competition contribution | 15% | Verified official criteria show no contribution | Traceable contribution to one verified criterion | Direct evidence supports multiple verified criteria and an actual demonstration |
| Security and correctness importance | 10% | Negligible safety/correctness effect in the defined threat model | Prevents a meaningful but recoverable error | Prevents a critical privacy, authorization, repair or false-success failure |
| Implementation effort suitability | 10% | Measured/validated effort exceeds verified available capacity | Bounded work is plausibly manageable but dependencies remain | Actual task evidence shows small, independently testable scope within verified capacity |
| Maintainability | 5% | Evidence shows high coupling or unbounded operation | Bounded responsibility and observable contract | Simple, isolated, documented behavior with reproducible validation |

Scores 1, 2, and 4 are intermediate anchored judgments and require a written rationale with evidence. Unknown or absent evidence is **blank/UNASSIGNED**, never zero. Criteria weights total 100%. These anchors are proposed and require owner review.

## Calculation and coverage

For a fully rated feature: `weighted score (0–100) = Σ((rating / 5) × criterion weight in points)`.

`coverage (%) = sum of weights for criteria with evidence-supported ratings`. Do not rescale a partial score to 100%. For unknown criteria, the possible score interval is the lower bound from assigned evidence through the upper bound if unknown ratings were 5; show coverage beside any interval. Do not rank features on incomparable partial coverage. A P0 safety/correctness candidate cannot be demoted solely by an aggregate score.

## Current application

No feature has evidence-supported ratings: personal/user evidence is unavailable, actual competitor trials/rankings do not exist, official competition rules are incomplete, technical prompt EXP-001–012 are NOT RUN, and effort/capacity has not been measured. Therefore feature evaluation coverage is **0%**, scores are **UNASSIGNED**, and no definitive ranking is produced. P0/P1/deferred labels in the feature register are owner-supplied candidate classifications only.
