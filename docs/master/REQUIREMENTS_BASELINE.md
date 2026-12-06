# Interim Requirements Baseline

**Status:** Interim baseline extracted only from the owner-supplied Master Project Instructions. This is not an extraction from Handbook V3.0. `BASE-*` IDs are temporary administrative trace IDs, not original MNR IDs.

| Trace ID | Interim requirement | Source |
| --- | --- | --- |
| BASE-01 | Develop a local-first browser automation platform. | Master instructions, project objective |
| BASE-02 | Record user demonstrations. | Master instructions, project objective |
| BASE-03 | Generate reusable structured workflows. | Master instructions, project objective |
| BASE-04 | Execute tasks deterministically. | Master instructions, project objective |
| BASE-05 | Detect supported execution failures. | Master instructions, project objective |
| BASE-06 | Propose safe repairs. | Master instructions, project objective |
| BASE-07 | Verify actual outcomes. | Master instructions, project objective and engineering rules |
| BASE-08 | Do not execute unrestricted AI-generated browser code; constrain actions to validated structured workflows and supported operations. | Master instructions, engineering rules |
| BASE-09 | Require appropriate user approval before sensitive operations and respect authentication/permission boundaries. | Master instructions, engineering rules |
| BASE-10 | Protect credentials, session information, personal data, and sensitive browser information. | Master instructions, engineering rules |
| BASE-11 | Prioritize a reliable, secure, demonstrable, maintainable MVP over unnecessary expansion. | Master instructions, project objective |
| BASE-12 | Record actual Codex model identifiers, reasoning effort, activity, rationale, changes, validation, and evidence; mark unavailable values honestly. | Master instructions, Codex policy |
| BASE-13 | Preserve meaningful Git history and document decisions and limitations. | Master instructions, engineering rules |
| BASE-14 | Provide a public GitHub repository with authentic commits and AGENTS.md, a Codex Evidence Pack, and a live URL or runnable release; verify official rules under SET-012. | Master instructions, competition requirements |
| BASE-15 | Follow phases 000–009 and their completion/handover rules; do not start dependent phase execution without required handover. | Master instructions, lifecycle and completion rules |

## Scope limitations

The proposed technology stack is recorded in `MASTER_PROJECT_INSTRUCTIONS.md`; detailed architectural integration is unverified. The capability sequence above is a conceptual summary of the objective, not an approved runtime state machine. Detailed acceptance criteria, contracts, architecture, and original MNR mapping await Handbook V3.0.


## Source-location review (2026-12-04)

Reviewed all 15 interim rows against the actual repository copy of [Master Project Instructions](MASTER_PROJECT_INSTRUCTIONS.md). BASE-01?07 and BASE-11 derive from section 2; BASE-08?10 from section 6; BASE-12 from sections 6, 8 and 9; BASE-13 from sections 6 and 7; BASE-14 from section 3; BASE-15 from sections 4 and 10. These references support the stated owner-supplied requirements only. The [traceability matrix](REQUIREMENTS_TRACEABILITY_MATRIX.md) records phase association, implementation, verification and dependencies. No original Handbook requirement or MNR mapping was extracted. Competition criteria remain owner-supplied until SET-012 official verification.
