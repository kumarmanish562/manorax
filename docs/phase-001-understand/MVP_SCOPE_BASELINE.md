# Proposed MVP Scope Baseline — Handbook V3.0

**Status: extracted proposal; owner approval pending.** Source: supplied Handbook V3.0 PDF, §§3.2–3.5, pp.3–5; further components/security details §§4–9, pp.5–12. Not a PRD/SRS or architecture approval.

## Priority classification from source

- **P0 (essential):** browser recorder; structured ordered-step editor; workflow CRUD; replay; failure detection; deterministic repair proposals; outcome validation; human approval; version history/rollback; real dashboard/logs; permissions and artifact handling.
- **P1 (after P0):** scheduler; optional AI assistance; analytics; import/export UX; notifications; reusable templates; advanced visual workflow editing.
- **Future:** external integrations; desktop/mobile automation; collaboration; cloud browser fleets; enterprise identity; marketplace; autonomous agents.

## Proposed MVP boundaries

Chrome-compatible extension; authorized single-tab, top-level DOM interaction; supported deterministic actions; a separate Playwright context; one active run; controlled demo sites. Source exclusions include cross-origin frames, shadow DOM, multi-tab flows, payment actions, credential capture, CAPTCHA bypass, arbitrary user/AI script execution, and copying personal Chrome cookies. Local installation and demo site are sufficient; public hosting is optional. Manual authorized login may occur in a separate context.

## Minimum proposed workflows and success evidence

| Workflow | Proposed fixture | Outcome oracle |
|---|---|---|
| W-01 report download (flagship) | Record and replay report download; mutate locator; detect failure; propose and approve repair; include decoy/wrong CSV case. | Actual CSV exists; expected headers, row count and report identity match; incorrect output safely fails. |
| W-02 read-only extraction | Extract selected values from authorized fixture table. | JSON/CSV schema, expected fields and known fixture values match. |
| W-03 sandbox form | Fill only non-sensitive values in controlled test page; explicit approval if submitting. | Expected confirmation/values and no duplicate submission. |

This scope preserves the source's “proposed” status. The actual supported task, environment, approval gates, acceptance thresholds and security threat model require approved planning/design work. No workflow was implemented or executed by this task.
