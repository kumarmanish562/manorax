# SET-011 Prompt Record

- Evidence: EVD-000-011.
- Source: Owner-supplied SET-011 attachment.
- Status: Submitted. See CODEX_SESSION_RECORD.md for actual outcomes.

---

# MANORAX — SET-011: GitHub Project Management, Backlog Initialization and Verification

Act as a senior technical project manager, GitHub Projects administrator, DevOps engineer, software development lifecycle governance specialist and OpenAI Codex engineering agent operating inside Antigravity IDE.

## 1. Project context

- Project name: MANORAX.
- Full title: Manorax — Intelligent Self-Healing Automation Platform.
- Tagline: Automate once. Evolve forever.
- Product philosophy: Record. Execute. Heal. Evolve.
- Current phase: Phase 000 — Project Setup & Initialization.
- Current task: SET-011 — GitHub Project Management.
- Operating system: Windows.
- Primary IDE: Antigravity.
- AI engineering agent: OpenAI Codex.
- Development type: Solo software engineering project.
- Repository name: manorax.
- Evidence ID: EVD-000-011.
- Recommended reasoning effort: Medium for backlog organization, dependencies and project configuration; Low for routine inspection and file generation.

## 2. Primary objective

Create or verify the official MANORAX GitHub Project management workspace.

Establish professional development tracking across all ten lifecycle phases, initialize the known Phase 000 task backlog, configure project fields, views, issue templates, labels, milestones, dependency tracking and evidence traceability.

Perform actual authorized engineering work using the existing GitHub repository and Antigravity workspace.

Do not merely generate another theoretical project management guide.

Keep the project management system simple and practical for a solo software engineering project.

## 3. Previous task dependencies

Inspect actual reports and evidence for SET-001 through SET-010.

Preserve the following statuses unless genuine evidence supports an update:

- SET-001: Project identity established; repository integration pending unless verified.
- SET-002: Provisional MANORAX naming decision accepted under ADR-0001; unresolved verification checks remain open.
- SET-003: ChatGPT Project organization verification pending unless verified.
- SET-004: Master instructions configuration verification pending unless verified.
- SET-005: Blocked until the actual Manorax Complete Development Handbook V3.0 is supplied and verified.
- SET-006: Development environment verification pending unless supported by actual results.
- SET-007: Git and GitHub configuration verification pending unless supported by actual results.
- SET-008: Public repository creation verification pending unless supported by actual results.
- SET-009: Repository documentation verification pending unless supported by actual results.
- SET-010: Codex evidence infrastructure verification pending unless supported by actual results.

Do not silently close previous tasks.

Do not invent missing handbook content.

Do not invent original MNR task identifiers.

Proceed conditionally only where direct GitHub and repository dependencies are satisfied.

## 4. Step 1 — Workspace inspection

Inspect the actual authorized workspace.

Locate, where available:

- AGENTS.md
- README.md
- MASTER_PROJECT_INSTRUCTIONS.md
- CODEX_EVIDENCE_POLICY.md
- MODEL_SELECTION_POLICY.md
- PROJECT_STATUS.md
- MASTER_SOURCE_REGISTER.md
- REQUIREMENTS_BASELINE.md
- MNR_BACKLOG_REGISTER.md
- DEVELOPMENT_ROADMAP.md
- RISK_REGISTER.md
- REPOSITORY_SETUP.md
- SET008_STATUS.md
- SET009_STATUS.md
- SET010_STATUS.md
- Existing evidence registers.
- Existing GitHub issue templates.
- Existing GitHub Project documentation.
- Existing milestone and label registers.

Determine the actual repository location and working-tree status.

Use appropriate read-only commands:

```powershell
Get-Location

git status --short

git branch --show-current

gh --version

gh auth status
```

Do not inspect unrelated personal directories.

Preserve existing files and uncommitted changes.

Do not expose credential-bearing URLs or authentication tokens.

## 5. Step 2 — GitHub prerequisites

Verify:

- Actual GitHub account authentication.
- Actual intended repository owner.
- Actual MANORAX repository existence.
- Actual repository accessibility.
- GitHub Projects access.
- Relevant project creation permissions.
- GitHub CLI capabilities, if installed.

With authorized network access, use:

```powershell
gh api user --jq .login

gh repo view

gh project list --owner "@me"
```

Do not invent account names, repository URLs or project numbers.

