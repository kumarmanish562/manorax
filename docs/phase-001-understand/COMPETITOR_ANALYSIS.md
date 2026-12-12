# MNR-002.06 — Competitor Research

**Status:** Public-source review prepared; owner Gate B review pending. This is a dated desk review, not a hands-on product evaluation or market analysis.

## Scope and method

The current owner brief names Power Automate, UiPath, Selenium IDE, Bardeen, Browserflow, Testim and n8n. Official product documentation, vendor sites and official pricing/security pages were reviewed on 2026-12-12. Findings state what the source documents or advertises; none are independently demonstrated here. We did not create accounts, buy services, run products, contact vendors/users, or access private systems. Browserflow is represented by two observed product surfaces because their relationship is not established by the reviewed material.

## Findings summary

| Product | Documented position in reviewed sources | Relevant overlap / distinction | Confidence boundary |
|---|---|---|---|
| Microsoft Power Automate | Desktop and browser automation; recording; a preview runtime recovery feature for selected UI-not-found failures. | Strong RPA/browser overlap. Self-healing is narrowly scoped, preview, and generative-AI/configuration dependent in the cited docs. | Vendor documentation only; licensing and tenant configuration vary. |
| UiPath | Enterprise automation with Healing Agent recommendations and optional automatic recovery using AI and deterministic strategies. | Directly overlaps failure recovery and controlled repair. Recommendations and self-healing have distinct controls. | Vendor documentation only; licensing, policies, and data flows depend on deployment. |
| Selenium IDE | Open-source browser test recording and playback with locator fallbacks and test assertions. | Local browser test authoring overlaps recording/replay; product is presented as testing tooling. | Official Selenium docs; no independent product trial. |
| Bardeen | Browser extension, playbooks/Autobooks and app integrations; local browser activity and optional cloud runs are both documented. | Browser workflow automation overlap; local execution does not make the whole service exclusively local. | Vendor security/pricing statements; feature and plan availability may change. |
| Browserflow (browserflow.app surface) | No-code Chrome extension/visual flow documentation; site advertises local runs and cloud scheduling. | Recording/browser automation overlap. Documentation is stale in places. | Product identity relative to browserflow.io is unresolved; legacy docs freshness limits apply. |
| Browserflow (browserflow.io surface) | Cloud-hosted browser workflows advertise deterministic replay, optional AI repair, draft approval or automatic repair, and test output capture. | Very substantial overlap with proposed recording, deterministic execution, repair review and outcome checks. | Vendor claims/terms only; actual efficacy untested. Hosting and data handling are cloud-based per reviewed privacy/terms. |
| Tricentis Testim | Web/mobile testing with Smart Locators, locator auto-improvement, revision history, validations and local/grid execution. | Strong overlap in resilient selectors and controlled locator updates, focused on automated testing. | Vendor docs; pricing and quotas are plan-dependent; no trial conducted. |
| n8n | Fair-code workflow automation, hosted or self-hosted, with execution history and retry/error workflow capabilities. | Adjacent integration/API automation; browser recording/UI repair not found in the reviewed docs. | “Not found” is not proof of absence; source review only. |

## Implications and hypotheses

The review does not support a broad claim that self-healing browser automation, deterministic replay, repair approval, local execution, or outcome verification is unique to Manorax. Existing products document several of these capabilities, separately and in combinations. Any future differentiation claim must identify a narrower, evidenced user and workflow need. Possible hypotheses for later validation include offline/local runtime behavior, explicit operation allowlists, user-controlled repair promotion and task-specific output oracles; these are not approved architecture decisions and are not validated market gaps.

This report does not perform the comparison matrix assigned in the earlier tracker label, rank products, estimate market size, establish competitive efficacy, or complete the downstream “market gap and differentiation” task. See [HRC-010](REQUIREMENTS_CONFLICT_REGISTER.md) and [limitations](COMPETITOR_RESEARCH_LIMITATIONS.md).

## Traceability

- Product/source-level evidence: [feature findings](COMPETITOR_FEATURE_FINDINGS.md), [competitor register](COMPETITOR_REGISTER.md), and [source register](COMPETITOR_SOURCE_REGISTER.md).
- Task evidence: [EVD-001-014](../../evidence/001-understand/MNR-002.06/EVIDENCE_RECORD.md).
- Task mapping conflict: [requirements conflict register](REQUIREMENTS_CONFLICT_REGISTER.md), HRC-010.
