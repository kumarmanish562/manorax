# GitHub Verification — EVD-000-007

- Status: PARTIALLY_VERIFIED
- Local remote URL: `https://github.com/kumarmanish562/manorax.git`
- Public profile: a public `kumarmanish562` profile was accessible in web search. It does not establish which identity supplied local Git access or repository namespace control.
- Initial sandboxed `git ls-remote --heads origin` failed to connect to `github.com:443`, exit 1. After approval for the read-only network request, it succeeded and returned `42d8b99cedf8cb79c40be1048024749c39593634 refs/heads/main`, matching local `HEAD`.
- GitHub CLI: `gh` was not found on PATH in the prior environment inspection.
- `gh auth status` / `gh api user`: NOT_RUN.
- SSH: NOT_SELECTED / NOT_RUN.
- Repository creation/push: NOT_PERFORMED (belongs to SET-008).

The direct GitHub repository URL could not be opened by the web inspection tool; the successful `git ls-remote` verifies that the configured remote responds and exposes `main`. This does not independently confirm account authentication, namespace ownership/control, repository administration rights, or default-branch settings in the GitHub UI. Do not create or replace the repository during SET-007.
