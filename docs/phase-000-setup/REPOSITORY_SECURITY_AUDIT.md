# SET-014 Repository Security Audit

The initial audit covered 224 text files across tracked and non-ignored untracked scope, four binary previews, two blobs in reachable Git history, ignored-file names and the empty staged index. Pattern checks returned zero findings in the scanned text/history. The filename screen reported no matching sensitive files in scope. The environment template contained comments only. Raw author data and potential secret values were not printed.

The default ignore rules missed `credentials.json`, `cookies.json`, `browser-state.json`, `playwright-report/index.html` and `test-results/trace.zip`. These were synthetic path checks. No corresponding actual file or credential was detected. Narrow safeguards were added and 18 representative path checks passed, including intended public source and evidence. See [security evidence](../../evidence/000-setup/SET-014/SECURITY_VERIFICATION.md).

The public branch response reported `protected=false`. The detailed protection query returned HTTP 401. Private reporting route, rulesets, secret scanning, push protection and Dependabot controls remain unverified. Any future public commit needs an exact allowlist and fresh staged review. Binary metadata or pixel content and hidden/unreachable Git objects are outside the text scan. Four image files are registered brand previews with independently verified hashes.
