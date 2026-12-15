# MANORAX Phase 002 — Plan
## Part B — Product Requirements and MVP Scope
### Section 7 — P2 Future Capabilities and Explicit MVP Exclusions

**Source:** Owner-supplied Phase 002 future-capability proposal and repository requirements registers
**Associated work units:** MNR-004 and MNR-005
**Status:** Conditional planning draft; no P2 implementation authorized
**As-of date:** 2026-12-15

> Formal Phase 002 entry remains NOT MET / NO-GO. This section records proposed long-term scope and initial-release exclusions. It does not authorize or prepare Phase 003, select an architecture, approve future features, or change the P0/P1 scope.

## 7.1 Product scope hierarchy

The supplied Phase B inventory describes 12 P0 mandatory, 6 P1 optional, and 5 P2 future capability categories (23 total). The repository separately records a 45-row candidate inventory with different IDs, counts, and granularity. These inventories remain unreconciled; their counts do not represent effort, progress, or approved scope.

P2 capabilities are not prerequisites for the proposed initial browser MVP. The long-term vision may guide product direction, but must not create speculative infrastructure or dilute P0 safety and evidence requirements. Security, privacy, permission enforcement, human approval, and actual outcome verification apply across any future scope; they are not optional merely because a feature is P2.

## 7.2 Five supplied P2 future capability candidates

The P2-01–P2-05 identifiers are proposed local tracking labels, not Handbook IDs or approved functional requirements.

| Proposed ID | Future capability | Future question and prerequisite areas |
|---|---|---|
| P2-01 | Desktop automation | Whether there is validated need and a safe, supported platform interface for authorized native-application interaction, execution, recovery, and outcome verification. Requires separate feasibility, permission, privacy, and platform review. |
| P2-02 | Mobile automation | Which devices/platforms and workflows are supported, how device authorization and sensitive data work, and how outcomes are independently verified. Requires device/platform feasibility and safety review. |
| P2-03 | Multi-user collaboration | How identity, workspace isolation, role permissions, shared editing, approvals, version conflicts, and actor-attributed audit history would work. Requires validated collaboration need and separate security/identity decisions. |
| P2-04 | Cloud execution fleets | Whether remote workers are needed and how tenant isolation, secrets, network access, resource limits, cancellation, audit, and actual outcome evidence would be protected. Local-first core must not depend on this. |
| P2-05 | Workflow marketplace | Whether publishing/discovery/distribution adds validated value and how untrusted packages, publisher identity, integrity, review, versions, and permissions would be controlled. A package must not transfer credentials, session data, approvals, or execution authority. |

These are scope hypotheses, not committed releases, dates, technical plans, module names, or approved design decisions.

## 7.3 Additional source-derived future candidates

The Handbook-derived repository register identifies other long-term subjects, including external integrations, enterprise identity, and autonomous-agent concepts. Preserve these as unresolved future-scope candidates; do not create additional approved P2 identifiers or imply they are required for the MVP.

The register describes scheduling and AI-assisted proposals as optional P1 directions. Advanced editor scope is also a separate reconciliation issue. Keep those items in their existing proposal categories and do not silently reclassify them as P2 or add an approved P1-07.

The owner confirmed the Handbook V3.0 copy complete and authoritative on 2026-12-14. Its source identity is resolved under DEP-001; content is still described as proposed in the Handbook register, and project approval of individual requirements remains separate. DEP-011/source-content conflicts and HRC records must be preserved.

## 7.4 Proposed long-term product direction

The supplied long-term direction is to evolve from a local-first, controlled browser-automation product toward additional execution environments, collaboration, scalable execution, and controlled workflow distribution. A possible conceptual progression is: establish the browser foundation; assess optional individual-user enhancements; separately investigate desktop/mobile; then collaboration/identity; remote execution; and integrations/distribution.

This is a nonbinding strategic sketch. It sets no release dates, milestones, staffing/capacity estimates, technical dependencies, or authorization. No later lifecycle phase is started by describing future questions.

## 7.5 Explicit candidate MVP exclusions

The following categories are outside the supplied mandatory initial product proposal unless source reconciliation and explicit owner approval change the baseline:

- Native desktop automation and mobile device/application automation.
- Multi-user/team collaboration, enterprise identity, organizational administration, and multi-tenant workspace management.
- Distributed/cloud execution workers, autoscaling, multi-region deployment, or mandatory hosted workflow storage.
- Public workflow marketplace, marketplace payments, creator monetization, SaaS billing, or third-party plugin distribution.
- Unlimited general-purpose external integrations.
- Claims of guaranteed productivity savings, universal website compatibility, or automatic recovery from every failure.

