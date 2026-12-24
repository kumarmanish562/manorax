"""Deterministic Playwright workflow executor for MANORAX P-EXP-004 and P-EXP-005."""

from __future__ import annotations

import hashlib
import json
import threading
import uuid
from pathlib import Path
from typing import Any
from urllib.parse import urlsplit

from playwright.sync_api import sync_playwright
from pydantic import ValidationError

from manorax.execution_schemas import (
    ArtifactRef,
    FailureCode,
    RunResult,
    RuntimePolicy,
    StepResult,
)
from manorax.failure_detection import evaluate_repair_eligibility, inspect_locator_preflight
from manorax.generator import compute_workflow_hash
from manorax.schemas import DownloadStep, NavigateStep, SelectOptionStep, Workflow


class TrustedRunRegistry:
    """Thread-safe in-process registry of trusted RunResult records and their run directories."""

    def __init__(self) -> None:
        self._lock = threading.Lock()
        self._entries: dict[str, tuple[RunResult, Path]] = {}

    def register(self, run_result: RunResult, run_dir: Path) -> None:
        with self._lock:
            self._entries[run_result.run_id] = (run_result, run_dir.resolve())

    def get(self, run_id: str) -> tuple[RunResult, Path] | None:
        with self._lock:
            return self._entries.get(run_id)


DEFAULT_RUN_REGISTRY = TrustedRunRegistry()


def compute_policy_hash(policy: RuntimePolicy) -> str:
    """Compute SHA-256 hex digest over canonical RuntimePolicy JSON."""
    canonical = json.dumps(policy.model_dump(mode="json"), sort_keys=True, separators=(",", ":"))
    return hashlib.sha256(canonical.encode("utf-8")).hexdigest()


def _finalize_result(
    *,
    run_id: str,
    workflow: Workflow,
    workflow_hash: str,
    policy: RuntimePolicy,
    policy_hash: str,
    status: str,
    steps: list[StepResult],
    artifacts: list[ArtifactRef],
    failed_step_id: str | None = None,
    failure_code: FailureCode | None = None,
) -> RunResult:
    result = RunResult(
        run_id=run_id,
        workflow_id=workflow.workflow_id,
        workflow_version=workflow.version,
        workflow_hash=workflow_hash,
        policy_id=policy.policy_id,
        policy_hash=policy_hash,
        status=status,  # type: ignore[arg-type]
        failed_step_id=failed_step_id,
        failure_code=failure_code,
        steps=steps,
        artifacts=artifacts,
    )
    eligible, reason = evaluate_repair_eligibility(result, workflow, policy)
    return result.model_copy(
        update={
            "repair_eligible": eligible,
            "repair_ineligibility_reason": reason,
        }
    )


def _preflight_policy_check(workflow: Workflow, policy: RuntimePolicy) -> tuple[FailureCode, str] | None:
    if workflow.allowed_origins != [policy.allowed_origin]:
        return "UNAUTHORIZED_ORIGIN", f"Workflow origin {workflow.allowed_origins} does not match {policy.allowed_origin}."

    for step in workflow.steps:
        if step.action not in policy.allowed_actions:
            return "POLICY_VIOLATION", f"Action {step.action} is not permitted."
        if isinstance(step, NavigateStep):
            parts = urlsplit(step.url)
            origin = f"{parts.scheme}://{parts.netloc}"
            if origin != policy.allowed_origin or parts.path != policy.allowed_path:
                return "UNAUTHORIZED_ORIGIN", f"Navigation target {step.url} violates policy."
        elif isinstance(step, SelectOptionStep):
            if step.locator.value not in policy.allowed_locators:
                return "UNSUPPORTED_LOCATOR", f"Locator {step.locator.value} is not in policy allowlist."
            allowed_vals = policy.allowed_select_values.get(step.locator.value, ())
            if step.value not in allowed_vals:
                return "POLICY_VIOLATION", f"Value {step.value} is not allowed for {step.locator.value}."
        elif isinstance(step, DownloadStep):
            if step.locator.value not in policy.allowed_locators:
                return "UNSUPPORTED_LOCATOR", f"Locator {step.locator.value} is not in policy allowlist."
    return None