If GitHub authentication or repository creation is unresolved, report the corresponding SET-007 or SET-008 dependency.

Do not create a duplicate repository.

## 6. Step 3 — Existing GitHub Project discovery

Inspect actual existing GitHub Projects associated with the approved account and repository.

Look for:

- MANORAX.
- MANORAX — Development Lifecycle.
- Similar existing project management workspaces.

Determine whether an existing project can be safely reused.

Inspect existing:

- Project title.
- Project number.
- Project URL.
- Project visibility.
- Project owner.
- Project fields.
- Project views.
- Project workflows.
- Existing items.
- Repository association.

Do not create a duplicate project.

Do not delete an existing project.

Do not overwrite existing project configurations without review.

## 7. Step 4 — Project permissions

Review actual GitHub authentication scopes.

If additional Projects authorization is necessary, request explicit approval before changing authentication permissions.

Where supported, use:

```powershell
gh auth refresh -s project
```

Do not expose the authentication token.

Do not capture temporary authentication codes in public evidence.

Do not unnecessarily expand permissions.

Verify the actual resulting access.

## 8. Step 5 — Project identity and authorization

Proposed GitHub Project configuration:

- Project title: MANORAX — Development Lifecycle.
- Project owner: Actual verified and approved GitHub account.
- Linked repository: manorax.
- Default view: Master Backlog.
- Project type: GitHub Projects.
- Development model: Solo software engineering.
- Visibility: Owner approval required.

Project description:

MANORAX — Centralized software development lifecycle management for an intelligent, local-first, self-healing browser automation platform. Tracks requirements, engineering tasks, architecture decisions, implementation, validation, Codex evidence, deployment and competition submission across all ten development phases.

Before external creation or configuration, present:

- Actual project owner.
- Actual repository URL.
- Existing project discovery results.
- Proposed project title.
- Proposed visibility.
- Planned project fields and views.
- Planned issue creation.
- Planned labels and milestones.
- Relevant risks and unresolved dependencies.

Request appropriate authorization.

Do not automatically publish sensitive project management information.

## 9. Step 6 — GitHub Project creation

If no suitable project exists and creation is authorized, create the project through a supported GitHub interface.

Example:

```powershell
gh project create `
    --owner "@me" `
    --title "MANORAX — Development Lifecycle" `
    --format json
```

Adapt commands to the actual approved owner and installed CLI capabilities.

Record the actual returned:

- Project number.
- Project identifier.
- Project URL.
- Project owner.
- Creation result.

If a suitable project already exists, reuse it after verification.

Associate the approved MANORAX repository with the project using supported GitHub operations.

Do not create another GitHub organization or repository.

## 10. Step 7 — Development status workflow

Review existing project status options.

Prepare the following proposed status workflow:

- Backlog.
- Ready.
- In Progress.
- In Review.
- Testing.
- Blocked.
- Done.

Define:

Backlog: Identified work awaiting prioritization.

Ready: Required inputs, scope and dependencies are available.

In Progress: Actual engineering execution has started.

In Review: Work is available for review.

Testing: Actual validation activities are underway.

Blocked: Required inputs, dependencies or approvals are unavailable.

Done: Actual acceptance criteria and definition of done are satisfied.

Preserve existing compatible fields and options.

Do not delete existing statuses without inspecting their assigned project items.

Do not mark tasks Done merely because prompts, templates or implementation plans exist.

## 11. Step 8 — Project custom fields

Inspect existing project fields.

Review or configure the essential fields:

- Status: Single select.
- Phase: Single select.
- Priority: Single select.
- Task ID: Text.
- Evidence Status: Single select.
- Validation Status: Single select.

Consider additional useful fields:

- Task Type: Single select.
- Complexity: Single select.
- Estimate: Number, measured in engineering hours.
- Target Date: Date.
- Model: Text.
- Reasoning Effort: Single select.
- Evidence Reference: Text.
- Dependency: Text.

Keep the field configuration practical for a solo developer.

Avoid unnecessary duplication between labels, issue descriptions and project fields.

Use appropriate supported commands:

```powershell
gh project field-list PROJECT_NUMBER --owner "@me"
```

Example field creation:

```powershell
gh project field-create PROJECT_NUMBER `
    --owner "@me" `
    --name "Phase" `
    --data-type SINGLE_SELECT `
    --single-select-options "000,001,002,003,004,005,006,007,008,009"
