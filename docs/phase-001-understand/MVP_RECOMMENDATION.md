# MNR-003.10 — Evidence-Based MVP Recommendation

**Recommendation class:** CONDITIONAL MVP RECOMMENDATION — important user and technical evidence is unavailable.

**Status:** Owner accepted at Gate B for documentation review; proposed scope only; not a PRD/SRS, approved requirement set, architecture approval, implementation authorization, or Phase 002 handover.

## Recommendation

Retain a **narrow, local-first, single-user browser workflow lifecycle** as the conditional MVP direction: record a bounded supported demonstration; validate and save a structured workflow; execute supported actions deterministically in an isolated context; classify only supported failures; propose bounded explainable repairs; require explicit approval for the exact repair; independently verify the actual output; and preserve only approved, verified revisions with history. Keep the flagship example W-01 report download with CSV verification, locator mutation, repair review, wrong-output rejection, and original revision retrieval as a **technical demonstration candidate**, not as the owner's confirmed task or a validated use case.

This recommendation follows the project objective and proposed MVP baseline, but the evidence does **not** establish user demand, a validated target audience, technical feasibility, competitive advantage, schedule, or production readiness. No approved detailed P0 scope was found. The proposed P0 list below is retained as a candidate inventory and is not approved scope.

## Evidence considered

| Input | Actual state | What it can support | What it cannot support |
|---|---|---|---|
| Interim requirements baseline | BASE-01–BASE-15 are administrative trace labels from owner-supplied project instructions | Preserve local-first, structured workflows, deterministic supported actions, safety, verification, evidence and lifecycle intent | Original Handbook requirements, detailed acceptance criteria, or approved architecture |
| Project Charter | Draft 0.1 accepted conditionally; draft 0.2 awaits review | Provisional problem/objective framing and governance | Approved product scope or phase entry |
| Personal workflow and manual baseline | No confirmed owner workflow; no actual timing measurements | W-01 can remain a controlled experiment candidate | Personal problem validation, frequency, baseline, savings, productivity benefit |
| User research | No participant responses or completed interviews supplied | Existing hypotheses and preparation records can guide future research | Target-user validation, severity, quotations, sample counts, demand |
| Competitor research | Dated public-source classifications; no product trials or ratings | Descriptive vendor-source comparison, with limitations | Independent performance, numeric ranking, superiority, verified absence |
| Market-gap analysis | Conditional synthesis; numeric ratings unassigned, coverage 0% | Opportunity hypotheses for later validation | Validated market gap, demand, differentiation or business case |
| Technical feasibility MNR-003.09 | Conditional/inconclusive; prompt EXP-001–012 NOT RUN; MNR-003.08 0/70 cases executed | Known test plans, blockers and evidence gaps | Feasibility pass/fail, safety conclusion, component readiness beyond specifications |
| Phase/dependency state | Phase 001 PLANNED/NO-GO; DEP-001/002 blocked/open; DEP-004 in progress; DEP-013 unverified | Preserve formal gates and task traceability | Phase progression or implementation permission |

See [MVP evidence matrix](MVP_EVIDENCE_MATRIX.md) and [MNR-003.09 evaluation](TECHNICAL_FEASIBILITY_EVALUATION.md). The original Handbook V3.0/backlog baseline is unavailable in the repository and remains a blocker; no source hierarchy is inferred.

## Proposed scope boundary

### Mandatory candidates (proposed P0; not approved)

Keep the 20 owner-supplied candidates MVP-001–MVP-020 in [the feature register](MVP_FEATURE_REGISTER.md). These describe the full governed lifecycle, including privacy, isolated sessions, origin enforcement, explicit repair approval, independent outcome verification, verified revision history, and local runnable release. Numerical prioritization must not remove any safety or correctness requirement. No existing approved priority was found, so every `approved_priority` remains `UNKNOWN` in the dataset.

### Optional candidates (proposed P1; deferred until P0 evidence)

Prioritize visual workflow graph, advanced editor, scheduling, optional AI explanations, additional locator strategies, advanced screenshots, import/export UX, analytics, revision comparison UI, and additional supported browser actions only after mandatory behavior is implemented and validated. See [deferred features](DEFERRED_FEATURES.md); these classifications are proposals, not roadmap promises.

### Exclusions / deferred candidates

Defer cloud browser fleets, multi-user collaboration, enterprise access control, distributed workers, marketplaces, cross-browser extension support, mobile/desktop automation, autonomous general-purpose agents, broad enterprise integrations, advanced document reconciliation, subscription management, large-scale orchestration and remote infrastructure. Keep payment/authentication automation, credential capture, CAPTCHA bypass, arbitrary scripts and unbounded actions outside the proposed supported MVP flow unless separately specified and safely reviewed; this is not permission to implement them.

No scope change to an approved requirement is proposed. [SCOPE_CHANGE_PROPOSALS.md](SCOPE_CHANGE_PROPOSALS.md) records the empty proposal state and owner decision boundary.

## User and demonstration recommendation

The target audience remains **unvalidated**. “People with repetitive browser report-download tasks” is a research hypothesis, not a chosen market. Analysts, professionals, developers, QA engineers, and operations staff remain candidate segments only. No demand or commercial claim is made.

Use W-01 as the provisional demonstration candidate only if later owner-approved research and technical gates support it. Define synthetic fixture inputs and an independent CSV oracle; show the original workflow failing on a controlled locator mutation; present a bounded candidate with evidence; require genuine approval of that exact candidate; verify a new output; persist the verified revision; retrieve the original; and reject wrong/stale output. Do not use a real account or private browser profile.

## Module and architecture direction

Use simple responsibility boundaries for the proposed Recorder, Studio, Engine, Heal, Shield, Verify, Vault and Monitor modules. Keep a local-first single-user deployment and deterministic supported execution as goals. The technical design remains provisional: MNR-003.09 found no executable prototype and no integration experiments. Do not create microservices or finalize the listed technologies in this recommendation. See [module responsibilities](MVP_FEATURE_REGISTER.md#module-responsibilities) and [architecture notes](MVP_SCOPE_PROPOSAL.md#architecture-and-module-boundaries).

## Prioritization and effort

The brief's weights (problem relevance 20%, lifecycle 20%, demonstrated feasibility 20%, competition contribution 15%, security/correctness 10%, effort suitability 10%, maintainability 5%) total 100% and are recorded as **proposed engineering weights**, not competition rubric weights. All feature ratings remain unassigned because evidence is insufficient; score coverage is 0%. No definitive ranking, engineering-hour estimate, remaining competition timeline, or schedule is supplied. The suggested effort mix is explicitly illustrative only.

For discussion only, the task prompt's illustrative effort allocation is 25% core automation/execution, 20% Recorder/workflow generation, 20% repair/approval, 15% UI/integration, 10% verification/persistence, and 10% testing/evidence/release (100%). These are not measured hours, capacity estimates or a Phase 002 schedule; solo availability and competition time remain unverified.

## Acceptance and go-forward conditions

Use [proposed acceptance criteria](MVP_ACCEPTANCE_CRITERIA.md) as measurable conditions for later planning and test design, not as approved requirements or completed results. Before any MVP implementation or phase progression, resolve the source and phase gates, obtain owner decisions on proposed scope, validate the target task/user problem, establish a supported environment, and execute the authorized feasibility/safety experiments with traceable results. A failing safety condition blocks a positive recommendation; missing evidence remains unknown rather than zero or passed.

**Task status:** conditional recommendation prepared and accepted at Gate B. MNR-003.11 phase review/evidence audit is not started or authorized. The MNR-003.09/.10/.11 task-title mapping remains provisional under HRC-016/017.
