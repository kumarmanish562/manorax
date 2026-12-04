# Project View Configuration

Actual views are unverified. Proposed priority is the first five. Keep approved dates empty until a schedule is available.

| View | Layout | Proposed settings |
| --- | --- | --- |
| Master Backlog | Table | All approved items. Show Task ID, Phase, Status, Priority, Evidence Status and Validation Status |
| Development Board | Board | Status columns. Keep Blocked visible |
| Development Roadmap | Roadmap | Configure Target Date when approved dates exist |
| Phase 000 — Setup | Table | Filter Phase to 000 — Project Setup & Initialization |
| Evidence & Validation | Table | Show Task ID, Evidence Status, Validation Status and links through issue bodies |
| Active Tasks | Table | Filter Status to In Progress, In Review or Testing |
| Blocked Tasks | Table | Filter Status to Blocked |
| MVP Priority | Table | Filter Priority to P0 or P1 |
| Security Review | Table | Filter the approved security label |
| Competition Readiness | Table | Show SET-012 and, when available, verified mandatory items using an approved label or field |
| Completed Tasks | Table | Filter Status to Done. Verify the underlying evidence before reporting completion |

In the approved project, inspect existing tabs. For a missing view, create it with **New view**, choose its layout from the **View** menu, rename it and set the listed fields, grouping or filters using the UI's field selector. Save changes and reopen the tab to verify persistence. Put Master Backlog first if tab ordering is supported. Inspect the Roadmap date field configuration and leave unapproved dates blank. Use the browser UI after owner approval if the installed CLI cannot manage views. See [GitHub view layouts](https://docs.github.com/en/issues/planning-and-tracking-with-projects/customizing-views-in-your-project/changing-the-layout-of-a-view).