```

Replace PROJECT_NUMBER with the actual verified project number.

Verify CLI syntax and field availability before execution.

Do not create duplicate fields.

## 12. Step 9 — Field option definitions

Configure or document the following phase options:

- 000 — Project Setup & Initialization.
- 001 — Understand.
- 002 — Plan.
- 003 — Design.
- 004 — Build.
- 005 — Test.
- 006 — Review.
- 007 — Deploy.
- 008 — Automate.
- 009 — Final Submission.

Priority options:

- P0 — Mandatory or critical.
- P1 — Important MVP requirement.
- P2 — Secondary improvement.
- P3 — Optional or future enhancement.

Evidence Status options:

- Not Required.
- Planned.
- Missing.
- Captured.
- Verified.
- Blocked.

Validation Status options:

- Not Run.
- Pending.
- Passed.
- Failed.
- Blocked.
- Not Applicable.

Reasoning Effort options, if the field is introduced:

- Low.
- Medium.
- High.
- Higher Supported Effort.
- Not Exposed.
- Not Run.

Record actual reasoning effort separately from recommendations.

Do not mark evidence Verified without genuine review.

Do not mark validation Passed without actual supporting results.

## 13. Step 10 — Project views

Review existing project views.

Create or document the following proposed views:

1. Master Backlog — Table.
2. Development Board — Board grouped by Status.
3. Development Roadmap — Roadmap based on approved dates.
4. Phase 000 — Setup — Filtered table.
5. Active Tasks — Current engineering work.
6. Blocked Tasks — Unresolved dependencies.
7. MVP Priority — P0 and P1 work.
8. Evidence & Validation — Evidence and verification status.
9. Security Review — Security-related engineering activities.
10. Competition Readiness — Mandatory deliverables and evidence.
11. Completed Tasks — Genuinely verified completed work.

Prioritize the essential views:

- Master Backlog.
- Development Board.
- Development Roadmap.
- Phase 000.
- Evidence & Validation.

Do not create unnecessary duplicate views.

If view management is not supported by the installed GitHub CLI, use another authorized supported GitHub interface or provide exact manual configuration steps.

Do not claim a view has been created if only documentation was prepared.

## 14. Step 11 — Initial Phase 000 backlog

Inspect all existing MANORAX repository issues before creating new ones.

Include open and closed issues during duplicate detection.

Register the following known setup tasks:

- SET-001 — Finalize MANORAX Project Identity.
- SET-002 — Verify Brand Availability.
- SET-003 — Organize ChatGPT Project.
- SET-004 — Configure Master Project Instructions.
- SET-005 — Verify Master Handbook V3.0.
- SET-006 — Configure Windows Development Environment.
- SET-007 — Configure Git and GitHub.
- SET-008 — Create Public GitHub Repository.
- SET-009 — Initialize Repository Documentation.
- SET-010 — Establish Codex Evidence Infrastructure.
- SET-011 — Create GitHub Project.
- SET-012 — Verify Official Competition Requirements.
- SET-013 — Create MANORAX Brand Assets.
- SET-014 — Review Initial Files and Git History.
- SET-015 — Complete Phase 000 Handover.

Preserve exact SET identifiers.

Use actual Phase 000 documentation as the source for each issue.

If an issue already exists, verify and reuse it.

Do not create duplicate issues with different titles for the same task ID.

Request approval for the issue creation or update batch before execution.

Do not fabricate completed issue history.

## 15. Step 12 — Engineering issue contents

Each significant issue must contain:

- Task ID.
- Development phase.
- Task title.
- Objective.
- Relevant context.
- Authoritative source references.
- Scope.
- Out-of-scope activities.
- Required inputs.
- Dependencies.
- Implementation plan.
- Deliverables.
- Acceptance criteria.
- Recommended Codex capabilities.
- Recommended reasoning effort.
- Validation requirements.
- Evidence reference.
- Security considerations.
- Known risks.
- Definition of done.
- Actual completion status.

Do not classify a proposed prompt as completed implementation.

Do not include private credentials, authentication codes, personal browser information or sensitive local paths.

## 16. Step 13 — Issue creation and project association

Use supported GitHub commands or the authorized interface to create approved missing issues.

Where appropriate, verify installed CLI capabilities for:

- gh issue list
- gh issue create
- gh issue view
- gh issue edit
- gh project item-add
- gh project item-list
- gh project item-edit

Example project association:

```powershell
gh project item-add PROJECT_NUMBER `
    --owner "@me" `
    --url ACTUAL_ISSUE_URL
