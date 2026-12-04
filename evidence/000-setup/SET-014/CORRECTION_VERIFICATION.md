# SET-014 Correction Verification

| ID | Before | After evidence |
| --- | --- | --- |
| CA-01 | Five tested sensitive-output paths were unignored | All six newly covered path cases return 0 when tested quietly, all 18 expected ignore decisions match. Retest command exit 0 |
| CA-02 | One incorrect link path to SET-010 status | Path replaced with real file, repository-wide link re-scan confirms closure |
| CA-03 | Synthetic failing native command's output accepted by lookup helper | AST parse passes. Corrected helper drops stdout on exit 7 and preserves a successful Node query. Executable path removed from details by inspection |
| CA-04 | SVG text auto and EOL unspecified under core.autocrlf=true | SVG text and LF set, PNG remains binary, PowerShell LF and example CMD CRLF confirmed |
| CA-05 | README lacked current public snapshot or accurate asset status | Local wording checked against Git/API and SET-013. Existing unrelated README work preserved |

The first retest harness referenced an uninitialized PowerShell parser-result variable. It stopped before executing the checks with exit 1. Initializing variables corrected the harness and the rerun passed. No repository rollback was needed.
