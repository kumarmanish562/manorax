# MNR-002.07 — Competitor Comparison Matrix

**Status: PARTIAL COMPETITOR COMPARISON — REMAINING VERIFICATION REQUIRED.** Source-based classifications are prepared from public documentation accessed 2026-12-12. No independent product tests were performed; numeric product ratings remain unassigned. MNR-002.08 is not started.

## Scope and candidate products

This matrix applies the task's 12 proposed Manorax-specific dimensions and weights to the seven required products. The MNR-002.06 research established two distinct Browserflow product surfaces, so COMP-005 is shown as **Browserflow A** (`browserflow.app`) and **Browserflow B** (`browserflow.io`) rather than combining potentially unrelated products. The relationship is unknown. Editions/versions not identified by the cited sources are marked UNKNOWN. Manorax is a separate planned reference, not a commercial competitor.

## Status key

`DOCUMENTED` = official/vendor documentation describes the capability; `PARTIAL` = only part of the dimension is established; `PREVIEW` = source labels capability preview; `PLAN RESTRICTED` = plan, entitlement, region or administrator controls apply; `NOT DOCUMENTED` = scoped reviewed sources did not document that feature, not proof of absence; `UNKNOWN` = evidence insufficient to classify; `MANORAX PLANNED` = proposed, not implemented/tested. Multiple labels can apply. No feature is `INDEPENDENTLY TESTED` or `VERIFIED UNSUPPORTED` in this review.

## Comparison by weighted dimension

Cells show classification followed by source IDs. IDs resolve through [the source register](COMPETITOR_SOURCE_REGISTER.md); detailed claim and limitation mapping is in [the evidence matrix](COMPETITOR_EVIDENCE_MATRIX.md). `ND` is NOT DOCUMENTED; `U` is UNKNOWN; `PL` is MANORAX PLANNED. Abbreviations: PA = Power Automate; UI = UiPath; SI = Selenium IDE; BA = Bardeen; BFA/BFB = Browserflow A/B; TI = Testim; N8 = n8n.

