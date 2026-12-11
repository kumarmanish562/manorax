# Manual Task Baseline Measurement

**Status:** Documentation prepared; actual workflow and measurements pending. Phase 001 remains PLANNED/NO-GO.

## Document control

- Phase/task: 001 / MNR-002.02 (owner-supplied task label; source mapping unverified)
- Evidence: [EVD-001-010](../../evidence/001-understand/MNR-002.02/EVIDENCE_RECORD.md)
- Dataset: [header-only manual-baseline.csv](../../evidence/001-understand/MNR-002.02/manual-baseline.csv)
- Method: [Baseline Measurement Protocol](BASELINE_MEASUREMENT_PROTOCOL.md)
- Related workflow: [MNR-002.01 provisional workflow record](SELECTED_WORKFLOW.md)

## Objective and current workflow status

The objective is to measure genuine manual elapsed time, active effort, waiting, interactions, errors, retries, interruptions, and verified outcomes for an owner-confirmed workflow. MNR-002.01 currently has **no confirmed personal workflow**. W-01 report download is only a proposed technical demonstration and cannot serve as the personal baseline without owner confirmation and an authorized test environment.

| Required input | Current status |
|---|---|
| Confirmed personal workflow and owner approval | PENDING OWNER INPUT |
| Actual site or authorized environment | PENDING OWNER INPUT / authorization |
| Reproducible starting condition and procedure | PENDING OWNER INPUT; provisional W-01 outline is illustrative only |
| Required inputs and expected output | PENDING OWNER INPUT / test specification |
| Workflow-specific correctness oracle | PENDING OWNER INPUT / approval |
| Measurement environment and date | PENDING until actual trials |
| Actual trial observations | NOT COLLECTED |

## Measurement environment record

Complete only immediately before authorized trials and retain only relevant, non-sensitive details.

| Field | Actual value |
|---|---|
| Operating system/version | PENDING OWNER INPUT / actual observation |
| Browser/version | PENDING OWNER INPUT / actual observation |
| Relevant hardware | PENDING; record only if it may affect timing |
| Authorized environment/site category | PENDING OWNER INPUT / authorization; do not record private URLs |
| Network condition | PENDING actual observation; note only material conditions |
| Starting state and required inputs | PENDING OWNER INPUT |
| Expected output and verification oracle | PENDING OWNER INPUT |
| Measurement date/time and timezone | PENDING until actual trial |

## Dataset and trial coverage

The raw dataset is a header-only CSV. It contains no sample or fabricated rows. Keep familiarization and measured trials distinct. The proposed plan is one familiarization trial, at least five measured trials, ten where practical, and additional trials only when observed variation justifies them. These quantities are proposed methodology, not official competition requirements. Record every completed failure and interruption; retain incomplete attempts with their status when they were started under the approved protocol.

## Results and descriptive statistics

All values below remain **NOT COLLECTED** until genuine trials exist.

| Result | Value |
|---|---|
| Familiarization trials | NOT COLLECTED |
| Measured trials started / completed | NOT COLLECTED |
| Successful / failed / incomplete / interrupted | NOT COLLECTED |
| Mean and median elapsed time | NOT CALCULATED |
| Mean and median active time | NOT CALCULATED |
| Waiting time and interactions | NOT COLLECTED |
| Minimum / maximum successful elapsed time | NOT CALCULATED |
| Sample standard deviation | NOT CALCULATED; requires at least two applicable observations |
| Observed success rate | NOT CALCULATED |
| Errors and retries | NOT COLLECTED |

For completed measured trials, success rate is `successful completed measured trials / all completed measured trials × 100`; failed completed trials remain in the denominator. Incomplete trials and the separate familiarization trial are reported separately. Report successful-trial timing summaries separately from all-completed-trial timing; never hide failures. Small owner samples describe only observed trials and are not representative population estimates.

## Findings, limits, and comparison readiness

No personal baseline, productivity benefit, or finding is established. The protocol is not yet executable because the workflow, environment, starting state, and correctness oracle remain unknown. A later MANORAX comparison must use equivalent tasks, inputs, starting conditions, environment, and output checks. Report elapsed time and active human effort separately, plus setup, approvals, waiting, repair, retries, maintenance, and outcomes. Do not state a productivity improvement until actual assisted trials exist.

## Review and handover

- Protocol authorization: Owner authorized conditional documentation on 2026-12-11; formal Phase 001 entry is not authorized.
- Trial authorization/review: PENDING; no trial performed.
- Owner review of results: PENDING; no results exist.
- Next task: No MNR-002.03 handover is prepared by this conditional record.
- Commit/push: None for this task; not authorized by the conditional implementation approval.
