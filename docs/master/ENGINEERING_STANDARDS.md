# Engineering Standards

- Status: Repository working standard based on owner-supplied Master Project Instructions and root `AGENTS.md`; Handbook V3.0 reconciliation blocked.
- Scope: Future development work after its phase is authorized. This document does not authorize Phase 000 production implementation.

## Engineering

- Prefer simple, maintainable, deterministic solutions that meet approved MVP requirements.
- Preserve the proposed stack unless an owner-approved and documented change is made.
- Use explicit contracts and validate inputs and outcomes. Architecture-specific details await Phase 003 and Handbook V3.0.
- Avoid optional scope until required MVP behavior is working.
- Keep source, documentation, tests, configuration, and evidence traceable to approved requirements.

## Security and privacy

- Never commit credentials, tokens, private keys, personal data, browser profiles, cookies, or authentication state.
- Keep browser operations structured, bounded, and validated; never execute unrestricted AI-generated browser code.
- Require appropriate approval for sensitive operations; respect authentication and permission boundaries.
- Minimize, redact, and protect logs and evidence. See root `SECURITY.md`.

## Quality and validation

- Add relevant tests for implemented behavior when implementation is authorized.
- Run checks that directly validate the changed behavior; record exact commands, exit codes, failures, skips, and limitations.
- Distinguish proposed, drafted, implemented, tested, and verified.
- Do not claim end-to-end success from command invocation alone.

## Change management

- Inspect instructions, source, history, and working-tree state before editing.
- Keep changes scoped; document conflicts and owner decisions rather than silently resolving them.
- Preserve meaningful Git history; review staged files and sensitive content; do not commit/push automatically.
- Follow [commit conventions](../phase-000-setup/COMMIT_CONVENTIONS.md) and [handover protocol](PHASE_HANDOVER_PROTOCOL.md).

These standards are provisional repository guidance pending source reconciliation; they do not add application requirements.
