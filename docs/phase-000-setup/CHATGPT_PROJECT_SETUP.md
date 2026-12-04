# MANORAX ChatGPT Project Setup Guide

## Purpose and verification status

This guide specifies the intended ChatGPT Project organization. It is a setup plan, not evidence that the project settings, conversations, or shared files have been configured. The existing MANORAX project and this Phase 000 conversation are identified by the supplied project-owner record; the remaining settings and conversation list have not been independently verified here.

## Intended project configuration

| Setting | Intended value |
| --- | --- |
| Project name | MANORAX |
| Colour | Violet |
| Icon | Automation or technology symbol |
| Access | Private, solo development |
| Shared reference | Complete Development Handbook V3.0 (availability pending SET-005 verification) |
| Implementation source of truth | GitHub repository |
| Coordination | ChatGPT Project |

## Conversation registry

Create one master conversation and ten phase conversations. These names are the registry to verify:

1. `MANORAX — Master Project Management` — project tracking, decisions, risks, and competition compliance.
2. `MANORAX — Phase 000 — Project Setup & Initialization` — repository, environment, documentation, identity, and evidence infrastructure.
3. `MANORAX — Phase 001 — Understand` — problem discovery, user needs, research, and requirements.
4. `MANORAX — Phase 002 — Plan` — MVP scope, backlog, milestones, and acceptance criteria.
5. `MANORAX — Phase 003 — Design` — architecture, data, UI/UX, security, and technical contracts.
6. `MANORAX — Phase 004 — Build` — approved MVP implementation and integration.
7. `MANORAX — Phase 005 — Test` — functional testing, recovery, and outcome validation.
8. `MANORAX — Phase 006 — Review` — quality, security, engineering, and evidence audits.
9. `MANORAX — Phase 007 — Deploy` — packaging, release preparation, and reproducible deployment.
10. `MANORAX — Phase 008 — Automate` — CI pipelines, automated checks, and release workflows.
11. `MANORAX — Phase 009 — Final Submission` — competition submission, demonstration, and evidence pack.

The phase sequence is a development prerequisite. It does not imply or enforce ChatGPT access restrictions. A phase begins execution only after its prior phase handover is approved.

The canonical documentation register is [`docs/master/CHAT_REGISTRY.md`](../master/CHAT_REGISTRY.md). Its names and responsibilities are intended values; actual interface names and project membership remain OWNER_VERIFICATION_REQUIRED until owner evidence is recorded.

## Phase opening prompt

One generic phase opening prompt template is available below. Distinct, individually approved prompts for all ten phases are not currently stored in the repository; creating/approving those prompts remains open.

Use this template in each phase conversation, replacing the phase name and responsibilities with the registry entry:

> This conversation is dedicated exclusively to the assigned MANORAX phase. Follow the master project instructions, the verified development handbook when available, accepted decisions, and approved phase handovers. Verify prior-phase handover and required inputs before execution. Work only within the assigned phase. Record actual artifacts, validation, model/reasoning information when available, commits, risks, and incomplete work. Never fabricate completion evidence. If the required handover is unavailable, remain in readiness mode. Finish with a completion report and explicit next-phase handover.

## Master conversation instructions

Use the master conversation to maintain the roadmap, task registry, phase reports, decisions, risks, dependencies, competition deliverables, actual Codex usage, and genuine commit references. Review handovers; do not substitute for phase work. Do not mark tasks complete without completion evidence. Preserve ADR-0001 and all open SET-002 verification tasks.

## Handover protocol

Each phase handover records its phase and status, completed and incomplete task IDs, artifact paths, approved decisions, actual validation results, model and reasoning details when available, genuine commit hashes, risks, and authorized next-phase scope. Repository files and Git history remain the implementation record; ChatGPT Project conversations coordinate work.

See [`docs/master/PHASE_HANDOVER_PROTOCOL.md`](../master/PHASE_HANDOVER_PROTOCOL.md) for explicit entry and exit checks.

## Verification checklist — not yet completed

- [ ] Confirm project name, colour, icon, and private access in ChatGPT.
- [ ] Confirm the master and Phase 000 conversations are in the project and named as listed.
- [ ] Create the remaining nine phase conversations and master conversation if missing.
- [ ] Verify every conversation name against the registry.
- [ ] Confirm shared instructions and handbook access; record handbook version and source.
- [ ] Capture genuine project chat-list evidence and record its filename/date.
- [ ] Register verification artifacts in `evidence/EVIDENCE_INDEX.md`.

No ChatGPT sidebar or settings changes were performed by preparing this guide.
