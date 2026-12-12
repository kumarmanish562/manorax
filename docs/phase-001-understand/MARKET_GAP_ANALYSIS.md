# MNR-002.08 — Market Gap Analysis

**Status: CONDITIONAL SYNTHESIS PREPARED — NO VALIDATED MARKET GAP OR PRODUCT OPPORTUNITY.** This report combines repository evidence and owner-supplied project hypotheses. Personal workflow evidence, manual baseline measurements, participant findings and technical feasibility results are unavailable. Numeric opportunity ratings are intentionally unassigned.

## Purpose and decision

Assess whether the evidence supports a meaningful browser-automation opportunity for Manorax. Current material supports a set of researchable hypotheses and a proposed technical demonstration, but does not establish that a target user experiences an unmet problem, that alternatives fail on that problem, or that Manorax can deliver the proposed solution. The appropriate decision is **continue evidence gathering; do not claim product-market fit, validated demand, competitive advantage, or a confirmed market gap**.

## Evidence inventory

| Area | Repository evidence | What it supports | What remains unknown |
|---|---|---|---|
| Personal problem and workflow | [Selected workflow](SELECTED_WORKFLOW.md), [problem statement](../PROBLEM_STATEMENT.md), EVD-001-009 | No personal task was confirmed; W-01 is a proposed demonstration candidate only. | Actual task, frequency, pain, workaround, user outcome, authorization and relevance. |
| Manual baseline | [Baseline measurement](BASELINE_MEASUREMENT.md), [protocol](BASELINE_MEASUREMENT_PROTOCOL.md), EVD-001-010 | Measurement procedure and empty template exist. | No observed timings, repetitions, error rate or successful outcome data. |
| Target users and needs | [Target-user analysis](TARGET_USER_ANALYSIS.md), [needs matrix](USER_NEEDS_MATRIX.md), EVD-001-011 | Preliminary segments and needs hypotheses from supplied project scope. | Actual segment fit, observed need, severity, adoption or willingness to use/pay. |
| Participant research | [Findings register](USER_RESEARCH_FINDINGS.md), [limitations](RESEARCH_LIMITATIONS.md), EVD-001-013 | Analysis status and limitations; no findings were entered. | No participant responses, interviews, observations, sample denominator or validated themes. |
| Competitor research | [Competitor findings](COMPETITOR_FEATURE_FINDINGS.md), [limits](COMPETITOR_RESEARCH_LIMITATIONS.md), EVD-001-014 | Public documentation describes varied capabilities and constraints. | Independent product behavior, comparable task trials, usability, full cost and user preference. |
| Competitor comparison | [MNR-002.07 matrix](COMPETITOR_COMPARISON_MATRIX.md), [evidence matrix](COMPETITOR_EVIDENCE_MATRIX.md), EVD-001-015 | Vendor-document classifications across 12 proposed criteria; no ratings. | Comparative quality, verified absence, market share, or superiority. |
| Product and scope | [MVP scope baseline](MVP_SCOPE_BASELINE.md), [interim baseline](../master/REQUIREMENTS_BASELINE.md) | Owner-supplied objective and proposed MVP concepts, with original Handbook mapping unresolved. | Approved detailed requirements, architecture, module mapping and accepted P0 scope. |
| Feasibility | MNR-003 tasks and [dependency register](DEPENDENCY_REGISTER.md) | Specific experiments can be planned after phase prerequisites. | Implementation performance, safety, reproducibility, time/cost and technical feasibility. |

## Candidate gaps (hypotheses only)

MG-001–MG-009 are not findings. The full evidence map and missing proof are in [OPPORTUNITY_REGISTER.md](OPPORTUNITY_REGISTER.md) and `evidence/001-understand/MNR-002.08/market-opportunities.csv`.

