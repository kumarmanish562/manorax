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

MNR-001.01 / EVD-001-001 (2026-12-06): actual model identifier and reasoning-effort setting NOT_EXPOSED in this session. No model choice or effort value inferred from the prompt's Medium recommendation. The available session capability was sufficient for repository inspection and documentation audit; no escalation, model switch, or resource measurement was recorded. See [session record](001-understand/sessions/MNR-001.01-session-01.md).

MNR-001.02 / EVD-001-002 (2026-12-06): actual model identifier and reasoning-effort setting NOT_EXPOSED in this session. The prompt's Medium recommendation is not actual metadata. Available capabilities were sufficient for public-source research and compliance documentation; no escalation, model switch, or resource measurement was recorded. See [session record](001-understand/sessions/MNR-001.02-session-01.md).

MNR-001.03 / EVD-001-003 (2026-12-07): actual model identifier and reasoning-effort setting NOT_EXPOSED in this session. The prompt's Medium recommendation was not treated as actual metadata. Available capabilities were sufficient for bounded repository analysis and conditional documentation; no escalation, model switch, or resource measurement was recorded. See [session record](001-understand/sessions/MNR-001.03-session-01.md).

MNR-001.01 continuation / EVD-001-004 (2026-12-09): actual model identifier and reasoning-effort setting NOT_EXPOSED. The prompt's recommendation was not treated as actual metadata. The available capability was used for a bounded repository handover verification and documentation update; no model switch or resource measurement was recorded. Human review remains pending. See [session record](001-understand/sessions/MNR-001.01-session-02.md).

Current documentation publication (2026-12-10): actual model identifier and reasoning-effort setting NOT_EXPOSED. The available capability was sufficient for reviewing the bounded documentation/evidence diff and local repository validation; no model switch or resource measurement was recorded. Commit `7a2e622c1afbb4acfe6be5d666dbcd8f4f3bacbf` was created on `dev`; publication was pending at log creation. See [Git Traceability Register](GIT_TRACEABILITY_REGISTER.md).

MNR-001.02 / EVD-001-005 (2026-12-10): actual model and reasoning effort NOT_EXPOSED. Available capability was sufficient for source text inspection and conditional requirements documentation; no model switch/resource comparison was performed. PDF visual renderer was unavailable and not installed. See [evidence record](001-understand/MNR-001.02/EVIDENCE_RECORD.md).

MNR-001.03 / EVD-001-006 (2026-12-10): actual model and reasoning effort NOT_EXPOSED. Available capability was sufficient for bounded official public-source review and compliance documentation; no model switch/resource comparison was performed. No authentication, registration or external write was performed. See [evidence record](001-understand/MNR-001.03/EVIDENCE_RECORD.md).

MNR-001.05 / EVD-001-007 (2026-12-11): actual model identifier and reasoning effort NOT_EXPOSED. Available capability was sufficient for bounded repository inspection and documentation updates. No model switch or resource comparison was performed. Personal task evidence remains unavailable; see [evidence record](001-understand/MNR-001.05/EVIDENCE_RECORD.md).

MNR-001.06 / EVD-001-008 (2026-12-11): actual model identifier and reasoning effort NOT_EXPOSED. Available capability was sufficient for local evidence-system reconciliation and documentation/template work. No model switch or resource comparison was performed. Research/experiments were not run; see [evidence record](001-understand/MNR-001.06/EVIDENCE_RECORD.md).

MNR-002.07 / EVD-001-015 (2026-12-12): actual model identifier and reasoning effort NOT_EXPOSED by the interface. The available capability was sufficient for bounded source research, criterion synthesis, traceable matrix/CSV preparation and local checks. No model switch or resource comparison was performed; no model recommendation is claimed as actual usage. See `001-understand/MNR-002.07/EVIDENCE_RECORD.md`.

MNR-002.08 / EVD-001-016 (2026-12-12): actual model identifier and reasoning effort NOT_EXPOSED by the interface. The available capability was sufficient for repository evidence synthesis, conditional opportunity analysis, documentation drafting and local checks. No model switch or resource comparison was performed; no prompt recommendation is claimed as actual usage. See `001-understand/MNR-002.08/EVIDENCE_RECORD.md`.