| ID / dimension | Weight | PA | UI | SI | BA | BFA | BFB | TI | N8 | Manorax reference |
|---|---:|---|---|---|---|---|---|---|---|---|
| CM-001 Browser recording | 10% | DOCUMENTED CS-001 | U | DOCUMENTED CS-013–015 | U | DOCUMENTED CS-020–022 | DOCUMENTED CS-027 | DOCUMENTED CS-030 | ND CS-034 | PL |
| CM-002 Workflow editing and representation | 5% | DOCUMENTED CS-001–003 | U | DOCUMENTED CS-013–014 | DOCUMENTED CS-019 | DOCUMENTED CS-020–023 | DOCUMENTED CS-027 | DOCUMENTED CS-030 | DOCUMENTED CS-034 | PL |
| CM-003 Deterministic execution | 10% | U | U | PARTIAL CS-013–014 | U | U | DOCUMENTED (vendor claim) CS-026–027 | PARTIAL CS-030, CS-032 | U | PL |
| CM-004 Failure detection | 5% | PARTIAL CS-004 | DOCUMENTED CS-006 | DOCUMENTED CS-013 | U | PARTIAL CS-024 | DOCUMENTED CS-027, CS-041 | DOCUMENTED CS-030, CS-032 | DOCUMENTED CS-037 | PL |
| CM-005 Self-healing and repair | 15% | PREVIEW; PLAN RESTRICTED CS-004–005 | DOCUMENTED; PLAN RESTRICTED CS-006–010 | PARTIAL (locator fallback) CS-015 | U | U | DOCUMENTED; AI-CONNECTION REQUIRED CS-027, CS-041 | DOCUMENTED; PLAN/BRANCH RESTRICTED CS-031, CS-033 | ND CS-034, CS-037 | PL |
| CM-006 Explainability and human approval | 10% | PARTIAL (admin controls; no repair approval established) CS-004–005 | PARTIAL (recommendations/governance) CS-007, CS-009 | U | U | U | DOCUMENTED (approve draft or auto-repair) CS-027–028, CS-041 | PARTIAL (revision/governance; repair approval not established) CS-031, CS-033 | U | PL |
| CM-007 Actual outcome verification | 15% | DOCUMENTED; PLAN RESTRICTED (test assertions, file/CSV actions) CS-038–039 | U | DOCUMENTED (test assertions) CS-013 | U | U | PARTIAL (selected outputs/tests; terms put outcome checking on user) CS-027–028 | DOCUMENTED; PLAN RESTRICTED (configured output validations) CS-030, CS-040 | U | PL |
| CM-008 Local-first execution | 10% | PARTIAL (desktop/local browser plus cloud service options) CS-002–003 | U | DOCUMENTED (local browser IDE) CS-013–014 | PARTIAL (local extension and optional cloud runs) CS-017 | PARTIAL (local-run and cloud options advertised) CS-020 | NOT DOCUMENTED (reviewed sources describe cloud hosting) CS-026, CS-028–029 | PARTIAL (local and grid options) CS-032 | PARTIAL (self-host option, not proof of local/offline operation) CS-034–036 | PL |
| CM-009 Security and privacy | 5% | PARTIAL (documented platform/process controls) CS-002, CS-004–005 | PARTIAL (admin governance/data handling) CS-009, CS-011 | U | PARTIAL (vendor security disclosure) CS-017 | PARTIAL (store disclosure; not audit) CS-025 | PARTIAL (vendor privacy/terms disclosure) CS-028–029 | U | PARTIAL (self-host/license choices; not security audit) CS-034, CS-036 | PL |
| CM-010 Versioning and execution history | 5% | PARTIAL (recovery event logging only in reviewed source) CS-004 | U | PARTIAL (saved test definitions; history not established) CS-014 | U | PARTIAL (command logs) CS-024 | DOCUMENTED (successful repair version and run/test behavior) CS-027–028, CS-041 | DOCUMENTED (revision history) CS-031 | DOCUMENTED (execution history) CS-037 | PL |
| CM-011 Ease of use | 5% | U | U | U | U | U | U | U | U | U (no usability evidence) |
| CM-012 Cost and AI dependency | 5% | PLAN RESTRICTED (USD list prices/entitlements; preview AI) CS-004–005, CS-042 | PLAN RESTRICTED (free/basic tiers, sales tiers and self-healing add-on) CS-011–012, CS-043–044 | PARTIAL (Apache-2.0; total operating cost not measured) CS-016 | PLAN RESTRICTED (free credits and paid credit plans) CS-018 | U (pricing not established) | PARTIAL (AI connection required for repair; price dynamically unavailable) CS-027, CS-041, CS-045 | PLAN RESTRICTED (plan quotas; contract price unknown) CS-033 | PARTIAL (published tiers/license; operating cost varies) CS-035–036 | PL |

## Scores and evidence coverage

No 0–5 ratings are assigned. The reviewed evidence is documentary and mixed across product categories, plans and task purposes; it does not meet the task's rule against ratings based only on vendor claims. The rating column is blank in the CSV. Thus no weighted product total, rank, or implied product superiority is calculated.

For transparency, the table below reports **documentary classification coverage**, not product quality or test coverage. It is the sum of weights for dimensions that could be assigned a source-based status (including NOT DOCUMENTED after a scoped review) divided by 100. UNKNOWN dimensions do not count. This can differ from performance evidence and must not be read as a score.

| Candidate | Classifiable dimension weight | Rating coverage | Weighted rating |
|---|---:|---:|---|
| Power Automate | 80% | 0% | Not assigned |
| UiPath | 40% | 0% | Not assigned |
| Selenium IDE | 80% | 0% | Not assigned |
| Bardeen | 25% | 0% | Not assigned |
| Browserflow A | 40% | 0% | Not assigned |
| Browserflow B | 95% | 0% | Not assigned |
| Testim | 90% | 0% | Not assigned |
| n8n | 60% | 0% | Not assigned |
| Manorax proposed reference | Not applicable (planned reference) | 0% | Not applicable |

The 12 weights sum to 100%. Formula and dimension-specific rating anchors are in [scoring methodology](COMPETITOR_SCORING_METHODOLOGY.md). Coverage values are reproduced from the CSV and validation checks.

## Dated pricing and plan snapshot

Public pricing was checked on 2026-12-12. Displayed prices are not normalized to a common workflow, region, tax treatment, contract term or support level. “Unknown” means the official sources reviewed did not establish the value; no trial was started.

