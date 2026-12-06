# MANORAX Commit Conventions

Use Conventional Commit-style messages:

`type(scope): concise description`

Supported types: `feat`, `fix`, `docs`, `test`, `refactor`, `chore`, `ci`, `build`, `perf`, `style`, `revert`.

Examples:

- `docs(setup): document git configuration`
- `fix(workflow): validate required action fields`
- `test(extension): cover recorder event mapping`

Describe the actual change. Do not fabricate, backdate, or create meaningless commits to inflate activity. Review the diff and relevant validation before committing. Do not commit or push automatically.


## 2026-12-04 refresh

Existing Conventional Commit policy reviewed. Isolated smoke-test commit created only in a temporary test repository, explicitly distinguished from MANORAX history. No production commit or push performed.


Revised SET-007 review (2026-12-04): existing conventions preserved. No new production branch/commit/push. Any new scratch commit requires explicit approval under the revised owner brief. Existing main+dev approval remains applicable.