```

Use genuine issue URLs and the actual project number.

Verify that each known Phase 000 task is associated with the intended GitHub Project.

Record actual issue numbers and URLs.

Do not invent issue numbers.

Do not close existing issues without genuine evidence and appropriate authorization.

## 17. Step 14 — Existing task status mapping

Review actual validation reports and evidence for each setup task.

Map previous states accurately:

- Pending work to Backlog or Ready as appropriate.
- Actual active execution to In Progress.
- Work awaiting review to In Review.
- Actual validation activities to Testing.
- Missing dependencies to Blocked.
- Genuinely verified completion to Done.

Keep SET-005 blocked while the original handbook is unavailable.

Preserve all unresolved SET-002 brand verification activities.

Preserve unverified ChatGPT Project and master instruction configuration.

Do not classify tasks as Done merely because their documentation files exist.

Do not fabricate progress percentages.

## 18. Step 15 — Future lifecycle backlog

Prepare project organization for all ten lifecycle phases.

Do not invent the original MNR development backlog.

Preserve the existing indirect MNR-001 reference.

Do not invent MNR-002 or subsequent original task identifiers.

If future phase placeholders are required, clearly classify them as planning placeholders rather than original handbook tasks.

Do not create speculative implementation issues that silently establish unauthorized product requirements.

Original MNR task extraction remains dependent on SET-005.

Detailed implementation planning belongs to Phase 002.

Final architecture belongs to Phase 003.

## 19. Step 16 — Repository labels

Inspect existing repository labels.

Review or create appropriate labels:

- type: setup
- type: feature
- type: bug
- type: documentation
- type: test
- type: security
- type: research
- type: refactor
- type: deployment
- type: automation
- evidence: missing
- dependency: blocked
- scope: mvp
- scope: optional

Use consistent, readable colours.

Reuse equivalent existing labels where appropriate.

Do not delete existing labels without reviewing their issue associations.

Do not duplicate information unnecessarily across labels and project fields.

Document the actual label configuration.

## 20. Step 17 — Milestone configuration

Review existing repository milestones.

Prepare proposed phase-level milestones:

- Phase 000 — Setup.
- Phase 001 — Understand.
- Phase 002 — Plan.
- Phase 003 — Design.
- Phase 004 — Build.
- Phase 005 — Test.
- Phase 006 — Review.
- Phase 007 — Deploy.
- Phase 008 — Automate.
- Phase 009 — Submission.

Create or update milestones only after appropriate authorization.

Associate known setup issues with the appropriate Phase 000 milestone.

Do not fabricate milestone due dates.

Do not assume the competition submission deadline.

Actual competition schedule verification belongs to SET-012.

Do not mark future milestones complete.

## 21. Step 18 — Issue templates

Review or prepare:

```text
.github/
└── ISSUE_TEMPLATE/
    ├── config.yml
    ├── engineering-task.yml
    ├── feature-request.yml
    ├── bug-report.yml
    ├── documentation-task.yml
    ├── testing-task.yml
    └── evidence-gap.yml
