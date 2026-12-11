# Baseline Measurement Protocol

**Status:** Conditional protocol prepared; workflow-specific approval and actual measurements pending. Phase 001 remains PLANNED/NO-GO.

## Authority and scope

This protocol prepares a method for a later owner-run measurement. The owner authorized conditional documentation, not formal Phase 001 progression, account access, external browser activity, or any trial. Reuse the existing [Manual Task Baseline template](../../evidence/templates/MANUAL_BASELINE.md). The measurement dataset is [manual-baseline.csv](../../evidence/001-understand/MNR-002.02/manual-baseline.csv).

MNR-002.01 has not identified a personal workflow. W-01 report download remains only an illustrative technical demonstration. Before measurement, the owner must confirm the actual workflow, select it, define the procedure and correctness oracle, and authorize the environment and trial scope.

## Pre-trial record

Record, before collecting times:

- Owner-confirmed workflow ID/name, purpose, frequency, and approval reference.
- Authorized environment and site category; omit private URLs and account identifiers.
- Actual OS and browser/version; relevant hardware/network conditions only if they may affect the result.
- Repeatable starting state, required non-sensitive inputs, ordered procedure, expected output, and a fixed outcome oracle.
- Measurement date/timezone, timer source/resolution, trial categories, interruption rules, and interaction-counting convention.
- Any protocol deviation and its reason; do not redefine metrics after seeing results without recording a dated protocol revision.

Leave facts unknown until observed. Do not inspect browser history, cookies, credentials, private accounts, or confidential task data to fill this record.

## Trial preparation and procedure

1. **Confirm readiness.** The owner checks the approved environment, starting state, inputs, and expected output. No trial starts if scope or authorization is unclear.
2. **Familiarize separately.** If the owner approves the proposed strategy, perform one familiarization run. Label it `familiarization`; retain notes, but exclude it from baseline trial statistics.
3. **Reset consistently.** For each measured trial, restore the specified start state and inputs. Record material deviations before starting.
4. **Start the timer.** Start immediately before the first task action after readiness checks are complete.
5. **Perform manually.** The owner follows the documented manual steps. Do not use automation or count agent/browser actions as manual work.
6. **Record actions and events.** Count actions using the convention below; note errors, retries, waiting, and interruptions as they occur. Avoid recording sensitive values.
7. **Verify outcome.** Apply the fixed workflow-specific oracle. A click sequence alone is not success.
8. **Stop the timer.** Stop after the intended output is available and the required correctness checks have been completed. Record elapsed, active, waiting, outcome, and event notes.
9. **Preserve the trial.** Keep successful, failed, interrupted, and incomplete records. Never delete an unfavorable result or convert missing data to zero.

## Timing and event definitions

- **Elapsed seconds:** wall-clock interval from the start event through completed output verification. It includes active work, system wait, and interruptions occurring after start. Record seconds consistently using the same timer method.
- **Active seconds:** time spent directly performing or verifying task actions. Exclude passive system processing and unrelated interruptions.
- **Waiting seconds:** passive task-related delay (for example, page loading or file generation) during which no task action is performed. Do not include unrelated interruptions.
- **Interruptions:** unrelated pauses after the start event. They remain included in elapsed time, are excluded from active and waiting time, and must be described in `notes`; record interruption duration there if practical. Thus `active_seconds + waiting_seconds` need not equal elapsed time. The nonnegative remainder includes interruption time and timer/rounding gaps.
- **Validity constraint:** active and waiting values must each be nonnegative and their sum must not exceed elapsed time. If interruptions are timed, they should fit within the remainder, allowing for timer resolution.
- **Timing boundary:** start before the first workflow action and stop only after outcome verification. Preparatory setup before the start event is outside task elapsed time; any setup cost that matters to a later automation comparison must be measured and reported separately.

## Interaction counting

Use one `actions` count per purposeful manual interaction under a convention fixed before trials. Count a click as one action; count entering or replacing a field's value as one keyboard-input action rather than counting each keystroke; count a navigation command as one action. Count each retry as additional actions actually performed. Do not count passive loading as an action. If practical, note click, keyboard, and navigation subtotals in `notes`; the approved CSV schema stores the aggregate count. Record errors and retries as nonnegative counts, not inferred from elapsed time.

## Trial classes and raw data

- `trial_type`: `familiarization` or `measured`.
- `outcome`: `PASS`, `FAIL`, or `INCOMPLETE`; `PASS` requires the oracle to pass, not merely task steps to finish.
- `interrupted`: `true` or `false`. Describe interruption details in sanitized notes.
- Include every started trial in the CSV. Keep incomplete trials and failures; do not use them in success-only duration summaries, but report them separately. Do not exclude completed failures from the success-rate denominator.
- Empty cells mean unknown/not recorded. Zero means an observed zero only when actually measured.
- Keep notes and evidence references sanitized. Do not include credentials, cookies, private URLs, account names, confidential report contents, or raw personal data.

The proposed trial strategy is one separate familiarization trial, a minimum of five measured trials, and ten where practical. These are research proposals, not official requirements. The owner must approve the strategy before trials. If there are fewer trials, report the actual sample size and limitation without implying completion of the proposal.

## Statistical analysis after genuine observations

Use measured trials only for the baseline; report familiarization separately. Report started, completed, successful, failed, incomplete, and interrupted counts. Define:

- **Observed success rate:** successful completed measured trials divided by all completed measured trials, multiplied by 100. If no measured trial is completed, report `NOT CALCULATED`.
- **Elapsed/active summaries:** report mean, median, minimum, maximum, and sample standard deviation for successful trials, and separately describe all completed trials where useful. State the denominator. Sample standard deviation uses `n−1`; report `NOT CALCULATED` when fewer than two applicable observations exist.
- **Errors/retries/actions:** summarize actual counts and retain individual trial rows. Do not infer counts for missing observations.
- **Weekly effort:** calculate only if the owner supplies actual frequency. State the frequency source (recalled or measured); do not convert an unconfirmed frequency into an estimate.

For observations `x₁ … xₙ`, mean is `Σxᵢ / n`; median is the middle sorted value (or the average of the two middle values); sample standard deviation is `sqrt(Σ(xᵢ − mean)² / (n − 1))` for `n ≥ 2`. Weekly manual effort in minutes is `median successful active seconds × confirmed weekly frequency / 60`. Future active-time reduction is `(manual active seconds − assisted active seconds) / manual active seconds × 100`, defined only for a positive manual baseline and comparable, outcome-verified trials. Do not calculate any of these without the corresponding genuine values.

Manually or programmatically cross-check calculations against the raw CSV. Preserve the raw observations and record formulas, denominators, exclusions, and limitations.

## Future comparison and privacy

Compare only equivalent workflow versions, inputs, start state, environment, and correctness oracle. Report elapsed time and active human time separately. Include automation setup, approvals, repairs, waiting, retries, failure rate, and maintenance costs; do not claim net savings from run time alone. No assisted comparison is possible until an implemented system and actual assisted trials exist.

Use the least sensitive data possible, prefer controlled fixtures for any later technical demonstration, and stop if authorization is unclear or the output may trigger a sensitive side effect. This protocol itself authorizes no browser or external action.
