# MNR-003.10 — MVP Feature Register

**Status:** Candidate inventory only. MVP-001–MVP-020 and their P0 classifications are owner-supplied proposals, not approved identifiers or scope. OPT-001–010 and DEF-001–015 are local row keys created solely for this inventory, not owner-provided or approved feature IDs. Approved priority, validated user evidence and estimated effort are unknown unless a source is cited. The structured inventory is [mvp-prioritization.csv](../../evidence/001-understand/MNR-003.10/mvp-prioritization.csv).

## Proposed mandatory candidates

| Candidate ID | Feature | Module | Proposed priority | User/technical status | Key dependency |
|---|---|---|---|---|---|
| MVP-001 | Local application setup | Studio / Monitor | P0 candidate | User need unvalidated; feasibility untested | Supported environment, approved setup boundary |
| MVP-002 | Browser demonstration recording | Recorder | P0 candidate | No actual capture; EXP-002 NOT RUN | Approved fixture and event contract |
| MVP-003 | Recording session controls | Recorder | P0 candidate | Specification-level only | Recorder implementation and lifecycle tests |
| MVP-004 | Privacy-controlled event capture | Shield / Recorder | P0 candidate | No safety tests run | Sensitive-field policy, synthetic fixture, negative tests |
| MVP-005 | Structured workflow generation | Studio | P0 candidate | No generator/output; EXP-003 NOT RUN | Accepted schema and recorder event contract |
| MVP-006 | Workflow schema validation | Studio / Shield | P0 candidate | No validator; invalid-input cases NOT RUN | Approved schema/action allowlist |
| MVP-007 | Basic workflow management interface | Studio | P0 candidate | Interface not implemented | Validated workflow schema and persistence decision |
| MVP-008 | Deterministic workflow execution | Engine | P0 candidate | No executor/run; EXP-004 NOT RUN | Supported host, fixture, valid workflow |
| MVP-009 | Isolated browser sessions | Engine / Shield | P0 candidate | No isolation test | Approved browser/context model |
| MVP-010 | Authorized-origin enforcement | Shield / Engine | P0 candidate | No enforcement test | Origin policy and fail-closed executor contract |
| MVP-011 | Execution history and step results | Monitor | P0 candidate | No result implementation | Versioned run/result/artifact contract (HRC-014) |
| MVP-012 | Supported failure classification | Engine / Heal | P0 candidate | No actual failure classification; EXP-005 NOT RUN | Deterministic baseline and executor failure contract |
| MVP-013 | Bounded repair candidate discovery | Heal | P0 candidate | No candidates; EXP-006 NOT RUN | Controlled mutation, actual failure evidence, HRC-014/015 |
| MVP-014 | Explainable repair proposals | Heal / Shield | P0 candidate | No proposal implementation | Candidate evidence and explanation contract |
| MVP-015 | Human repair approval | Shield | P0 candidate | No enforced approval; EXP-007 NOT RUN | Exact candidate/version-bound authorization |
| MVP-016 | Approved repaired execution | Engine / Shield | P0 candidate | No approved repair replay | Genuine approval, validated candidate and isolated run |
| MVP-017 | Actual CSV outcome verification | Verify | P0 candidate | No oracle/verifier/output; EXP-008 NOT RUN | Trusted synthetic oracle and artifact provenance |
| MVP-018 | Incorrect-output rejection | Verify / Shield | P0 candidate | No negative verification; EXP-010 NOT RUN | Defined wrong/stale/malformed output fixtures |
| MVP-019 | Verified workflow revision history | Vault | P0 candidate | No persistence implementation; EXP-011 NOT RUN | Verified approval/result contract and durable history design |
| MVP-020 | Runnable local release | Studio / Monitor | P0 candidate | No runnable release; environment support unresolved | Supported platform, reproducible install and full acceptance evidence |

All rows have `approved_priority=UNKNOWN`; no user-evidence reference establishes a validated need. Detailed field-level status is in the CSV. `TFP-*` and `P-EXP-*` references point to proposed MNR-003.01/MNR-003.09 evaluation artifacts, not passing test results.

## Candidate optional functionality (proposed P1)

| Candidate ID | Feature | Minimum reason to wait |
|---|---|---|
| OPT-001 | Visual workflow graph | Core structured workflow lifecycle must first work and validate |
| OPT-002 | Advanced workflow editing | Basic schema-safe management is sufficient for the initial candidate |
| OPT-003 | Scheduled execution | Adds unattended execution and authorization risk before manual flow is proven |
| OPT-004 | Optional AI-assisted repair explanations | No feasibility or user evidence; must remain optional and non-authoritative |
| OPT-005 | Additional locator strategies | Add only from observed failure evidence and bounded tests |
| OPT-006 | Advanced execution screenshots | Privacy, storage and evidence policy need validation |
| OPT-007 | Workflow import/export interface | Schema/version safety and validated user need are absent |
| OPT-008 | Execution analytics dashboard | No validated metric needs or execution data |
| OPT-009 | Enhanced revision comparison interface | Persistence and integrity must be demonstrated first |
| OPT-010 | Additional supported browser actions | Expand only after each action has approved semantics and safety tests |

## Module responsibilities

| Proposed module | Minimum responsibility | Boundary / unresolved point |
|---|---|---|
| Recorder | Capture allowlisted demonstration events | Exclude secrets/private values; no personal profile access |
| Studio | Inspect, validate and manage structured workflows | No arbitrary browser script editing/execution |
| Engine | Execute only validated supported actions deterministically | Isolated context; origin/action/time bounds; report actual outcomes |
| Heal | Classify eligible failures and propose bounded repairs | Abstain when ambiguous; never execute/accept a repair autonomously |
| Shield | Enforce privacy, permissions and exact human approval | Bind approval to candidate/workflow/origin/action identity |
| Verify | Independently check fresh output against an oracle | No existence-only or stale-artifact acceptance |
| Vault | Preserve accepted and verified workflow versions | Keep original immutable; test persistence and recovery |
| Monitor | Show run state, step results and evidence references | Sanitize logs; no secrets or unsupported success claims |

Module names are from the proposed source materials, not approved architecture. No microservice decomposition or new module is recommended here.