The repository's Handbook-derived register also records initial browser-scope candidates/exclusions such as cross-origin frames, shadow DOM, multi-tab, payment actions, credential capture, CAPTCHA bypass, and arbitrary scripts. Preserve these as source-reported boundaries pending exact scope reconciliation; do not claim they have been technically enforced or tested.

## 7.6 Deferred versus prohibited behavior

| Category | Current treatment | Future treatment |
|---|---|---|
| P2 desktop/mobile, collaboration, cloud fleets, marketplace | Deferred scope candidates | Revisit only with validated need, feasibility, risk review, explicit requirements, and separate authorization. |
| P1 optional features | Optional proposals | Consider only after relevant P0 foundations are implemented and verified, with capacity and owner approval. |
| Shadow DOM/multi-tab or other technical limitations | Initial support-boundary candidates | Separate feasibility and scope review; no support promise. |
| Arbitrary/unrestricted generated browser code | Prohibited by repository engineering contract | Not ordinary deferred scope. |
| Unauthorized browsing/actions or credential/session capture | Prohibited or disallowed under current security/privacy constraints | No future feature label makes these acceptable without appropriate governing policy and explicit approval; CAPTCHA bypass remains prohibited. |
| Changed-locator execution without genuine applicable approval | Prohibited by current project direction | Must remain blocked. |
| Fabricated research, validation, or product success | Prohibited evidence practice | Remains prohibited. |

## 7.7 Future dependencies and risk topics

Future capabilities would require capability-specific prerequisites rather than a single presumed platform architecture:

- Desktop/mobile: real user need, supported operating systems/devices, authorized interaction API, permission model, isolation, platform lifecycle handling, controlled fixtures, and independent verification.
- Collaboration: validated multi-user need, identity and access governance, workspace/tenant isolation, concurrent edit policy, approval ownership, version integrity, and audit attribution.
- Cloud fleets: validated need, separate infrastructure/security review, isolation, secrets management, network controls, data location/retention decisions, cancellation/recovery, cost controls, and reproducible validation.
- Marketplace: distribution integrity, trusted package metadata, validation in the receiving context, versioning, abuse reporting/revocation, permission minimization, and rights/licensing review.
- Integrations/enterprise identity/autonomous agents: define user need and threat model first; preserve current deterministic, permission, approval, and evidence constraints.

These are future planning considerations, not implemented components or approved requirements. Any new risks should be entered in the existing risk register rather than assigned invented canonical IDs here.

## 7.8 Design restraint and scope protection

The current project may preserve simple, explicit contracts where justified by approved P0 requirements, but should not build universal cross-platform action abstractions, distributed orchestration, enterprise identity, multi-tenant storage, agent/plugin frameworks, cloud workers, or remote feature management solely for hypothetical P2 use. This is a planning principle, not a specific architecture decision.

For any proposed scope change, record the exact feature and source, user evidence, P0 impact, security/privacy consequences, feasibility, capacity/cost basis, acceptance changes, dependencies, alternatives, owner decision, and revision/evidence references. Security and mandatory release gates are hard constraints, not weighted tradeoffs. Existing approval and change-control records govern.

## 7.9 Future evaluation and evidence

Potential later evidence would include controlled desktop feasibility and security-negative results; actual supported-device tests; identity/permission/isolation/history tests for collaboration; worker isolation, resource, cancellation, and recovery measures for cloud execution; and package integrity/validation/permission tests for a marketplace.

For current Phase 002 planning, appropriate evidence is a clearly labeled scope decision and reason to defer. Synthetic diagrams, hypothetical cost models, prototype screenshots, or feature descriptions are not evidence that these capabilities exist. No future capability is represented as implemented or verified.

The owner-supplied competition scoring framework remains subject to DEP-003 verification; no marks are claimed. A working P0 result and genuine evidence should not be displaced by incomplete future-feature prototypes.

## 7.10 Section assessment

| Area | Status |
|---|---|
| Five supplied P2 categories | Preserved as proposals; no P2-06 added |
| Additional Handbook-derived future candidates | Preserved for reconciliation, not adopted as new P2 IDs |
| Explicit MVP exclusions | Drafted with source/approval qualification |
| Deferred versus prohibited behavior | Distinguished |
| Future prerequisites and risks | Identified at planning level only |
| Architecture and release sequence | No decisions or commitments made |
| P0/P1/P2 inventory conflict | Still open (23-row vs 45-row candidates) |
| Future implementation authorization | NOT GRANTED |
| Formal Phase 002 entry | NOT MET / NO-GO |

**Part B, Section 7 status: DRAFT PREPARED FOR CONDITIONAL PLANNING REVIEW.** No P2 implementation, architecture, infrastructure, user research, or product test was performed or authorized.
