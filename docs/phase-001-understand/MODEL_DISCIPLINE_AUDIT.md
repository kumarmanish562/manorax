# MNR-003.11 — Model and Reasoning-Effort Audit

## Method

Reviewed the model decision log, Codex usage log, evidence register, task evidence records and the current runtime exposure. Distinguished recorded actual settings from prompt recommendations and absent data.

## Findings

- Historical task records commonly report model and/or effort as `NOT_EXPOSED`; this is an honest limitation but leaves retrospective selection rationale unverified.
- Some records identify GPT-6 from runtime; MNR-003.10 reports that reasoning effort was not exposed and the owner confirmed it was not visible to them.
- For this MNR-003.11 audit, runtime model family exposed: **GPT-6**; actual reasoning-effort setting: **not exposed**. No model switch, effort adjustment, or controlled model/resource comparison occurred.
- Task brief recommendations such as High are recommendations, not actual usage evidence.
- Exact historic session IDs, per-session selected settings and full prompt-to-output traceability are incomplete; no identifiers/settings have been backfilled.

**Assessment:** partial historical traceability; current actual model-family evidence available, effort unknown/not exposed. Model discipline cannot be scored numerically from the available record. Record future exposed values contemporaneously as required by `docs/master/CODEX_EVIDENCE_POLICY.md`.
