# MANORAX Project Charter — conditional draft

| Control | Value |
|---|---|
| Version / date | Draft 0.1 / 2026-12-10 |
| Phase / task | 001 Understand / owner-supplied MNR-001.04 under MNR-001 |
| Owner | Manish, solo developer and decision authority |
| Environment | Windows; Antigravity IDE and OpenAI Codex are owner-selected tools |
| Review / approval | Owner accepted draft 0.1 conditionally in conversation on 2026-12-10; phase entry **not authorized** |
| Sources | Supplied Handbook V3.0 review in [HANDBOOK_VERIFICATION.md](HANDBOOK_VERIFICATION.md); [master instructions](../master/MASTER_PROJECT_INSTRUCTIONS.md); [requirements](REQUIREMENTS_REGISTER.md); [scope](MVP_SCOPE_BASELINE.md) |

## Purpose and current authority

MANORAX (display name Manorax) is the provisional name of **Manorax — Intelligent Self-Healing Automation Platform**. Its tagline is “Automate once. Evolve forever.” Its product philosophy is **Record. Execute. Heal. Evolve.** The name has no verified legal clearance (ADR-0001; SET-002).

The proposed product is a local-first browser automation platform. It aims to turn authorized user demonstrations into reusable structured workflows, run supported actions deterministically, detect eligible failures, propose explainable repairs under human control, verify actual outcomes, and preserve workflow versions. These capabilities are **planned**, not implemented or technically proven.

The preliminary problem is that repeated browser work may consume time, cause errors, and require maintenance when interfaces change. Founder-specific observations, measured baselines, user demand, and competitor differentiation remain research questions for later Understand tasks. No productivity improvement is claimed.

**Vision:** Repetitive browser work can be automated through simple demonstrations and remain useful as supported sites evolve. **Mission:** Make adaptive, reliable, security-conscious browser automation accessible through demonstration-based workflow creation, deterministic execution and controlled recovery.

## Proposed objectives and evidence

| Objective | Future evidence needed |
|---|---|
| Establish a real personal task and user need | Owner task description, measured manual baseline, consented research |
| Evaluate alternatives and technical feasibility | Dated competitor study and controlled browser experiments |
| Record, edit and run supported workflows | Captured events, validated structured steps, reproducible replay |
| Detect and repair eligible failures safely | Mutation cases, ranked candidates, approval/rejection records, rollback |
| Verify the intended outcome | Actual file/state assertions, including wrong-output rejection |
| Protect users and make execution reliable | Security review, permission checks, negative cases and regression results |
| Deliver a reproducible application and evidence | Installation/run instructions, release artifact, authentic Codex and Git records |
| Assess competition readiness | Exact-edition rules, eligibility, deadline, rubric and submission procedure |

These are proposed project objectives; none is accepted as achieved by this charter.

## Stakeholders and governance

Manish owns requirements, scope, security, acceptance, Git publication and any competition submission. Potential users include students, researchers, professionals, developers, data analysts, small businesses, HR and operations teams, freelancers and QA teams; priority and demand are unvalidated. Consenting research participants may supply evidence in later authorized work. Organizers and judges define competition requirements, which remain unverified for the exact edition. Codex is an engineering tool, Antigravity is an IDE, and GitHub is repository infrastructure; none is a human decision maker.

Changes to approved requirements or architecture require a recorded rationale, alternatives, effects and owner decision. Sensitive browser actions and repair persistence require appropriate human approval. Actual outcomes must be checked before success is recorded. The owner accepted this version as a conditional governance draft on 2026-12-10; this does not approve unverified requirements, architecture or phase entry. See [handover protocol](../master/PHASE_HANDOVER_PROTOCOL.md) and [decision records](../decisions/).

## Scope and boundaries

The proposed **P0 MVP** includes authorized browser recording, structured ordered workflows and CRUD, deterministic execution, eligible failure detection, explainable repair proposals, human approval, outcome verification, versioning and rollback, run monitoring, permissions and protected artifacts. **P1** includes scheduling, optional AI proposals, analytics, richer editing, notifications, import/export and templates. Future exploration includes external integrations, desktop/mobile automation, cloud fleets, collaboration, enterprise identity, marketplace and broader autonomous operation. The [scope baseline](MVP_SCOPE_BASELINE.md) retains the source classification.

Initial boundaries are authorized single-tab top-level interactions and a dedicated Playwright context. Exclusions include unauthorized browsing, credential capture, CAPTCHA bypass, payment automation, arbitrary generated scripts, cross-origin frames, shadow DOM, multi-tab flows, copied personal cookies, unbounded runs and unsafe retries. Security and privacy apply from the first prototype.

The proposed minimum release demonstrations are W-01 report download with actual CSV verification (flagship), W-02 read-only structured extraction with schema/value checks, and W-03 controlled sandbox form interaction with approval, confirmation and duplicate prevention. These are release targets, not completed workflows or Phase 001 experiments.

## Technical direction and lifecycle

The [technology stack](../master/TECHNOLOGY_STACK.md) is a **proposal**, including React/TypeScript/Vite, Tailwind/shadcn, possible React Flow, Chrome Manifest V3, Python/FastAPI/Pydantic/Playwright, SQLite/SQLAlchemy/Alembic, optional APScheduler/OpenAI API, Pytest/Vitest, Docker, Git and GitHub Actions. This charter approves no package version, architecture, installation or compatibility claim.

Internal phases are 000 Setup, 001 Understand, 002 Plan, 003 Design, 004 Build, 005 Test, 006 Review, 007 Deploy, 008 Automate and 009 Final Submission. The handbook's relative 30-day schedule is a planning hypothesis: Understand days 1–3, Plan 4–5, Design 6–8, Build 9–19, Test 20–23, Review 24–25, Deploy 26–27, Automate 28–29 and submission day 30. No calendar start, deadline or milestone completion is established. Internal phases are not claimed as official competition stages.

Expected outputs include problem/research and feasibility records, requirements, design, application, validation and security evidence, installation instructions, authentic Git/Codex evidence and final submission materials. Competition-mandated deliverables remain unverified for the exact edition; the [competition refresh](competition/COMPETITION_VERIFICATION_REFRESH_2026-12-10.md) separates candidate program facts from contest rules.

## Resources, risks and success decision

The handbook's approximately ₹1,500 incremental budget and solo development capacity are **planning estimates**, not actual spend or an approved spending limit. Time depends on the unverified official deadline. Key risks are over-scoping, missing founder evidence, uncertain contest rules, environment incompatibility, extension constraints, unsafe repairs, sensitive-data exposure, incorrect outputs and insufficient validation. The [master risk register](../master/RISK_REGISTER.md), [assumptions](ASSUMPTIONS_REGISTER.md) and [inherited dependencies](DEPENDENCY_REGISTER.md) retain detailed open items; no Phase 000 blocker is closed here.

Success requires a validated personal problem, approved requirements and design, controlled implementation, repeatable W-01/W-02/W-03 outcome checks where authorized, negative/security testing, reproducible release, authentic evidence, owner acceptance and verified competition requirements. These are future acceptance conditions, not current results. Phase 000 remains blocked; Phase 001 entry remains planned/NO-GO. MNR-001.01–.03 review and task-ID reconciliation remain open. The next proposed task, MNR-001.05 personal problem definition, requires a reviewed charter and actual owner task evidence; this charter does not start it.
