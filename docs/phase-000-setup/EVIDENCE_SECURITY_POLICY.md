# Evidence Security and Privacy Policy

- Status: Repository policy prepared; no encryption, access-control, or security scanning service is claimed as implemented.
- Scope: Evidence before local storage, staging, commit, or external publication.

## Do not record

- API keys, passwords, access/refresh tokens, cookies, private SSH keys, recovery codes, or saved-password material.
- Browser authentication state, profile directories, session storage, private page content, or account identifiers not needed for verification.
- Sensitive local database contents, personal email addresses, home-directory paths, private workspace details, or third-party confidential data.
- Unredacted screenshots, terminal transcripts, Git diffs, logs, prompts, or environment output that expose sensitive values.

Use synthetic values only for tests and label them clearly. Do not include private browser state or raw secrets in public evidence. If restricted evidence is genuinely necessary, keep the minimum sanitized record in an owner-authorized restricted location outside public Git tracking; this repository does not provide or claim such storage controls.

## Redaction and review

Before evidence is staged or shared, review actual files and the staged diff for secrets, private email, local filesystem paths, personal information, browser data, and third-party confidential information. Redact the value and preserve a note that redaction occurred without recording the removed value. Do not capture unrestricted terminal output. If in doubt, omit the sensitive artifact and record the limitation.

Evidence publication requires the same explicit authorization as the surrounding repository changes. Local presence is not publication approval. Git ignore rules do not remove already tracked files. No raw SET-010 credentials or browser data were inspected or stored.
