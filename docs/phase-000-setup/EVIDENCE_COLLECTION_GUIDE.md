# Evidence Collection Guide

Use this practical workflow for each approved engineering task. Follow `docs/master/CODEX_EVIDENCE_POLICY.md`; this guide is not a claim that any activity has run.

1. Confirm task scope, approved source, acceptance criteria, and dependencies.
2. Choose a suitable available Codex capability/model and the lowest sufficient reasoning effort. Record actual values only when exposed.
3. Preserve the sanitized prompt actually submitted. Mark prompts prepared but not submitted separately.
4. Perform only authorized work. Record actual changed paths and distinguish local edits from committed/published files.
5. Run relevant validation. Capture command, relevant sanitized output, exit code, failures, corrections, and revalidation.
6. Review evidence for secrets, personal data, browser state, private paths, and third-party confidential content. Redact or exclude sensitive material before public tracking.
7. Classify the artifact by source and status. Link it to a task evidence ID and register the actual path.
8. Record genuine Git references, or state `none`/`pending`; never invent or backdate commits.
9. Update validation, capability/lifecycle, risk, and gap registers only where supported by actual results.
10. Prepare a handover listing completed and incomplete work, dependencies, actual validation, evidence, and next authorized scope.

Required evidence for a task depends on its acceptance criteria. Use concise sanitized text output when sufficient; screenshots are optional and only useful when they establish relevant UI state. Never capture unrestricted terminal transcripts. Never treat this guide, a blank template, or a prompt as evidence of implementation.


For a follow-up session, preserve existing captured prompts/logs, add a new prompt iteration and dated record, and link to actual source captures instead of repeating complete logs across registers. Label retrospective register entries with their source date; do not replace historical failures or infer unavailable model/effort values. File snapshots should state their cutoff and exclude self-hashing.
