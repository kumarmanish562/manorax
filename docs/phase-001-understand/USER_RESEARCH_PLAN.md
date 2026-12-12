# User Research Plan

**Status:** Conditional planning draft; study authorization, Phase 001 entry, and owner approval are pending. No recruitment or research has occurred.

## Purpose and limits

Prepare a small, neutral study plan to learn how people handle recurring browser tasks and what constraints shape their choices. The plan builds on the unvalidated hypotheses in [target-user analysis](TARGET_USER_ANALYSIS.md), the proposed needs in [the needs matrix](USER_NEEDS_MATRIX.md), and [participant criteria](USER_RESEARCH_PARTICIPANT_CRITERIA.md). It does not establish demand, validate personas, or authorize recruitment, interviews, recording, or data collection.

The task mapping remains conflicted: the owner-supplied MNR-002.04 brief names the task “User Research Preparation,” while the existing tracker labels MNR-002.04 “Competitor research.” HRC-008 remains open. This draft follows the latest supplied brief for preparation only and does not resolve the original task sequence.

## Proposed study objectives

1. Collect concrete examples of recurring browser tasks from people who actually perform them.
2. Understand steps, decisions, workarounds, failures, and how participants decide the result is correct.
3. Explore constraints around access, privacy, policy, reliability, and human control without presuming that MANORAX is needed.
4. Identify counterexamples and existing satisfactory approaches as well as difficulties.

## Research hypotheses

These are hypotheses to investigate, not findings:

| ID | Proposed hypothesis | Proposed validation |
|---|---|---|
| RH-001 | Some users perform recurring browser activities | Neutral interviews; optional survey |
| RH-002 | Some repetitive activities consume meaningful active time | Self-report first; timed observation only under a separately approved protocol |
| RH-003 | Some existing browser automation needs maintenance | Ask for concrete past examples and counterexamples |
| RH-004 | Interface changes can disrupt supported workflows | Ask about actual incidents; controlled experiments belong to a later authorized task |
| RH-005 | Some users value verification of actual outcomes | Ask how success is currently checked and what errors matter |
| RH-006 | Some users prefer control over sensitive automation actions | Neutral scenario questions; do not execute actions |
| RH-007 | Local-first operation may provide practical value to some users | Ask about concrete data/location constraints before explaining the concept |
| RH-008 | Demonstration-based recording may reduce setup effort | Defer validation to later usability testing; not established by interviews alone |

No hypothesis has been supported or rejected by this preparation work.

## Research questions

Use open questions aligned with [RQ-006 through RQ-008 and RQ-012](problem-definition/RESEARCH_QUESTIONS.md):

- What browser activity has the participant repeated recently, and what triggers it?
- Which steps require judgment or verification, and where do errors or delays occur in practice?
- What tools or workarounds are used, and what works well enough today?
- What restrictions or concerns affect automation, data handling, and approval of actions?
- What evidence would convince the participant that the intended result was achieved?

These are proposed questions, not findings. Do not frame questions to elicit agreement with product concepts or capability names.

## Proposed method and sampling

- Method: one-on-one semi-structured conversation, approximately 22 minutes as proposed in the supplied task brief, using the draft [interview guide](USER_INTERVIEW_GUIDE.md). Treat timings as estimates; pilot the guide after approval and revise if it cannot be completed neutrally in the available time.
- Sampling: purposive selection across relevant task contexts; the 3–5 participants mentioned in the supplied task brief is a planning suggestion only, not a required or representative sample. Proposed flexible sub-targets are 1–2 professionals/analysts, 1–2 developers/QA engineers, and 1–2 students/freelancers, with the overall initial target capped at 3–5; not every group must reach its sub-target. Actual recruitment depends on safe availability and approved criteria.
- Eligibility: apply the existing [participant criteria](USER_RESEARCH_PARTICIPANT_CRITERIA.md) and the proposed [screening template](USER_RESEARCH_SCREENING_TEMPLATE.md).
- Recruitment: **not authorized or started**. Recruitment channel, message, eligibility handling, and owner approval must be decided before any contact.
- Recording: default to no audio/video recording and no screen sharing. If a future approved protocol needs recording, obtain explicit separate informed consent and define storage/access/retention first.
- Analysis: use the [analysis template](USER_RESEARCH_ANALYSIS_TEMPLATE.md) to summarize de-identified observations by task and evidence status; preserve disconfirming evidence and sampling limits. Do not turn a single report into a general claim.
- Optional questionnaire: the [survey draft](USER_SURVEY_QUESTIONNAIRE.md) is exploratory and not a validated scale. Do not calculate population estimates or imply representativeness from a convenience sample.
- Consent: use the [consent template](PARTICIPANT_CONSENT.md) only after owner review and any applicable legal/institutional review. No consent has been obtained.
- Participant tracking: the [participant register](PARTICIPANT_REGISTER.md) is blank. Assign a pseudonymous ID only after the approved process permits enrollment; keep any identity-to-code key outside the repository in an approved restricted system.
- Interview records: use the [blank interview record template](USER_INTERVIEW_RECORD_TEMPLATE.md) only in an approved restricted location after consent. Do not commit completed records or identifying information.
- Research-to-product traceability: connect each actual observation to a de-identified evidence reference, proposed user need, related existing requirement/module, and possible acceptance evidence using the [analysis template](USER_RESEARCH_ANALYSIS_TEMPLATE.md). This process does not approve a requirement or change MVP scope.

## Safety, consent, and privacy gates

Before recruitment or collection, an owner-approved protocol must specify the study purpose, voluntary participation, consent and withdrawal, data collected, access, storage location, retention/deletion, incident handling, and applicable institutional or legal review. See the [data-handling plan](USER_RESEARCH_DATA_HANDLING.md), which is intentionally pending owner decisions.

Do not ask participants to log into accounts, share credentials, expose private pages, provide confidential business records, or perform consequential actions. Do not collect names, contact details, account identifiers, private URLs, screenshots, cookies, or raw sensitive data in this repository. Pause and stop if sensitive information is disclosed or consent is unclear.

## Readiness and approval gates

Gate B can review these documents as conditional preparation. It does not authorize recruitment or research. Before any screening, contact, interview, survey distribution, recording, observation, or data collection:

- The owner must acknowledge the MNR-002.04 task-label conflict in HRC-008 or explicitly accept the conditional task label used for this preparation; retain the source conflict until authoritatively reconciled.
- DEP-001 and DEP-002 and the formal Phase 001 entry requirements must be resolved by the required evidence and owner authorization; this plan does not waive them.
- The owner must approve the study scope, participant criteria, consent process, recruitment channel, data minimization, storage, access, retention, withdrawal, and stop/incident conditions.
- The interview questions and survey wording must be reviewed for neutrality, and any applicable legal/institutional review must be completed.

Until all applicable gates are satisfied, status remains **planning prepared; study not authorized; no participants contacted**.

## Conditional handover

The supplied MNR-002.04 brief names MNR-002.05 “Actual User Research Analysis.” The existing tracker names MNR-002.05 “Competitor comparison matrix”; HRC-009 records this conflict. This plan and its templates are candidate handover materials only. Do not infer that participant research is authorized or automatically begin MNR-002.05.

## Provenance

Prepared from the owner-supplied MNR-002.04 task brief, the user's “next” instruction, repository research questions, target-user hypotheses, participant criteria, and current governance records. No external sources, interviews, participant data, or market evidence were used.