| Product | Free/trial and public price observed | Billing/usage notes | Still unknown |
|---|---|---|---|
| Power Automate | Microsoft Learn lists a free Developer Plan for learning/building and customer trials; Premium at USD $15/user/month; Process at USD $150/bot/month. | Premium includes attended desktop RPA; Process is for unattended/business process cases. Preview recovery may require premium entitlement and admin/region setup. Trial duration and developer-plan runtime suitability for this comparison were not established. | Geography-specific storefront price, annual commitment/discount, tax, trial duration, and account eligibility. |
| UiPath | Official page shows a free Community license for individuals/small businesses, 60-day Enterprise trial, and Basic starting at USD $25/month; Standard/Enterprise contact sales. | Pricing page lists self-healing add-on at $5,000/5,000 heals for Standard and included for Enterprise; the billing period for that add-on was not stated in the retrieved table. Community usage is agreement-limited. | Billing cadence, region/tax, complete per-tier quotas and exact self-healing add-on contract. |
| Selenium IDE | Selenium is Apache-2.0 open source; no product subscription price was identified in reviewed official sources. | Browser, hardware, maintenance, implementation and support have separate costs and are not zero-cost by implication. | Any separately sold support/services and total operating cost. |
| Bardeen | Pricing page shows 100 free credits, Basic at USD $10/month with 100 credits/month, Premium at USD $50/month with 1,000 credits/month, or USD $480/year with 12,000 credits/year; Enterprise is sales-led. | Monthly plans are labeled monthly; annual plan annual. Unused credits expire; action/enrichment/AI credit consumption differs. | Region/tax, current selected add-on credit bundles, trial terms, and actual task cost in credits. |
| Browserflow A (`browserflow.app`) | Exact current official subscription price/free/trial terms not established. | Legacy product site advertises local runs and cloud scheduling; plan/runtime bounds not verified. | Price, currency, billing, trial, limits and lineage with Browserflow B. |
| Browserflow B (`browserflow.io`) | Pricing page describes a one-user Unlimited subscription and 10 runtime hours/month; docs describe a separate 7-day trial with 10 hours. Retrieved pricing field and extra-hour pack price were blank/dynamic. | One account requires its own subscription; repair requires an AI connection. Using a managed connection vs a self-provided model may have different costs. | Exact subscription/pack price, currency, billing amount, geographic taxes, and third-party model fees. |
| Testim | Public price, free plan and trial terms were not established by the official plan docs reviewed. | Official docs describe plan-dependent quotas/parallelization and local Editor run treatment. | Current pricing, trial, tier access and comparable run cost; obtain an official quote if needed. |
| n8n | Official page shows Starter €20/month billed annually (2.5K executions), Pro €50/month billed annually (10K), Business €667/month billed annually (40K, self-hosted), Enterprise contact sales; Community Edition is self-hosted. | Hosted Starter/Pro trials are displayed without a credit card; AI Assistant credits are included in paid hosted tiers. Workflow executions, not individual steps, are the main hosted usage measure. | Region/tax, monthly-billing alternatives, infrastructure/support cost for self-hosting and extra AI costs outside included credits. |

The prices are source snapshots, not purchase recommendations or a total-cost comparison. See CS-018, CS-033, CS-035, and CS-042–045 for exact pages and limitations.

## Preliminary comparative observations

- **Documented overlap:** recorder/replay, locator recovery, assertions, output validations, or local execution exist in different products and categories. This comparison does not establish that the implementations are equivalent.
- **Repair distinctions:** ordinary retries/error routes, Selenium IDE locator fallback, UiPath recovery, Microsoft's preview feature, Testim Auto Improve, and Browserflow B's AI repair are recorded separately. A retry is not classified as locator repair.
- **Outcome checking:** Microsoft, Selenium IDE and Testim document configurable test assertions or validations. Browserflow B documents selected output/test behavior but its terms assign outcome verification responsibility to the user. This is not an end-to-end demonstration on a shared task.
- **Deployment:** local browser/desktop execution and a cloud control plane are separate questions. Bardeen and Testim document both local and cloud paths; n8n offers self-hosting, which does not by itself prove desktop-local or offline execution. Browserflow B's reviewed sources describe hosted operation.
- **User fit:** no comparative usability study, owner workflow, manual baseline, or current participant findings were available. Ease of use and relevance to a validated user need remain UNKNOWN.

See [competitive positioning](COMPETITIVE_POSITIONING.md) and [research limitations](COMPETITOR_RESEARCH_LIMITATIONS.md). Market-gap conclusions belong to MNR-002.08 and are not made here.
