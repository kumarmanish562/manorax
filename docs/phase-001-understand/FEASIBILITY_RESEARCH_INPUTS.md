# MNR-002.08 — Feasibility Research Inputs for MNR-003

**Status:** Questions and proposed acceptance observations prepared; no experiment authorized or performed. Phase 001 entry blockers and the project task authorization for MNR-003 remain unresolved.

The following items are research inputs, not approved technical requirements. Reconcile them with the verified Handbook/backlog and an approved MNR-003 plan before experimentation.

| ID | Question | Proposed observable acceptance evidence | Boundary / dependency |
|---|---|---|---|
| FQ-001 | Can the chosen browser environment capture an explicitly supported set of user actions? | Sanitized event record on an approved local fixture; unsupported actions rejected or omitted safely. | Confirm browser/version and privacy boundary; no private session capture. |
| FQ-002 | Can captured events form a valid structured workflow? | Schema validation accepts valid fixture and rejects malformed/unsupported operations. | Schema/allowlist needs approved design. |
| FQ-003 | Can the workflow replay deterministically? | Repeated runs on fixed fixture produce the same declared outputs and trace. | Define deterministic scope and environmental controls. |
| FQ-004 | Can a controlled locator mutation produce a classified failure? | Known mutation is detected and recorded without unrelated actions. | Isolated fixture, no external account. |
| FQ-005 | Can a repair candidate be bounded and ambiguity rejected? | Candidate references approved evidence; ambiguous or unsupported cases produce no automatic change. | No unrestricted AI-generated browser code. |
| FQ-006 | Can execution enforce human approval before behavior changes? | No changed workflow runs before explicit approval; rejection leaves prior version intact. | Approval boundary and audit record need specification. |
| FQ-007 | Can output verification distinguish correct from incorrect CSV? | Positive fixture passes; deliberately incorrect/missing data fails with a traceable reason. | Use synthetic controlled fixture only. |
| FQ-008 | Can accepted repairs persist as a new version safely? | Verified approved revision is stored; prior revision remains recoverable. | Versioning behavior is subject to source requirements. |
| FQ-009 | Are unsupported or sensitive operations rejected? | Negative cases block navigation/action classes outside explicit allowlist. | Threat cases and safe test boundary must be approved. |
| FQ-010 | Can a supported workflow run without mandatory paid AI? | Core workflow completes and verifies with AI disabled; any optional AI call is explicit. | Cost/runtime conclusions require actual environment and license evidence. |

## Handover from research to feasibility

MNR-003 should first resolve required source/phase gates, define a synthetic controlled fixture, establish an approved operation allowlist, and specify the observable pass/fail criteria before implementation or measurement. W-01 is one candidate fixture scenario, not a confirmed owner workflow. No timeline estimate or delivery feasibility conclusion is supported yet.
