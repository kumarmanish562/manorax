# MNR-003.10 — Optional and Deferred Feature Candidates

**Status:** Conditional future-scope recommendations; not an approved roadmap or commitment. All proposed P1 features wait until the complete mandatory local workflow is implemented, safely validated, independently outcome-verified and reviewed.

## Optional candidates (proposed P1)

| Candidate ID | Feature | Defer until | Evidence limitation |
|---|---|---|---|
| OPT-001 | Visual workflow graph | Core workflow representation and use validated | No user research/usability evidence |
| OPT-002 | Advanced workflow editing | Schema-safe basic management validated | No supported editing contract |
| OPT-003 | Scheduled workflow execution | Manual execution, consent and authorization validated | Unattended-execution risks untested |
| OPT-004 | Optional AI-assisted repair explanations | Deterministic repair proposal and safety boundaries proven | No need/feasibility evidence; must remain optional |
| OPT-005 | Additional locator strategies | Actual failure distribution supports them | No executed mutation results |
| OPT-006 | Advanced execution screenshots | Privacy/storage controls reviewed | No evidence handling test |
| OPT-007 | Workflow import/export interface | Schema versioning and trust validation exist | No validated user need or threat tests |
| OPT-008 | Execution analytics dashboard | Useful metrics and run data are established | No application data/user metric evidence |
| OPT-009 | Enhanced revision comparison interface | Revision integrity and persistence proven | EXP-011 NOT RUN |
| OPT-010 | Additional supported browser actions | Each action has bounded semantics and negative tests | Current workflow contract unresolved |

## Deferred future candidates

| Candidate ID | Feature | Rationale for deferral |
|---|---|---|
| DEF-001 | Cloud-hosted browser execution | Conflicts with narrow local-first proof goal; deployment/security burden and demand unverified |
| DEF-002 | Multi-user collaboration | No validated collaboration need; adds identity and shared-state complexity |
| DEF-003 | Enterprise role-based access control | Enterprise target and authorization model unvalidated |
| DEF-004 | Distributed execution workers | Scale and throughput requirements unmeasured |
| DEF-005 | Workflow marketplace | No validated supply, demand, trust or review model |
| DEF-006 | Cross-browser extension support | Focus the proposed demonstration; compatibility untested |
| DEF-007 | Mobile automation | Outside bounded browser report-download candidate |
| DEF-008 | Desktop application automation | Scope expansion beyond browser objective |
| DEF-009 | General-purpose autonomous AI agents | Inconsistent with deterministic allowlisted execution and explicit approval boundaries |
| DEF-010 | Enterprise software integrations | No validated integration priorities or permission model |
| DEF-011 | Advanced document verification | No validated document workflow or oracle evidence |
| DEF-012 | Multi-format business data reconciliation | Expands verification scope without demonstrated user need |
| DEF-013 | Commercial subscription management | Commercial model/demand unvalidated and not needed for local technical demonstration |
| DEF-014 | Large-scale execution orchestration | No measured volume, performance or reliability need |
| DEF-015 | Advanced remote infrastructure | Adds deployment/security/maintenance burden without validated requirement |

Authentication, payment, CAPTCHA, secrets, arbitrary script execution and unrestricted cross-origin behavior are safety exclusions in the proposed experiment boundary, not ordinary roadmap items to implement later by default. Any change requires explicit requirements/security review. No deferral changes an approved requirement.
