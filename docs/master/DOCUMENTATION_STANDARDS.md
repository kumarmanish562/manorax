# Documentation Standards

- Status: Initial repository standard; source reconciliation with Handbook V3.0 blocked.
- Owner: Project owner; task execution and consistency review recorded in task evidence.

## Structure and language

- Use Markdown with one H1 per file, ordered H2/H3 sections, concise paragraphs, and tables for structured records.
- Use uppercase filenames for stable governance records; use descriptive lowercase names for code/configuration where consistent with the repository.
- Refer to repository files with relative Markdown links. Keep paths/case exact and label planned/unavailable destinations explicitly.
- Prefer one authoritative policy document and link to it rather than maintaining multiple competing copies.

## Traceability and status

- State each document’s purpose, status, source provenance, version where applicable, approval authority, scope, and dependencies.
- Preserve original requirement/task identifiers. Prefix temporary administrative identifiers and explicitly distinguish them from original MNR IDs.
- Quote or cite source section/page precisely when available. Mark unavailable source locations as unavailable; never invent them.
- Use statuses such as `DRAFT`, `INCOMPLETE`, `BLOCKED`, `OWNER_APPROVAL_REQUIRED`, `NOT_VERIFIED`, `PARTIALLY_VERIFIED`, `VERIFIED`.
- Document proposed decisions as proposed; record context, alternatives, consequences, security implications, approval, validation, and genuine commit reference in ADRs.

## Versioning and code examples

- Version only documents with an intentional version lifecycle. Do not infer release versions or dates.
- Label code/configuration snippets as examples where they are not executed. Use language-tagged fenced code blocks and safe placeholders.
- Record commands and their actual outputs/exit codes in evidence records, not as purportedly executed examples in policy docs.

## Evidence, links, and review

- Link evidence IDs to real evidence paths and separate observations from conclusions.
- Sanitize secrets, personal information, and browser data. Do not create evidence placeholders that imply an action occurred.
- Check relative links and required file paths before marking documentation verified. Mark planned phase artifacts incomplete.
- Review conflicts, duplicated policy, unsupported implementation claims, and source status; record unresolved matters for owner review.