```

Use GitHub-supported issue form structures.

Verify actual YAML syntax.

Review supported issue form field definitions.

Use clear, practical input fields.

Include task identifiers, objectives, dependencies, acceptance criteria and evidence references where appropriate.

Do not require disclosure of sensitive information.

Do not duplicate existing useful templates.

If YAML validation requires installing additional dependencies, request approval before installation.

Distinguish local syntax validation from actual GitHub rendering verification.

## 22. Step 19 — Pull request template

Review or prepare:

.github/pull_request_template.md

Include:

- Associated task ID.
- Development phase.
- Summary of changes.
- Related issue references.
- Implementation scope.
- Actual testing performed.
- Validation results.
- Documentation updates.
- Security review.
- Codex evidence reference.
- Actual model and reasoning record reference.
- Known limitations.
- Review checklist.

Do not configure automatic pull request merging.

Do not create a production pull request solely to test the template without authorization.

## 23. Step 20 — Dependency register

Review or prepare a task dependency register.

Record:

- Task ID.
- Prerequisite tasks.
- Required source documents.
- Required approvals.
- External dependencies.
- Blocking conditions.
- Current dependency status.
- Responsible owner.
- Actual supporting evidence.

Examples requiring verification:

- SET-007 depends on functional Git and environment configuration.
- SET-008 depends on verified GitHub access and repository ownership.
- SET-011 depends on an accessible MANORAX repository and sufficient GitHub Projects permissions.
- SET-014 requires review of previous setup artifacts.
- SET-015 requires actual Phase 000 completion criteria.

Keep missing Handbook V3.0 visible as an unresolved dependency.

Do not automatically resolve dependencies without evidence.

Use GitHub-supported issue relationships where available and appropriate, otherwise preserve explicit task references.

## 24. Step 21 — Project automation

Inspect actual existing built-in GitHub Project workflows.

Evaluate appropriate automation for:

- Newly added issues.
- Reopened issues.
- Closed issues.
- Pull request review.
- Merged pull requests.
- Project item status updates.

Configure only authorized useful automation.

Do not allow automatic completion transitions to bypass genuine validation or evidence requirements.

Keep blocked tasks visible.

Do not implement production GitHub Actions CI/CD workflows.

Engineering automation belongs to Phase 008.

Document actual workflow settings and unsupported features.

## 25. Step 22 — Project progress monitoring

Prepare a maintainable development progress reporting method.

Track:

- Total approved tasks.
- Verified completed tasks.
- Active tasks.
- Blocked tasks.
- Tasks awaiting review.
- Tasks awaiting validation.
- Missing evidence.
- Phase completion status.
- Milestone status.

Use actual GitHub Project data.

Do not estimate completion from generated prompt counts.

Do not claim a phase is complete simply because its issues are closed.

Distinguish task-count progress from engineering effort and product readiness.

Do not invent dashboard metrics.

## 26. Step 23 — Master issue register

Review or prepare:

docs/master/GITHUB_ISSUE_REGISTER.md

For each actual issue, record:

- Task ID.
- Actual issue number.
- Actual issue URL.
- Title.
- Development phase.
- Priority.
- Actual status.
- Project association.
- Milestone.
- Dependency references.
- Evidence reference.
- Validation status.
- Relevant Git references.
- Remaining limitations.

Verify that issue URLs and task associations are genuine.

Keep planned issues separate from actual created issues.

Do not invent issue numbers or URLs.

## 27. Step 24 — Required documentation artifacts

Verify or prepare:

```text
docs/
├── master/
│   ├── PROJECT_STATUS.md
│   ├── DEVELOPMENT_ROADMAP.md
│   ├── MNR_BACKLOG_REGISTER.md
│   └── GITHUB_ISSUE_REGISTER.md
└── phase-000-setup/
    ├── GITHUB_PROJECT_SETUP.md
    ├── PROJECT_FIELD_CONFIGURATION.md
    ├── PROJECT_VIEW_CONFIGURATION.md
    ├── ISSUE_MANAGEMENT_POLICY.md
    ├── LABEL_REGISTER.md
    ├── MILESTONE_REGISTER.md
    ├── TASK_DEPENDENCY_REGISTER.md
    ├── PROJECT_AUTOMATION_POLICY.md
    └── SET011_STATUS.md
```

Preserve existing approved documents.

Document the actual configuration rather than only the intended configuration.

Clearly distinguish completed, planned, unsupported and blocked activities.

## 28. Step 25 — Actual project validation

Execute authorized verification of:

- GitHub account authentication.
- Project ownership.
- Project existence.
- Project title.
- Project URL.
- Project visibility.
- Repository association.
- Custom fields.
- Field options.
- Existing project views.
- Actual project items.
- Issue associations.
- Duplicate task identifiers.
- Repository labels.
- Repository milestones.
- Issue template syntax.
- Pull request template.
- Task dependency references.
- Actual project automation settings.
- Evidence references.
- Sensitive information protection.

Use supported GitHub CLI or interface operations.

Where applicable, inspect:

```powershell
gh project view PROJECT_NUMBER --owner "@me"

gh project field-list PROJECT_NUMBER --owner "@me"

gh project item-list PROJECT_NUMBER --owner "@me"

gh label list

