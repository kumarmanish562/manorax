# MNR-003.01 — Proposed Prototype Scope

**Status:** Conditional experiment boundary for later owner approval; no prototype code or environment created.

## Included in the feasibility prototype proposal

- A local-only synthetic report page and synthetic CSV data.
- A narrowly permissioned MV3 extension concept to capture supported, non-sensitive interactions on that fixture.
- Structured JSON workflows with ordered typed actions, strict validation and an explicit local-origin allowlist.
- Playwright-driven deterministic handlers for only the approved actions.
- Failure classification and deterministic repair candidate evaluation; ambiguity must stop.
- Explicit human approval before changed-locator replay, bound to exact workflow ID/version, candidate, origin and operation.
- Independent file/content verification and proposed revision persistence after a verified approved run.
- Positive, negative and security checks under predeclared conditions.

## Proposed actions

`navigate`, `click`, `fill` for non-sensitive fields only, `select_option`, bounded `wait_for`, `download`, and declarative `assert`. Exact fields, locator strategies, maximum timeouts and origin syntax remain to be specified and approved with the schema. Default-deny any unknown action or field.

## Explicit exclusions

Production React dashboard, general FastAPI service, production authentication, cloud/enterprise integrations, scheduler, general-purpose AI agent, arbitrary JavaScript/eval, shell execution, password/OTP/card capture or entry, CAPTCHA/authentication bypass, payment actions, real accounts, private sessions/cookies, external origins, broad multi-tab/frame automation, unrestricted file paths, unbounded retries or automatic repair execution.

Optional AI is outside the baseline. It must not produce executable browser code. If later studied, restrict it to a candidate proposal that is schema-validated and subject to the same allowlist and exact human approval.

## Isolation and data handling proposal

Use a fresh browser context/profile per run, an exact loopback origin, synthetic data, a unique temporary download directory, fixed output oracle, bounded timeouts and cleanup policy. Do not access the user's personal browser profile. Do not retain secrets or private data in traces. Log only sanitized workflow/test identifiers and decisions.

This scope is not production scope approval and does not authorize MNR-003.02 fixture construction.
