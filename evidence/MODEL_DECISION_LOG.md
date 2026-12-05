# Model Decision Log

Earlier rows retain their original session/snapshot context. Current dated refresh sections supersede stale-state summaries without rewriting historical evidence.
Actual model and reasoning settings are recorded only when exposed by session metadata. Prompt recommendations are not usage evidence.

| Task / evidence | Actual model | Actual effort | Selection rationale | Alternatives/escalation | Actual validation / limitations |
| --- | --- | --- | --- | --- | --- |
| SET-001 / EVD-000-001 | NOT_EXPOSED | NOT_EXPOSED | Not captured in available record | NOT_RECORDED | Existing task record only |
| SET-002 / EVD-000-002 | NOT_EXPOSED | NOT_EXPOSED | Not captured in search log | NOT_RECORDED | Public-source screening only; no legal opinion |
| SET-003 / EVD-000-003 | NOT_EXPOSED | NOT_EXPOSED | Not captured | NOT_RECORDED | Interface verification pending |
| SET-004 / EVD-000-004 | NOT_EXPOSED | NOT_EXPOSED | Not captured | NOT_RECORDED | ChatGPT settings pending |
| SET-005 / EVD-000-005 | NOT_EXPOSED | NOT_EXPOSED | Not captured | NOT_RECORDED | Handbook unavailable |
| SET-006 / EVD-000-006 | NOT_EXPOSED | NOT_EXPOSED | Existing record says no inference made | NOT_RECORDED | Environment outputs in evidence files |
| SET-007 / EVD-000-007 | NOT_EXPOSED | NOT_EXPOSED | Existing record says no inference made | NOT_RECORDED | Isolated local Git smoke test |
| SET-008 / EVD-000-008 | NOT_EXPOSED | NOT_EXPOSED | Session metadata unavailable | NOT_RECORDED | No production commit or publication |
| SET-009 / EVD-000-009 | NOT_EXPOSED | NOT_EXPOSED | Session metadata unavailable | NOT_RECORDED | Link/consistency scans recorded |
| SET-010 / EVD-000-010 | NOT_EXPOSED | NOT_EXPOSED | Actual interface model/effort not exposed; no value inferred | No model escalation recorded | See EVD-000-010 validation records; resource usage/duration not measured |
| SET-011 / EVD-000-011 | gpt-6.2-sol | NOT_EXPOSED | Model reported by runtime, separate selection rationale unavailable | No model change recorded | Brief suggests Medium for backlog and configuration, Low for routine work |
| SET-012 / EVD-000-012 | gpt-6.2-sol | NOT_EXPOSED | Actual runtime model disclosed, separate selection rationale unavailable | No model change recorded | Brief suggests Medium for competition analysis and Low for routine work |
| SET-013 / EVD-000-013 | gpt-6.2-sol | NOT_EXPOSED | Runtime model disclosed, independent selection rationale unavailable | No model change recorded | Brief suggests Medium for design/accessibility and Low for exports |
| SET-014 / EVD-000-014 | gpt-6.2-sol | NOT_EXPOSED | Runtime model exposed, no independent selection rationale | No model change recorded | Medium recommended by brief, High conditional |
| SET-014 current continuation / EVD-000-014 | gpt-6.1-sol | NOT_EXPOSED | Current assigned model; reasoning setting not exposed | No switch; scoped local repository audit and documentation refresh | N/A; recommendation remains distinct from actual setting |


| SET-015 / EVD-000-015 | gpt-6.2-sol | NOT_EXPOSED | Runtime model exposed; rationale/effort unavailable | No model switch recorded | See SET-015 model/session records; no token/resource measurement |
Starting recommendations live in `docs/master/MODEL_SELECTION_POLICY.md`. No token-consumption, model-switch, or resource measurement is claimed here.


## Current refresh decision (2026-12-04)

Task SET-010 / EVD-000-010: actual current model gpt-6.1-sol; effort NOT_EXPOSED. Existing model used for a bounded local evidence/provenance audit; no model switch or alternative-model experiment performed. Medium/Low in the brief remain recommendations, not actual effort. No token/resource/duration measurement available. Actual results are in [current verification](000-setup/SET-010/EVIDENCE_VERIFICATION.md). Later SET-002?009 narrative records disclose their own session metadata; these are repository claims, not independent authentication of original platform metadata. Preserve older NOT_EXPOSED values for older sessions.


Current SET-012 (2026-12-04): actual gpt-6.1-sol; effort NOT_EXPOSED. Existing available model used for bounded source/requirements review, no switch/escalation or alternative-model experiment. Medium/Low are prompt recommendations only. Resource measurements unavailable. Official model/effort acceptance rules unresolved; see [model record](000-setup/SET-012/MODEL_SELECTION_RECORD.md).

SET-013 continuation 2026-12-05: current actual model gpt-6.1-sol; reasoning effort NOT_EXPOSED. Used for bounded asset/document review and local static validation; the already-completed asset-generation session retains its separately recorded model. No model/resource experiment. Evidence: [session record](000-setup/SET-013/CODEX_SESSION_RECORD.md).

SET-013 owner-selection continuation 2026-12-05: gpt-6.1-sol; reasoning effort NOT_EXPOSED. Design derivation, raster exports, proof rendering and local validation. Prior asset-gen model remains gpt-6.2-sol. No independent resource comparison. See current [session record](000-setup/SET-013/CODEX_SESSION_RECORD.md).
