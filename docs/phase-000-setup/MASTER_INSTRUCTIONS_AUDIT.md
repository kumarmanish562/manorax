# SET-004 Master Instructions Audit

## Scope and source material

This audit is based on the Master Project Instructions and SET-004 documentation supplied by the project owner, the repository's ADR-0001, and its SET-003 guide. No `AGENTS.md` existed before this integration. The Complete Development Handbook V3.0 was not supplied as an inspectable repository file and has not been independently reviewed; handbook reconciliation remains pending under SET-005.

## Preserved requirements

The repository copy preserves project identity and provisional status, project objective, competition scoring and deliverables, ten phases, proposed technology stack, engineering/security rules, document authority, model/effort discipline, evidence requirements, phase completion requirements, status rules, and final operating principle. See `docs/master/MASTER_PROJECT_INSTRUCTIONS.md`.

## Operational additions

`AGENTS.md` translates the governance into repository-level execution constraints. `CODEX_EVIDENCE_POLICY.md` makes model selection, evidence fields, validation claims, and completion states explicit. These documents supplement the supplied instructions and do not approve product architecture changes.

The master instructions identify Antigravity as the owner-specified primary IDE and OpenAI Codex as the primary AI engineering agent. This records intended tooling, not independent verification of installation or active integration. SET-006 contains environment observations and limitations.

The supplied SET-004 plan proposed phase entry/exit gate identifiers and an extended evidence schema. The evidence schema is incorporated. Entry, exit, and handover checks are documented in `docs/master/PHASE_HANDOVER_PROTOCOL.md`; these process checks do not replace unavailable Handbook V3.0 requirements.

## Configuration and validation status

- Master instructions saved in repository: yes.
- Repository development contract created: yes.
- Evidence policy created: yes.
- ChatGPT project settings updated: not performed / unverified.
- Configuration validation prompt run: not performed.
- Handbook V3.0 cross-reference: pending.
- Screenshots or settings export: not captured.
- Git commit: none.

SET-004 remains open pending owner-side configuration, actual verification evidence, and handbook review.

## Open dependencies and risks

- Verify the repository contract against Handbook V3.0 when available.
- Verify actual ChatGPT Project instructions were saved and returned accurately by a configuration audit.
- Preserve unresolved SET-002 name checks and SET-003 conversation/source verification.
- Review this initial AGENTS.md with broader repository conventions during SET-009.

## Definition of done

- [x] Supplied master instructions integrated.
- [x] Repository AGENTS.md created.
- [x] Codex evidence policy documented.
- [x] Repository contract alignment reviewed.
- [x] Phase protocol cross-reference reviewed.
- [x] Owner-specified Antigravity/Codex environment documented.
- [x] Actual configuration limitations recorded.
- [ ] Handbook V3.0 reconciliation complete.
- [ ] ChatGPT Project settings saved and verified with genuine evidence.
- [ ] Repository integration reviewed and committed.