The comparison suggests that recording, replay, assertions, locator recovery, repair controls, local execution and workflow history exist in different combinations across products. The MNR-002.07 documentation review also found especially direct overlap between the proposed lifecycle and Browserflow B/Testim, and documented recovery capabilities in Microsoft and UiPath. The evidence is vendor documentation, not hands-on tests; a feature absent from the reviewed sources is UNKNOWN or NOT DOCUMENTED, not proven absent. See [MNR-002.07](COMPETITOR_COMPARISON_MATRIX.md).

Therefore the plausible research question is about the quality and fit of a *specific bounded workflow*—for example, whether a person needs a single local workflow that combines supported recording, deterministic execution, repair review and explicit output validation—not whether those individual features are novel. Neither the user need nor the combined advantage has been demonstrated.

## Opportunity assessment method

The task-supplied proposed weights are: problem severity 20%, user-evidence strength 20%, competitive differentiation 15%, technical feasibility 20%, MVP alignment 15%, and demonstration value 10% (total 100%). They are project prioritization choices, not validated standards. Use integer ratings 0–5 only when the criterion has cited evidence; leave unknown cells blank. For assigned criteria, weighted score is `sum(rating / 5 × weight)` and coverage is `sum(weights for rated criteria)`. Do not rescale incomplete coverage to 100% or compare partial scores as if complete. The possible score range and rationale must accompany any future score.

All opportunity ratings are currently **unassigned**. The CSV preserves blank fields, and the evaluation coverage is 0%. No rankings or final score are reported.

## User, value and position

The preliminary audience—individuals with recurring browser tasks—is a proposed segment, not a validated target market. The [value proposition](VALUE_PROPOSITION.md) and [product positioning](PRODUCT_POSITIONING.md) are hypotheses, explicitly framed as intended benefits rather than current product capabilities.

The potentially differentiating proposition is the complete governed lifecycle, if it can be implemented and shown to work for a validated recurring task. Local-first operation alone is not unique. Repair, assertions and workflow history have documented analogues. No claim of superiority, exclusivity, security/privacy advantage, cost advantage, ease of use or improved reliability is supported.

## MVP and feasibility implications

Preserve the existing proposed MVP baseline; this analysis approves no scope changes. Treat the W-01 report-download with CSV verification as a *candidate controlled experiment*, not a personal workflow or completed demo. Feasibility questions and measurable acceptance conditions are listed in [FEASIBILITY_RESEARCH_INPUTS.md](FEASIBILITY_RESEARCH_INPUTS.md). The original Handbook/backlog must be reconciled before treating this mapping as approved requirements.

The proposed solution mapping—Recorder, Studio, Engine, Heal, Verify, Monitor, Shield and Vault—is conceptual and must be reconciled with approved source requirements. No module implementation or feasibility is claimed here.

## Risks and limitations

- **No direct user evidence:** user need, severity, frequency and target segment remain unverified.
- **No baseline:** time savings, error reduction and productivity claims cannot be calculated.
- **Documentary competitor evidence:** product claims and listed features are not independent performance evidence; categories and plans differ.
- **No numeric ratings:** unknown evidence remains visible; no artificial opportunity ranking is constructed.
- **No technical results:** engineering feasibility, timeline, safe repair and outcome accuracy remain open.
- **Governance blockers:** DEP-001, DEP-002, DEP-013, Phase 001 PLANNED/NO-GO and other inherited Phase 000 blockers remain open. See [dependency register](DEPENDENCY_REGISTER.md).
- **Traceability:** MNR identifiers and backlog mapping are supplied task labels, not verified original Handbook identifiers.

## Conclusion and next evidence

Conclusion: **INCONCLUSIVE — opportunity hypotheses prepared; no market gap validated.** A decision to proceed with production implementation is not supported by this analysis. The next useful evidence is (1) owner-confirmed recurring workflow and success criteria, (2) authorized, consented user observations/responses and honest sample limits, (3) a measured manual baseline, (4) controlled comparable product trials only if separately approved, and (5) authorized MNR-003 feasibility experiments after required phase gates are met.

See [MNR_002_HANDOVER.md](MNR_002_HANDOVER.md) for the bounded handover. Gate B human review is pending. This task does not authorize phase progression, Git operations, external account access or implementation.
