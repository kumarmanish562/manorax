"""Locator preflight validation, failure classification, and repair eligibility."""

from __future__ import annotations

from typing import Any

from manorax.execution_schemas import (
    FailureCode,
    LocatorObservation,
    RunResult,
    RuntimePolicy,
)
from manorax.generator import compute_workflow_hash
from manorax.schemas import Workflow


def _implicit_role(tag_name: str, explicit_role: str | None) -> str | None:
    if explicit_role:
        return explicit_role.strip().lower()
    if tag_name == "select":
        return "combobox"
    if tag_name == "button":
        return "button"
    return None


def inspect_locator_preflight(
    page: Any,
    locator_value: str,
    expected_tag: str,
    expected_role: str,
    timeout_ms: int,
) -> tuple[LocatorObservation, FailureCode | None, str | None]:
    """Resolve locator and validate uniqueness, semantics, visibility, and enabled state."""
    try:
        locator = page.locator(locator_value)
        match_count = int(locator.count())
    except Exception as exc:
        obs = LocatorObservation(locator_type="css_id", locator_value=locator_value, match_count=0)
        return obs, "PRE_DISPATCH_TIMEOUT", f"Preflight locator resolution failed: {type(exc).__name__}"

    if match_count == 0:
        obs = LocatorObservation(locator_type="css_id", locator_value=locator_value, match_count=0)
        return obs, "LOCATOR_NOT_FOUND", f"Locator {locator_value} resolved to 0 elements."

    if match_count > 1:
        obs = LocatorObservation(locator_type="css_id", locator_value=locator_value, match_count=match_count)
        return obs, "LOCATOR_AMBIGUOUS", f"Locator {locator_value} matched {match_count} elements."

    try:
        meta = locator.evaluate(
            """el => ({
                tag: el.tagName ? el.tagName.toLowerCase() : null,
                role: el.getAttribute('role')
            })""",
            timeout=timeout_ms,
        )
        observed_tag = meta.get("tag")
        observed_role = _implicit_role(observed_tag or "", meta.get("role"))
        visible = bool(locator.is_visible(timeout=timeout_ms))
        enabled = bool(locator.is_enabled(timeout=timeout_ms))
    except Exception as exc:
        obs = LocatorObservation(locator_type="css_id", locator_value=locator_value, match_count=1)
        return obs, "PRE_DISPATCH_TIMEOUT", f"Preflight inspection timed out: {type(exc).__name__}"

    obs = LocatorObservation(
        locator_type="css_id",
        locator_value=locator_value,
        match_count=1,
        observed_tag=observed_tag,
        observed_role=observed_role,
        visible=visible,
        enabled=enabled,
    )

    if observed_tag != expected_tag or observed_role != expected_role:
        return (
            obs,
            "ELEMENT_SEMANTICS_MISMATCH",
            f"Expected {expected_tag}/{expected_role}, observed {observed_tag}/{observed_role}.",
        )

    if not visible:
        return obs, "ELEMENT_NOT_VISIBLE", f"Target {locator_value} is not visible."

    if not enabled:
        return obs, "ELEMENT_DISABLED", f"Target {locator_value} is disabled."

    return obs, None, None


def evaluate_repair_eligibility(
    run_result: RunResult,
    workflow: Workflow,
    policy: RuntimePolicy,
) -> tuple[bool, str | None]:
    """Determine if a failed run qualifies for future W-01 repair evaluation (never executes repair)."""
    if run_result.status != "FAILED":
        return False, f"Run status {run_result.status} is not eligible for repair."

    if run_result.failure_code != "LOCATOR_NOT_FOUND":
        return False, f"Failure code {run_result.failure_code} is not eligible for missing-locator repair."

    if run_result.workflow_hash != compute_workflow_hash(workflow):
        return False, "Workflow hash provenance mismatch."

    if run_result.policy_id != policy.policy_id:
        return False, "Policy ID mismatch."

    if workflow.allowed_origins != [policy.allowed_origin]:
        return False, "Workflow origin is not authorized by runtime policy."

    if any(step.status == "outcome_unknown" for step in run_result.steps):
        return False, "Uncertain post-dispatch outcome is ineligible for repair."

    failed_steps = [step for step in run_result.steps if step.status == "failed"]
    if len(failed_steps) != 1:
        return False, "Expected exactly one failed step."

    failed_step = failed_steps[0]
    if failed_step.dispatch_state != "not_dispatched":
        return False, "Failed step was already dispatched or uncertain."

    if failed_step.action != "download" or failed_step.locator != "#export-csv":
        return False, f"Step {failed_step.step_id} ({failed_step.action}/{failed_step.locator}) is outside W-01 repair scope."

    return True, None
