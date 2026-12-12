# MNR-002.06 Feature Findings

**Status vocabulary:** DOCUMENTED means official material describes the capability; PREVIEW means official material labels it preview; PLAN/EDITION RESTRICTED means availability is conditional; NOT DOCUMENTED means not found in reviewed sources only; UNKNOWN means evidence is insufficient. No item below is DEMONSTRATED by this research.

| Product | Finding | Status | Sources | Interpretation limit |
|---|---|---|---|---|
| Power Automate | Desktop recording creates UI/browser automation actions; browser automation is documented. | DOCUMENTED | CS-001–003 | Vendor documentation, no execution. |
| Power Automate | Generative AI self-healing addresses selected UI/window-not-found failures at runtime. | PREVIEW; PLAN/REGION RESTRICTED | CS-004–005 | Narrow recovery scope; preview/configuration and premium/region constraints; not a general guarantee. |
| UiPath | Healing Agent can recommend and, when configured, automatically recover using AI/deterministic strategies. | DOCUMENTED; PLAN/CONFIGURATION RESTRICTED | CS-006–010 | Defaults and policies differ; no behavior tested. |
| UiPath | Runtime screenshots/context and third-party AI processing are described; admins can govern settings. | DOCUMENTED | CS-009, CS-011 | Data handling varies by chosen configuration/region. |
| Selenium IDE | Browser actions can be recorded, saved and played back as tests; locator fallback and assertions are described. | DOCUMENTED | CS-013–016 | Locator fallback is not evidence of AI repair or generalized RPA. |
| Bardeen | Browser extension/playbooks and connected-app automation are described; local extension behavior and cloud options coexist. | DOCUMENTED | CS-017–019 | Do not characterize the entire service as local-only; vendor statements not audited. |
| Bardeen | Pricing is presented through plans/credits and can change. | DOCUMENTED; PLAN RESTRICTED | CS-018 | Date-specific view, not a quote or fixed cost model. |
| Browserflow A | Product site advertises visual flow authoring, recording, local browser runs and cloud scheduling; docs describe selectors/logging. | DOCUMENTED (ADVERTISED) | CS-020–025 | Legacy docs stale; product lineage with Browserflow B unresolved. |
| Browserflow B | Site/docs advertise deterministic workflows with optional AI repair, repair approval or auto-repair, and tests/output capture. | DOCUMENTED (ADVERTISED) | CS-026–029 | Cloud-hosted vendor claims; no trial; user remains responsible for verifying outcomes per terms. |
| Browserflow B | Workflows, profiles and run data are described as server-held; hosted browser and third parties are involved. | DOCUMENTED (POLICY) | CS-028–029 | Policy disclosure, not independent security verification. |
| Testim | Recorded codeless tests use Smart Locators, validations, logs and local/grid execution. | DOCUMENTED | CS-030, CS-032 | Test automation positioning; no product trial. |
| Testim | Locator Auto Improve can update locators under specified conditions and records revision history. | DOCUMENTED; PLAN/BRANCH RESTRICTED | CS-031, CS-033 | Exact plan availability/quota varies; not equivalent to general task repair. |
| n8n | Hosted and self-hosted integration workflows, execution history and retry/error workflows are documented. | DOCUMENTED | CS-034–037 | Adjacent category; scoped docs review. |
| n8n | Native visual browser recorder or UI self-healing was not found in the reviewed pages. | NOT DOCUMENTED IN SOURCES REVIEWED | CS-034, CS-037 | This is not proof the features are unsupported. |

## Cross-product synthesis

Published sources show multiple existing products cover recording, replay, resilient locators, automated recovery, human approval controls, local execution or output validation. The combination and operating boundaries vary. Claims of Manorax exclusivity, superiority, reliability, privacy or market advantage are not supported by this desk review.
