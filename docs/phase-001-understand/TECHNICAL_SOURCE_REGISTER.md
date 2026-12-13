# MNR-003.01 — Technical Source Register

**Accessed:** 2026-12-12. These official documentation pages inform planning only; they do not approve a stack, guarantee compatibility or prove local installation.

| ID | Official source | Planning note | Limit |
|---|---|---|---|
| TS-001 | [Chrome Manifest V3](https://developer.chrome.com/docs/extensions/develop/migrate/what-is-mv3/) | MV3 uses event-driven extension service workers and does not allow remotely hosted executable code. | Does not determine exact minimal permissions or recorder feasibility; test against the selected Chrome version later. |
| TS-002 | [Chrome service worker basics](https://developer.chrome.com/docs/extensions/develop/concepts/service-workers/basics) | Background service worker is declared in manifest; worker may be reinitialized and its state needs durable handling. | No implementation tested. |
| TS-003 | [Playwright Python installation](https://playwright.dev/python/docs/intro) | Current docs describe Python APIs and list Windows 11+, Windows Server 2019+ and WSL among system requirements; browser binaries are installed separately. | Host registry identity values conflict; native support cannot be classified until resolved. Installed Python 3.14 alone does not establish compatibility. Docs evolve; recheck before installation. |
| TS-004 | [Playwright supported browsers](https://playwright.dev/python/docs/browsers) | Playwright browser builds are version-coupled; installation can be required after package selection/update. | Chrome presence/version does not prove compatibility with an unselected Playwright version. |
| TS-005 | [Python CSV module](https://docs.python.org/3/library/csv.html) | Standard-library CSV reader/writer supports structured parsing; dialect and newline handling should be explicit. | Schema/content oracle still needs task-specific definition. |
| TS-006 | [Python virtual environments](https://docs.python.org/3/library/venv.html) | `venv` isolates packages and is not intended to be checked into Git. | No environment created in this planning task. |
| TS-007 | [Pydantic models](https://pydantic.dev/docs/validation/latest/concepts/models/) | Models provide a structured data validation/serialization approach. | Version and compatibility with Python 3.14/runtime must be selected and tested; package absent. |
| TS-008 | [SQLite appropriate uses](https://www.sqlite.org/whentouse.html) | SQLite is a local embedded storage candidate; its single-writer constraint matters if concurrent writes are introduced. | Prototype may not need a database; no database selected or installed. |
| TS-009 | [pytest getting started](https://docs.pytest.org/en/stable/getting-started.html) | Official guidance demonstrates tests and recommends virtual environments for installation. | Package absent; test runner and versions remain unselected. |

Only read-only official documentation pages were accessed. No vendor account, service, package download, install, private source or external write was used.