gh issue list --state all
```

Handle pagination or result limits so duplicate detection and inventory claims are accurate.

Do not claim that every item has been reviewed if only a partial result set was inspected.

Record actual outputs and exit codes.

## 29. Step 26 — Verification matrix

Record actual results for:

- PROJ-T01: GitHub authentication.
- PROJ-T02: Project permissions.
- PROJ-T03: Project existence.
- PROJ-T04: Project ownership.
- PROJ-T05: Project identity.
- PROJ-T06: Repository association.
- PROJ-T07: Status configuration.
- PROJ-T08: Phase configuration.
- PROJ-T09: Priority configuration.
- PROJ-T10: Project views.
- PROJ-T11: Known Phase 000 issue registration.
- PROJ-T12: Repository labels.
- PROJ-T13: Milestone configuration.
- PROJ-T14: Issue template validation.
- PROJ-T15: Dependency documentation.
- PROJ-T16: Automation review.
- PROJ-T17: Evidence traceability.
- PROJ-T18: Handbook blocker preservation.
- PROJ-T19: Security and privacy review.
- PROJ-T20: SET-012 handover readiness.

Use result classifications:

- PASS.
- FAIL.
- MISSING.
- INCOMPLETE.
- BLOCKED.
- OWNER_APPROVAL_REQUIRED.
- NOT_RUN.
- NOT_VERIFIED.
- NOT_APPLICABLE.

Require genuine supporting evidence for every PASS result.

Do not present expected results as actual validation.

## 30. Required SET-011 evidence artifacts

Verify or prepare:

```text
evidence/000-setup/SET-011/
├── PROJECT_VERIFICATION.md
├── PROJECT_CREATION_LOG.md
├── FIELD_VERIFICATION.md
├── ISSUE_VERIFICATION.md
├── MILESTONE_VERIFICATION.md
├── AUTOMATION_VERIFICATION.md
├── CODEX_SESSION_RECORD.md
├── MODEL_SELECTION_RECORD.md
├── PROMPT_001.md
└── EVIDENCE_REGISTER.md
```

Preserve original evidence provenance.

Do not fabricate execution logs, screenshots or GitHub API responses.

Record unexecuted operations as NOT_RUN.

Record unavailable model and reasoning information as NOT_EXPOSED.

## 31. Codex competition evidence requirements

Capture the actual SET-011 engineering session.

Record:

- Evidence ID: EVD-000-011.
- Task ID: SET-011.
- Lifecycle stage: Project Setup.
- IDE: Antigravity.
- AI engineering agent: OpenAI Codex.
- Actual execution date and time.
- Actual model identifier.
- Actual reasoning effort.
- Model selection rationale.
- Capabilities actually exercised.
- Actual sanitized prompt.
- Documents inspected.
- Commands executed.
- Actual command outputs.
- Actual exit codes.
- GitHub operations authorized.
- Actual GitHub Project number.
- Actual project URL.
- Actual issue numbers and URLs.
- Project configuration changes.
- Files created or modified.
- Successful validation results.
- Failed validation results.
- Actual security review.
- Remaining blockers.
- Genuine Git references, if available.

Update existing:

- evidence/EVIDENCE_INDEX.md
- evidence/CODEX_USAGE_LOG.md
- evidence/MODEL_DECISION_LOG.md
- evidence/CAPABILITY_USAGE_MATRIX.md
- evidence/LIFECYCLE_COVERAGE_MATRIX.md
- evidence/VALIDATION_REGISTER.md
- evidence/EVIDENCE_GAP_REGISTER.md

Do not fabricate historical records.

Do not relabel ChatGPT-generated planning as Codex execution.

## 32. Git and publication requirements

Inspect actual repository status.

Preserve existing uncommitted changes.

Review all new issue templates and documentation changes.

Do not blindly stage unrelated files.

Do not automatically commit or push changes.

Proposed future commit message:

docs(project): initialize GitHub project management and backlog tracking

Use this message only when an actual authorized commit represents corresponding work.

Do not fabricate Git references.

Do not rewrite existing history.

Do not publish sensitive issue contents or evidence.

## 33. Mandatory constraints

- Remain exclusively within Phase 000 and SET-011.
- Use Antigravity as the primary IDE.
- Use the existing OpenAI Codex integration.
- Do not install another IDE.
- Do not implement production application functionality.
- Do not scaffold React, FastAPI or Chrome extension applications.
- Do not create a production project management application.
- Do not create duplicate GitHub repositories.
- Do not create duplicate GitHub Projects.
- Do not create duplicate issues.
- Do not delete existing project data unnecessarily.
- Do not invent original MNR tasks.
- Do not invent missing handbook content.
- Do not fabricate competition deadlines.
- Do not fabricate project numbers or issue URLs.
- Do not fabricate project completion percentages.
- Do not fabricate test results or screenshots.
- Do not expose authentication credentials.
- Do not automatically commit or push changes.
- Request approval before external project creation, issue creation, permission changes or public publication.
- Preserve all approved project requirements.
- Preserve ADR-0001.
- Keep unresolved SET-001 integration requirements open.
- Keep unresolved SET-002 brand verification tasks open.
- Keep unresolved SET-003 organization verification tasks open.
- Keep unresolved SET-004 configuration verification tasks open.
- Keep SET-005 blocked until the actual Handbook V3.0 is verified.
- Keep unresolved SET-006 through SET-010 verification tasks open.
- Preserve official competition rule verification as pending SET-012.
- Do not automatically begin SET-012.

## 34. Definition of done

SET-011 can be marked complete only when:

- [ ] GitHub authentication verified.
- [ ] GitHub Projects permissions verified.
- [ ] Existing projects inspected.
- [ ] Intended project owner verified.
- [ ] Project creation or reuse authorized.
- [ ] MANORAX GitHub Project created or verified.
- [ ] Actual project number recorded.
- [ ] Actual project URL recorded.
- [ ] Repository association verified.
- [ ] Development workflow configured.
- [ ] Essential project fields configured.
- [ ] Phase and priority options verified.
- [ ] Evidence and validation options verified.
- [ ] Required project views configured.
- [ ] Known SET-001 through SET-015 tasks registered.
- [ ] Duplicate issue review completed.
- [ ] Actual issue numbers and URLs recorded.
- [ ] Repository labels configured.
- [ ] Phase milestones prepared and verified.
- [ ] Issue templates prepared and validated.
- [ ] Pull request template prepared.
- [ ] Task dependencies documented.
- [ ] Project automation reviewed.
- [ ] Actual project statuses accurately mapped.
- [ ] Evidence traceability verified.
- [ ] Handbook blocker preserved.
- [ ] Previous unresolved tasks preserved.
- [ ] Sensitive information review completed.
- [ ] Actual Codex session recorded where available.
- [ ] Genuine validation results recorded.
- [ ] Required documentation prepared.
- [ ] Remaining risks documented.
- [ ] SET-012 handover prepared.

Future-phase MNR backlog extraction may remain blocked without invalidating the management infrastructure, provided that the missing dependency is clearly documented.

Do not mark SET-011 complete if actual GitHub Project creation or essential configuration remains unverified.

## 35. Required final report

After completing authorized work, provide:

1. Executive summary.
2. Actual workspace inspection results.
3. GitHub authentication verification.
4. GitHub Projects permission verification.
5. Existing project discovery.
6. Actual project owner.
7. Actual project number.
8. Actual project URL.
9. Project creation or reuse strategy.
10. Repository association.
11. Project visibility.
12. Development workflow configuration.
13. Actual custom field inventory.
14. Field option configuration.
15. Project view inventory.
16. Phase 000 issue register.
17. Actual issue numbers and URLs.
18. Duplicate issue review.
19. Repository label configuration.
20. Milestone configuration.
21. Issue template validation.
22. Pull request template verification.
23. Task dependency register.
24. Project automation configuration.
25. Actual progress measurement status.
26. Files created or modified.
27. Commands actually executed and exit codes.
28. Project verification matrix.
29. Actual Codex model and reasoning-effort record.
30. Evidence references.
31. Genuine Git commit references, if available.
32. Remaining defects, risks and blockers.
33. Definition-of-done checklist.
34. Updated SET-001 through SET-011 task tracker.
35. Final SET-011 status: VERIFIED, PARTIALLY_VERIFIED or BLOCKED.
36. Handover requirements for SET-012 — Official Competition Requirements Verification.

Begin with actual read-only inspection of the authorized workspace, existing GitHub repository and GitHub Projects configuration.

Establish the real project management state before creating or modifying anything.

Perform authorized engineering work rather than merely generating recommendations.

Preserve actual evidence provenance, approved requirements, original identifiers and unresolved dependencies.

Do not fabricate progress or completion.

Do not mark SET-011 complete without genuine verification evidence.

After completing the SET-011 report, stop. Do not automatically proceed to SET-012.