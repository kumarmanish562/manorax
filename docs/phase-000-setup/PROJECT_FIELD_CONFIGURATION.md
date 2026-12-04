# Project Field Configuration

The live field inventory is unverified. Reconcile existing fields before applying these proposed changes. Keep field IDs and the options assigned to existing items in the readback.

| Field | Type | Proposed options or use |
| --- | --- | --- |
| Status | Single select | Backlog, Ready, In Progress, In Review, Testing, Blocked, Done |
| Phase | Single select | 000 — Project Setup & Initialization, 001 — Understand, 002 — Plan, 003 — Design, 004 — Build, 005 — Test, 006 — Review, 007 — Deploy, 008 — Automate, 009 — Final Submission |
| Priority | Single select | P0 mandatory/critical, P1 important MVP, P2 secondary, P3 optional or future. Store the short codes as option names |
| Task ID | Text | Stable identifier from the approved source |
| Evidence Status | Single select | Not Required, Planned, Missing, Captured, Verified, Blocked |
| Validation Status | Single select | Not Run, Pending, Passed, Failed, Blocked, Not Applicable |
| Target Date | Date | Populate only when a roadmap date is approved |
| Evidence Reference | Text, optional | Use only if the issue and evidence index do not already provide a convenient reference |

Keep task type in labels, dependencies in issue relationships or body, and model/effort in session evidence. Defer complexity and estimate until needed. If an effort field is approved later, possible options are Low, Medium, High, Higher Supported Effort, Not Exposed and Not Run. Capture actual effort separately from recommendations.

Backlog awaits prioritization. Ready has scope and inputs. In Progress has active execution. In Review has an artifact ready for review. Testing has active validation. Blocked lacks a dependency or approval. Done requires genuine acceptance and evidence. Verify evidence against its sources and record validation only after execution.