MNR-003.01 / EVD-001-017 (2026-12-12): actual model identifier and reasoning effort NOT_EXPOSED by the interface. Available capabilities were sufficient for bounded official-doc review, repository/environment inspection, experiment planning and local documentation validation. No model switch or resource comparison was performed; the prompt's High recommendation is not recorded as actual usage. See `001-understand/MNR-003.01/EVIDENCE_RECORD.md`.

MNR-003.02 / EVD-001-018 (2026-12-12): actual model identifier and reasoning effort NOT_EXPOSED by the interface. Available capabilities were sufficient for repository/phase-gate inspection, specification drafting and local documentation checks. No model switch or resource comparison was performed. See `001-understand/MNR-003.02/EVIDENCE_RECORD.md`.

MNR-003.03 / EVD-001-019 (2026-12-12): actual model identifier and reasoning effort NOT_EXPOSED by the interface. Available capabilities were sufficient for repository/gate inspection, privacy-limited event contract design, documentation and local checks. No model switch or resource comparison was performed. See `001-understand/MNR-003.03/EVIDENCE_RECORD.md`.

MNR-003.04 / EVD-001-020 (2026-12-12): actual model identifier and reasoning effort NOT_EXPOSED by the interface. Available capabilities were sufficient for repository/gate inspection, transformation/schema design, documentation and local checks. No model switch or resource comparison was performed. See `001-understand/MNR-003.04/EVIDENCE_RECORD.md`.

MNR-003.05 / EVD-001-021 (2026-12-12): actual model identifier and reasoning effort NOT_EXPOSED by the interface. Available capabilities were sufficient for repo/gate/runtime inspection, bounded execution-policy design, documentation and local checks. No model switch or resource comparison was performed. See `001-understand/MNR-003.05/EVIDENCE_RECORD.md`.

MNR-003.06 / EVD-001-022 (2026-12-12): actual model identifier and reasoning effort NOT_EXPOSED by the interface. Available capabilities were sufficient for repository/phase inspection, bounded repair-policy design, documentation and local checks. No model switch or resource comparison was performed. See `001-understand/MNR-003.06/EVIDENCE_RECORD.md`.

MNR-003.07 / EVD-001-023 (2026-12-12): actual model identifier and reasoning effort NOT_EXPOSED by the interface. Available capabilities were sufficient for repository/gate inspection, provenance and CSV verification contract design, documentation and local checks. No model switch or resource comparison was performed. See `001-understand/MNR-003.07/EVIDENCE_RECORD.md`.

MNR-003.08 / EVD-001-024 (2026-12-12): actual model identifier and reasoning effort NOT_EXPOSED by the interface. Available capabilities were sufficient for repository/test inventory, threat mapping, conditional safety planning and local documentation checks. No model switch or resource comparison was performed. See `001-understand/MNR-003.08/EVIDENCE_RECORD.md`.

MNR-003.10 / EVD-001-026 (2026-12-12): model family GPT-6 disclosed by the runtime; reasoning-effort setting not exposed, owner confirmed it was not visible to them. Careful evidence classification, feature tradeoffs and requirements analysis were required; no effort control or model switch was exposed or performed. See `001-understand/MNR-003.10/EVIDENCE_RECORD.md`.

MNR-003.11 / EVD-001-027 (2026-12-13): model family GPT-6 exposed by runtime; reasoning-effort setting NOT_EXPOSED. Evidence reconciliation and closure-governance analysis required; no effort control or model switch was exposed or performed. See `001-understand/MNR-003.11/EVIDENCE_RECORD.md`.

MNR-003.12 / EVD-001-028 (2026-12-13): model family GPT-6 exposed by runtime; reasoning-effort setting NOT_EXPOSED. Repository-wide evidence consolidation and formal transition analysis required; no effort control or model switch was exposed or performed. See `001-understand/MNR-003.12/EVIDENCE_RECORD.md`.
