# Proposed User Needs Matrix

**Status:** Needs are hypotheses mapped to proposed capabilities; not validated requirements. No participant responses were supplied for MNR-002.05, so none of these rows is supported by user-research evidence.

| Need ID | Proposed need (hypothesis) | Candidate segments | Proposed capability / scope relation | Validation question | Evidence status |
|---|---|---|---|---|---|
| UN-001 | Record supported browser actions without complex programming | Professionals, students, freelancers | Recorder (proposed P0) | What setup can users perform reliably today? | Unvalidated |
| UN-002 | Reuse and inspect recorded workflows | All candidates | Structured workflows; Studio (proposed; exact P0/P1 boundary must be reconciled) | How often is the same task repeated and what changes? | Unvalidated |
| UN-003 | Understand why a workflow failed | Developers, QA, operators | Eligible failure detection; Monitor (proposed P0) | How are failures noticed and diagnosed now? | Unvalidated |
| UN-004 | Review explainable repair proposals | Developers, QA, frequent workflow users | Controlled repair proposals with human approval (proposed P0) | What evidence is needed before accepting or rejecting a repair? | Unvalidated |
| UN-005 | Retain authority over sensitive or side-effecting actions | All candidates | Shield, permissions, and human approval (proposed P0) | Which actions need confirmation, denial, or exclusion? | Unvalidated |
| UN-006 | Verify that the intended result actually occurred | Analysts, professionals, QA, researchers | Verify (proposed P0) | What independent correctness oracle applies to the real task? | Unvalidated |
| UN-007 | Inspect execution history and outcomes | Operators, developers, QA | Monitor (proposed P0) | Which run details are useful and which create privacy risk? | Unvalidated |
| UN-008 | Restore a previously working workflow version | Developers, QA, frequent users | Version history/rollback (proposed P0) | Have users needed rollback, and under what conditions? | Unvalidated |
| UN-009 | Protect private browser and workflow information | All candidates | Shield and protected artifacts (proposed P0) | What data is collected, retained, or prohibited? | Unvalidated |
| UN-010 | Use core automation without mandatory paid runtime AI | All candidates | Deterministic execution; optional AI proposals (planned) | Is optional AI important, and what costs/risks are acceptable? | Unvalidated |

## Mapping limits

Need identifiers and module relationships come from the supplied task material and project charter; their provenance and requirements approval remain open. Module names describe proposed logical capabilities, not approved production boundaries or implemented functionality. Validate, split, reprioritize, or remove these hypotheses before treating them as requirements. This matrix does not change architecture or product scope.
