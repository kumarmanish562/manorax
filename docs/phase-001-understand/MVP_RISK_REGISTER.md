# MNR-003.10 — MVP Recommendation Risk Register

**Status:** Qualitative planning risks; probabilities, effort and severity are not measured. See the [technical risk register](TECHNICAL_RISK_REGISTER.md) for MNR-003 experiment risks; this document covers MVP decision and delivery implications without closing those items.

| ID | Risk | Evidence/status | Proposed response | Priority |
|---|---|---|---|---|
| MR-001 | No validated personal workflow means proposed MVP may solve the wrong problem | MNR-001.05/002.01 task input absent | Obtain owner-confirmed recurring workflow and success condition before selecting product claim | HIGH / OPEN |
| MR-002 | No participant responses; target segment and severity unknown | MNR-002.05 analysis not started | Collect/analyze genuine consented research only under approved protocol | HIGH / OPEN |
| MR-003 | No manual baseline; savings and effort cannot be compared | MNR-002.02 baseline pending | Measure authorized genuine baseline before claiming productivity benefit | HIGH / OPEN |
| MR-004 | Technical feasibility unproven; EXP-001–012 NOT RUN | EVD-001-025; 0/70 safety cases run | Resolve phase/environment gates and execute staged experiments before commitment | CRITICAL / BLOCKING |
| MR-005 | Recorder may capture secrets/private text | TR-005 untested | Synthetic fixture, sensitive-field exclusion, predeclared negative tests and sanitized evidence | CRITICAL / OPEN |
| MR-006 | Workflow schema/action contract mismatch | HRC-012/013 open | Reconcile versioned contract before implementation | HIGH / OPEN |
| MR-007 | Origin/session controls may permit unintended access | TR-006/011 untested | Allowlist, isolated context, deny-by-default boundaries and observed negative cases | CRITICAL / OPEN |
| MR-008 | Repair may be ambiguous or semantically wrong | TR-008; no candidates tested | Deterministic bounds, evidence, abstention and exact human approval | CRITICAL / OPEN |
| MR-009 | Approval could be stale or mismatch changed candidate | TR-009 untested | Bind one-time approval to immutable workflow/candidate/origin/action identity | CRITICAL / OPEN |
| MR-010 | Stale/wrong CSV may be accepted as success | TR-010 untested | Fresh per-run output directory and independent oracle for identity/content | CRITICAL / OPEN |
| MR-011 | Revision persistence could overwrite original or retain unverified repair | EXP-011 NOT RUN | Preserve immutable parent and test reject/rollback/failure cases | HIGH / OPEN |
| MR-012 | Optional runtime AI could become required or leak data | EXP-012 NOT RUN | No AI credentials/network in core flow; verify boundary before any claim | HIGH / OPEN |
| MR-013 | Proposed scope may exceed solo capacity/competition time | Capacity and official deadline unverified | Avoid schedule/effort claims; revisit with verified constraints and decomposed estimates | HIGH / UNKNOWN |
| MR-014 | Architecture/stack proposal may be mistaken for approval or integration | HRC-004 and Phase 001 NO-GO | Keep provisional; no architecture or dependency decisions here | HIGH / OPEN |
| MR-015 | Official competition rules/acceptance may differ from project prompt | SET-012 / DEP-003 open | Verify exact official edition, rubric, security and release requirements | HIGH / OPEN |
| MR-016 | MVP documentation can imply approval or production readiness | All proposed classifications; HRC-016/017 | Mark proposal/unknown states; require owner Gate B and formal handover | HIGH / OPEN |

Ratings are qualitative proposed attention levels, not numeric probability or quantified risk. No risk is closed by this recommendation.
