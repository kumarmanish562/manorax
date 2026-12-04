# Codex Model Selection and Evidence Policy

## Model and effort selection

Choose the least sufficient available model and reasoning effort for the specific task. Recommendations below are starting points, not records of actual usage.

| Task profile | Starting effort |
| --- | --- |
| Straightforward documentation/configuration | Low |
| Research synthesis, planning, routine implementation/integration | Medium |
| Complex architecture, difficult debugging, security analysis | High when justified |
| Greater effort | Only when demonstrated complexity requires it |

Phase starting points: Phase 000 Low; 001 Medium; 002 Medium; 003 Medium–High; 004 Medium; 005 Medium–High; 006 Medium–High; 007 Low–Medium; 008 Medium; 009 Low–Medium. Reassess per task and available interface settings.

## Evidence record schema

For significant Codex activity, record:

- Evidence ID, task ID, phase, date/time and timezone.
- Activity and prompt/task reference.
- Actual tool/capability, model identifier and reasoning effort.
- Selection rationale.
- Modified files or artifacts.
- Validation commands and actual outcomes, including failures/skips.
- Remaining defects, risks and limitations.
- Sanitized evidence artifact paths.
- Genuine commit SHA, if one exists.

Use `unknown` or `not exposed` when the interface does not expose a value. Use `not run` when Codex was not executed. Never substitute recommendations for actual values or fabricate screenshots, logs, results, identities, or commits. Remove credentials, personal information, and sensitive browser data before preserving evidence.

## Validation and completion

Report what was actually checked and its limits. A successful command does not prove end-to-end behavior unless it directly validates that behavior. Keep drafted, implemented, tested, and verified states distinct. Do not mark task/phase completion without its actual acceptance evidence.
