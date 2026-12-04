# Security Policy

## Status and scope

This policy describes current project handling rules and intended controls. Manorax is in Phase 000; production security controls and browser automation behavior have not been implemented or validated. Report security gaps as open until evidence demonstrates remediation.

## Reporting a vulnerability

No verified private security contact or reporting process is configured. Do not submit credentials, browser cookies, tokens, personal browser data, or an unredacted exploit through a public issue. A private reporting mechanism, exact contact route, and response expectations must be established and verified before the repository invites external vulnerability reports.

## Responsible disclosure

Coordinate vulnerability details privately once a verified route exists. Avoid public disclosure of exploitable details before the owner has had a reasonable opportunity to review and address the issue. No response timeline or safe-harbor terms have been approved; these remain to be defined alongside the private contact mechanism.

## Required handling principles

- Store credentials in an approved secret manager or local environment configuration; never commit `.env`, tokens, private keys, or passwords.
- Keep `.env.example` limited to safe comments/placeholders until approved configuration names are defined.
- Isolate browser profiles and sessions. Never collect, commit, log, or attach cookies, authentication tokens, storage state, or private browser content as evidence.
- Protect local databases and backups that may contain workflow definitions, browser data, or personal information. Encryption, retention, and deletion controls are not yet designed.
- Represent automation as validated structured workflows and supported operations. Do not execute unrestricted AI-generated browser code.
- Limit workflow repair to bounded, reviewable actions. Sensitive or consequential operations require owner/user approval. Repair design is not yet specified.
- Verify real workflow outcomes; command completion or UI action alone is not proof of success.
- Redact secrets and personal data from logs, screenshots, diagnostics, and Codex evidence before storage or publication.
- Review dependencies and sources before adoption. Automated dependency scanning is not configured or verified.
- Obtain authorization before external network operations that change state, including repository publication, deployments, purchases, or account configuration.

## Current limitations

No application threat model, security architecture, browser permission model, data retention policy, vulnerability response SLA, private security inbox, secret-scanning configuration, or implemented runtime controls have been verified. These remain future design/review work; no security certification or guarantee is claimed.
