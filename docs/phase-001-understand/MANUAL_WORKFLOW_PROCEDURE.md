# Manual Workflow Procedure

**Status:** Reusable procedure template prepared; no owner workflow has been observed or selected. W-01 notes below are illustrative only.

## A. Owner-confirmed workflow record (complete only from actual owner input)

| Field | Record |
|---|---|
| Workflow ID / name | PENDING OWNER INPUT |
| Purpose and personal relevance | PENDING OWNER INPUT |
| Site or authorized environment (no private URL) | PENDING OWNER INPUT |
| Frequency (recalled or measured) | PENDING OWNER INPUT |
| Authorized access and permission boundary | PENDING OWNER INPUT |
| Starting condition / browser state | PENDING OWNER INPUT |
| Required inputs | PENDING OWNER INPUT |
| Expected final output | PENDING OWNER INPUT |
| Success verification | PENDING OWNER INPUT |
| Sensitive information to exclude | PENDING OWNER INPUT |

## B. Observed manual steps (fill from owner account or an authorized observation)

| # | Action and target description | Input / decision | Expected intermediate result | Actual difficulty or failure | Evidence/source |
|---:|---|---|---|---|---|
| 1 | PENDING OWNER INPUT | PENDING OWNER INPUT | PENDING OWNER INPUT | PENDING OWNER INPUT | PENDING OWNER INPUT |
| 2 | PENDING OWNER INPUT | PENDING OWNER INPUT | PENDING OWNER INPUT | PENDING OWNER INPUT | PENDING OWNER INPUT |
| 3 | PENDING OWNER INPUT | PENDING OWNER INPUT | PENDING OWNER INPUT | PENDING OWNER INPUT | PENDING OWNER INPUT |

Add/remove rows after genuine steps are supplied. Do not describe a click as successful completion without checking the intended output.

## C. Conditional W-01 demonstration outline (not a personal procedure)

Only for a future authorized controlled fixture or explicitly authorized environment; no external interaction occurred during preparation.

| # | Illustrative action | Preconditions / input | Expected result to verify |
|---:|---|---|---|
| 1 | Open the approved report page | Approved origin and controlled test account/data, if applicable | Correct report page is visible |
| 2 | Choose the predeclared report and filters | Fixed report identity, date range, and filter values | Displayed report matches the test specification |
| 3 | Request CSV export | Export action is within the authorized scope | A candidate file is produced |
| 4 | Verify the file and its content | Fixed output oracle defined before a trial | File passes the proposed checks in section D below |

Actual target elements, values, page conditions, errors, and recovery steps remain **NOT DEFINED**. This outline must not be presented as observed or run.

## D. Conditional output verification criteria for a CSV report

Define the expected values and acceptance oracle before any trial. Where relevant, check:

- The expected file exists in the designated output location, is readable, and is the file produced by the run.
- CSV parsing succeeds with the agreed encoding and delimiter.
- Required headers and report identity match the predeclared specification.
- Required data conditions (such as date/filter scope, required fields, and permitted row-count constraints) match known expected data.
- Empty, stale, unrelated, malformed, or otherwise incorrect output is rejected.
- Record only pass/fail and sanitized evidence; exclude account identifiers, private URLs, secrets, and report contents that contain personal or confidential data.

These are proposed checks, not yet an approved test oracle. No file or CSV has been generated or inspected for MNR-002.01.

## E. Safety and future baseline boundaries

- Use only approved origins and a defined, least-privilege environment.
- Do not capture credentials, passwords, OTPs, cookies, browser history, or confidential records.
- No payment, authentication/CAPTCHA bypass, private-account access, or arbitrary generated browser code.
- No execution or timing under this preparation task. MNR-002.02 requires its own readiness, authorization, protocol, actual owner-run trials, and genuine data.
- Record interruptions, failed outcomes, and retries if trials are later authorized; never fabricate or discard unfavorable results.