def execute_workflow(
    workflow_input: Workflow | dict[str, Any],
    policy: RuntimePolicy,
    output_dir: Path,
    *,
    expected_workflow_hash: str | None = None,
    run_id: str | None = None,
    page_override: Any | None = None,
    repair_approval: Any | None = None,
    approval_store: Any | None = None,
    repair_proposal: Any | None = None,
    original_workflow: Workflow | None = None,
    promoted_auth: Any | None = None,
    auth_store: Any | None = None,
    outcome_spec: Any | None = None,
    now_utc: Any | None = None,
    run_registry: TrustedRunRegistry | None = DEFAULT_RUN_REGISTRY,
) -> RunResult:
    """Execute a validated W-01 workflow deterministically with fail-closed preflight checks."""
    actual_run_id = run_id or f"run-{uuid.uuid4().hex[:12]}"
    policy_hash = compute_policy_hash(policy)

    try:
        workflow = (
            workflow_input
            if isinstance(workflow_input, Workflow)
            else Workflow.model_validate(workflow_input, strict=True)
        )
    except ValidationError as exc:
        raise ValueError(f"Invalid workflow input: {exc}") from exc

    workflow_hash = compute_workflow_hash(workflow)

    is_repaired_workflow = workflow.version > 1 or workflow.steps[3].locator.value != "#export-csv"
    effective_policy = policy
    consumed_proposal_id: str | None = None
    consumed_approval_id: str | None = None

    if is_repaired_workflow:
        if promoted_auth is not None:
            from manorax.authorization import AuthorizationService
            from manorax.authorization_schemas import PromotedExecutionAuthContext
            from manorax.verification_schemas import W01_OUTCOME_SPEC

            if auth_store is None or not isinstance(promoted_auth, PromotedExecutionAuthContext):
                return _finalize_result(
                    run_id=actual_run_id,
                    workflow=workflow,
                    workflow_hash=workflow_hash,
                    policy=policy,
                    policy_hash=policy_hash,
                    status="BLOCKED",
                    failed_step_id=workflow.steps[3].id,
                    failure_code="APPROVAL_REQUIRED",
                    steps=[
                        StepResult(
                            step_id=workflow.steps[3].id,
                            action=workflow.steps[3].action,
                            locator=workflow.steps[3].locator.value,
                            status="blocked",
                            dispatch_state="not_dispatched",
                            failure_code="APPROVAL_REQUIRED",
                            reason="Promoted revision execution requires trusted store and authorization context.",
                            source_events=workflow.steps[3].source_events,
                        )
                    ],
                    artifacts=[],
                )
            try:
                claimed = AuthorizationService.consume_promoted_authorization(
                    auth_store,
                    promoted_auth,
                    workflow=workflow,
                    policy=policy,
                    outcome_spec=outcome_spec if outcome_spec is not None else W01_OUTCOME_SPEC,
                    now_utc=now_utc,
                )
            except Exception as exc:
                fail_code_opt_b: FailureCode = getattr(exc, "failure_code", "APPROVAL_REQUIRED")
                return _finalize_result(
                    run_id=actual_run_id,
                    workflow=workflow,
                    workflow_hash=workflow_hash,
                    policy=policy,
                    policy_hash=policy_hash,
                    status="BLOCKED",
                    failed_step_id=workflow.steps[3].id,
                    failure_code=fail_code_opt_b,
                    steps=[
                        StepResult(
                            step_id=workflow.steps[3].id,
                            action=workflow.steps[3].action,
                            locator=workflow.steps[3].locator.value,
                            status="blocked",
                            dispatch_state="not_dispatched",
                            failure_code=fail_code_opt_b,
                            reason=str(exc),
                            source_events=workflow.steps[3].source_events,
                        )
                    ],
                    artifacts=[],
                )

            consumed_proposal_id = claimed.repair_proposal_id
            consumed_approval_id = claimed.historical_approval_id
            repaired_loc = workflow.steps[3].locator.value
            if repaired_loc in policy.repair_allowed_locators:
                merged_locators = dict(policy.allowed_locators)
                merged_locators[repaired_loc] = policy.repair_allowed_locators[repaired_loc]
                effective_policy = policy.model_copy(update={"allowed_locators": merged_locators})
        elif repair_approval is None or approval_store is None or repair_proposal is None or original_workflow is None:
            return _finalize_result(
                run_id=actual_run_id,
                workflow=workflow,
                workflow_hash=workflow_hash,
                policy=policy,
                policy_hash=policy_hash,
                status="BLOCKED",
                failed_step_id=workflow.steps[3].id,
                failure_code="APPROVAL_REQUIRED",
                steps=[
                    StepResult(
                        step_id=workflow.steps[3].id,
                        action=workflow.steps[3].action,
                        locator=workflow.steps[3].locator.value,
                        status="blocked",
                        dispatch_state="not_dispatched",
                        failure_code="APPROVAL_REQUIRED",
                        reason="Repaired workflow execution requires explicit consumed approval.",
                        source_events=workflow.steps[3].source_events,
                    )
                ],
                artifacts=[],
            )
        else:
            try:
                consumed = approval_store.consume_for_execution(
                    repair_approval,
                    proposal=repair_proposal,
                    original_workflow=original_workflow,
                    candidate_workflow=workflow,
                    policy=policy,
                    now_utc=now_utc,
                )
            except Exception as exc:
                fail_code: FailureCode = getattr(exc, "failure_code", "APPROVAL_MISMATCH")
                return _finalize_result(
                    run_id=actual_run_id,
                    workflow=workflow,
                    workflow_hash=workflow_hash,
                    policy=policy,
                    policy_hash=policy_hash,
                    status="BLOCKED",
                    failed_step_id=workflow.steps[3].id,
                    failure_code=fail_code,
                    steps=[
                        StepResult(
                            step_id=workflow.steps[3].id,
                            action=workflow.steps[3].action,
                            locator=workflow.steps[3].locator.value,
                            status="blocked",
                            dispatch_state="not_dispatched",
                            failure_code=fail_code,
                            reason=str(exc),
                            source_events=workflow.steps[3].source_events,
                        )
                    ],
                    artifacts=[],
                )

            consumed_proposal_id = repair_proposal.proposal_id
            consumed_approval_id = consumed.approval_id
            repaired_loc = repair_proposal.proposed_locator
            if repaired_loc in policy.repair_allowed_locators:
                merged_locators = dict(policy.allowed_locators)
                merged_locators[repaired_loc] = policy.repair_allowed_locators[repaired_loc]
                effective_policy = policy.model_copy(update={"allowed_locators": merged_locators})

    if expected_workflow_hash is not None and workflow_hash != expected_workflow_hash:
        return _finalize_result(
            run_id=actual_run_id,
            workflow=workflow,
            workflow_hash=workflow_hash,
            policy=policy,
            policy_hash=policy_hash,
            status="BLOCKED",
            failed_step_id=workflow.steps[0].id,
            failure_code="PROVENANCE_MISMATCH",
            steps=[
                StepResult(
                    step_id=workflow.steps[0].id,
                    action=workflow.steps[0].action,
                    status="blocked",
                    dispatch_state="not_dispatched",
                    failure_code="PROVENANCE_MISMATCH",
                    reason="Workflow hash does not match expected provenance hash.",
                    source_events=workflow.steps[0].source_events,
                )
            ],
            artifacts=[],
        )

    policy_violation = _preflight_policy_check(workflow, effective_policy)
    if policy_violation is not None:
        code, reason = policy_violation
        return _finalize_result(
            run_id=actual_run_id,
            workflow=workflow,
            workflow_hash=workflow_hash,
            policy=policy,
            policy_hash=policy_hash,
            status="BLOCKED",
            failed_step_id=workflow.steps[0].id,
            failure_code=code,
            steps=[
                StepResult(
                    step_id=workflow.steps[0].id,
                    action=workflow.steps[0].action,
                    status="blocked",
                    dispatch_state="not_dispatched",
                    failure_code=code,
                    reason=reason,
                    source_events=workflow.steps[0].source_events,
                )
            ],
            artifacts=[],
        )

    output_dir.mkdir(parents=True, exist_ok=True)
    step_results: list[StepResult] = []
    artifacts: list[ArtifactRef] = []

    def _register_if_present(res: RunResult) -> RunResult:
        if run_registry is not None:
            run_registry.register(res, output_dir)
        return res

    def _run_with_page(page: Any) -> RunResult:
        def _route_guard(route: Any) -> None:
            req_url = route.request.url
            if req_url.startswith(f"{policy.allowed_origin}/") or req_url == policy.allowed_origin:
                route.continue_()
            else:
                route.abort("blockedbyclient")

        if hasattr(page, "route"):
            page.route("**/*", _route_guard)

        for step in workflow.steps:
            if isinstance(step, NavigateStep):
                try:
                    response = page.goto(step.url, wait_until="networkidle", timeout=policy.action_timeout_ms)
                    final_url = page.url
                    parts = urlsplit(final_url)
                    final_origin = f"{parts.scheme}://{parts.netloc}"
                    if final_origin != policy.allowed_origin or parts.path != policy.allowed_path:
                        step_results.append(
                            StepResult(
                                step_id=step.id,
                                action="navigate",
                                status="failed",
                                dispatch_state="dispatched_or_uncertain",
                                failure_code="UNEXPECTED_REDIRECT",
                                reason=f"Navigated to unauthorized target: {final_url}",
                                source_events=step.source_events,
                            )
                        )
                        return _register_if_present(_finalize_result(
                            run_id=actual_run_id,
                            workflow=workflow,
                            workflow_hash=workflow_hash,
                            policy=policy,
                            policy_hash=policy_hash,
                            status="FAILED",
                            failed_step_id=step.id,
                            failure_code="UNEXPECTED_REDIRECT",
                            steps=step_results,
                            artifacts=artifacts,
                        ))
                    if response is not None and response.status >= 400:
                        step_results.append(
                            StepResult(
                                step_id=step.id,
                                action="navigate",
                                status="failed",
                                dispatch_state="dispatched_or_uncertain",
                                failure_code="POLICY_VIOLATION",
                                reason=f"Unexpected HTTP status {response.status}",
                                source_events=step.source_events,
                            )
                        )
                        return _finalize_result(
                            run_id=actual_run_id,
                            workflow=workflow,
                            workflow_hash=workflow_hash,
                            policy=policy,
                            policy_hash=policy_hash,
                            status="FAILED",
                            failed_step_id=step.id,
                            failure_code="POLICY_VIOLATION",
                            steps=step_results,
                            artifacts=artifacts,
                        )
                    step_results.append(
                        StepResult(
                            step_id=step.id,
                            action="navigate",
                            status="passed",
                            dispatch_state="completed",
                            source_events=step.source_events,
                        )
                    )
                except Exception as exc:
                    step_results.append(
                        StepResult(
                            step_id=step.id,
                            action="navigate",
                            status="outcome_unknown",
                            dispatch_state="dispatched_or_uncertain",
                            failure_code="POST_DISPATCH_UNCERTAIN",
                            reason=f"Navigation error: {type(exc).__name__}",
                            source_events=step.source_events,
                        )
                    )
                    return _finalize_result(
                        run_id=actual_run_id,
                        workflow=workflow,
                        workflow_hash=workflow_hash,
                        policy=policy,
                        policy_hash=policy_hash,
                        status="OUTCOME_UNKNOWN",
                        failed_step_id=step.id,
                        failure_code="POST_DISPATCH_UNCERTAIN",
                        steps=step_results,
                        artifacts=artifacts,
                    )
                continue

            locator_value = step.locator.value
            expected_tag, expected_role = effective_policy.allowed_locators[locator_value]
            obs, fail_code, fail_reason = inspect_locator_preflight(
                page,
                locator_value=locator_value,
                expected_tag=expected_tag,
                expected_role=expected_role,
                timeout_ms=policy.preflight_timeout_ms,
            )
            if fail_code is not None:
                step_results.append(
                    StepResult(
                        step_id=step.id,
                        action=step.action,
                        locator=locator_value,
                        status="failed",
                        dispatch_state="not_dispatched",
                        failure_code=fail_code,
                        reason=fail_reason,
                        source_events=step.source_events,
                        locator_observation=obs,
                    )
                )
                return _register_if_present(_finalize_result(
                    run_id=actual_run_id,
                    workflow=workflow,
                    workflow_hash=workflow_hash,
                    policy=policy,
                    policy_hash=policy_hash,
                    status="FAILED",
                    failed_step_id=step.id,
                    failure_code=fail_code,
                    steps=step_results,
                    artifacts=artifacts,
                ))

            if isinstance(step, SelectOptionStep):
                try:
                    page.select_option(locator_value, step.value, timeout=policy.action_timeout_ms)
                    step_results.append(
                        StepResult(
                            step_id=step.id,
                            action="select_option",
                            locator=locator_value,
                            status="passed",
                            dispatch_state="completed",
                            source_events=step.source_events,
                            locator_observation=obs,
                        )
                    )
                except Exception as exc:
                    step_results.append(
                        StepResult(
                            step_id=step.id,
                            action="select_option",
                            locator=locator_value,
                            status="outcome_unknown",
                            dispatch_state="dispatched_or_uncertain",
                            failure_code="POST_DISPATCH_UNCERTAIN",
                            reason=f"Select dispatch failed: {type(exc).__name__}",
                            source_events=step.source_events,
                            locator_observation=obs,
                        )
                    )
                    return _finalize_result(
                        run_id=actual_run_id,
                        workflow=workflow,
                        workflow_hash=workflow_hash,
                        policy=policy,
                        policy_hash=policy_hash,
                        status="OUTCOME_UNKNOWN",
                        failed_step_id=step.id,
                        failure_code="POST_DISPATCH_UNCERTAIN",
                        steps=step_results,
                        artifacts=artifacts,
                    )
                continue

            # DownloadStep: conservative dispatch boundary
            try:
                with page.expect_download(timeout=policy.action_timeout_ms) as download_info:
                    page.click(locator_value, timeout=policy.action_timeout_ms)
                download = download_info.value
                suggested = Path(download.suggested_filename).name
                if not suggested or suggested in {".", ".."}:
                    raise ValueError("Invalid suggested filename")
                target_path = (output_dir / suggested).resolve()
                if target_path.parent != output_dir.resolve():
                    raise ValueError("Artifact path containment violation")
                download.save_as(str(target_path))
                raw_bytes = target_path.read_bytes()
                if len(raw_bytes) > policy.max_download_bytes:
                    raise ValueError("Downloaded artifact exceeded max_download_bytes")
                digest = hashlib.sha256(raw_bytes).hexdigest()
                artifacts.append(
                    ArtifactRef(
                        artifact_id=step.artifact_id,
                        relative_path=suggested,
                        size_bytes=len(raw_bytes),
                        sha256=digest,
                    )
                )
                step_results.append(
                    StepResult(
                        step_id=step.id,
                        action="download",
                        locator=locator_value,
                        status="passed",
                        dispatch_state="completed",
                        source_events=step.source_events,
                        locator_observation=obs,
                    )
                )
            except Exception as exc:
                step_results.append(
                    StepResult(
                        step_id=step.id,
                        action="download",
                        locator=locator_value,
                        status="outcome_unknown",
                        dispatch_state="dispatched_or_uncertain",
                        failure_code="POST_DISPATCH_UNCERTAIN",
                        reason=f"Download failed after possible dispatch: {type(exc).__name__}",
                        source_events=step.source_events,
                        locator_observation=obs,
                    )
                )
                return _register_if_present(_finalize_result(
                    run_id=actual_run_id,
                    workflow=workflow,
                    workflow_hash=workflow_hash,
                    policy=policy,
                    policy_hash=policy_hash,
                    status="OUTCOME_UNKNOWN",
                    failed_step_id=step.id,
                    failure_code="POST_DISPATCH_UNCERTAIN",
                    steps=step_results,
                    artifacts=artifacts,
                ))

        final_res = _finalize_result(
            run_id=actual_run_id,
            workflow=workflow,
            workflow_hash=workflow_hash,
            policy=effective_policy,
            policy_hash=policy_hash,
            status="ACTIONS_COMPLETED",
            steps=step_results,
            artifacts=artifacts,
        ).model_copy(
            update={
                "repair_proposal_id": consumed_proposal_id,
                "approval_id": consumed_approval_id,
            }
        )
        if run_registry is not None:
            run_registry.register(final_res, output_dir)
        return final_res

    if page_override is not None:
        return _run_with_page(page_override)

    with sync_playwright() as playwright:
        browser = playwright.chromium.launch(headless=True)
        context = browser.new_context(accept_downloads=True)
        page = context.new_page()
        try:
            return _run_with_page(page)
        finally:
            context.close()
            browser.close()
