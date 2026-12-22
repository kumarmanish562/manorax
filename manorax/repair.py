"""Controlled repair candidate discovery, hard gates, scoring, and proposal generation."""

from __future__ import annotations

import hashlib
import json
import re
import uuid
from datetime import datetime, timedelta, timezone
from typing import Any
from urllib.parse import urlsplit

from playwright.sync_api import sync_playwright

from manorax.execution_schemas import RunResult, RuntimePolicy
from manorax.executor import compute_policy_hash
from manorax.failure_detection import evaluate_repair_eligibility
from manorax.generator import compute_workflow_hash
from manorax.repair_schemas import (
    CandidateObservation,
    HardGateResult,
    RepairedWorkflowCandidate,
    RepairEvaluationResult,
    RepairProposal,
    ScoreBreakdown,
    ScoredCandidate,
)
from manorax.schemas import Workflow

MAX_CANDIDATES = 10
MIN_SCORE = 80
MIN_SEPARATION = 15
ALLOWED_LOCATOR_RE = re.compile(r"^#[a-zA-Z0-9_-]{1,63}$")
DEFAULT_PROPOSAL_TTL_SECONDS = 300


def _normalize_label(label: str) -> str:
    return " ".join(label.strip().lower().split())


def discover_v2_candidates(
    policy: RuntimePolicy,
    *,
    target_url: str = "http://127.0.0.1:8765/reports?variant=v1",
    page_override: Any | None = None,
) -> list[CandidateObservation]:
    """Perform read-only discovery of export button candidates within the allowed fixture."""
    parts = urlsplit(target_url)
    origin = f"{parts.scheme}://{parts.netloc}"
    if origin != policy.allowed_origin or parts.path != policy.allowed_path:
        raise ValueError(f"Discovery URL {target_url} violates policy origin/path.")

    def _inspect(page: Any) -> list[CandidateObservation]:
        if hasattr(page, "route"):
            def _guard(route: Any) -> None:
                req_url = route.request.url
                if req_url.startswith(f"{policy.allowed_origin}/") or req_url == policy.allowed_origin:
                    route.continue_()
                else:
                    route.abort("blockedbyclient")

            page.route("**/*", _guard)

        page.goto(target_url, wait_until="networkidle", timeout=policy.action_timeout_ms)
        final_parts = urlsplit(page.url)
        final_origin = f"{final_parts.scheme}://{final_parts.netloc}"
        if final_origin != policy.allowed_origin or final_parts.path != policy.allowed_path:
            raise ValueError(f"Discovery redirected outside policy boundary: {page.url}")

        raw_candidates: list[dict[str, Any]] = page.evaluate(
            """(maxCount) => {
                const section = document.querySelector("section[aria-labelledby='report-center-heading']") || document;
                const buttons = Array.from(section.querySelectorAll("button[id]")).slice(0, maxCount);
                return buttons.map((el) => {
                    const parentSection = el.closest("section[aria-labelledby]");
                    return {
                        id: String(el.id || "").slice(0, 63),
                        tag: String(el.tagName || "").toLowerCase().slice(0, 32),
                        role: el.getAttribute("role") ? String(el.getAttribute("role")).toLowerCase().slice(0, 32) : "button",
                        label: String(el.textContent || "").trim().slice(0, 64),
                        container_id: parentSection ? String(parentSection.getAttribute("aria-labelledby") || "").slice(0, 64) : null,
                    };
                });
            }""",
            MAX_CANDIDATES,
        )

        observations: list[CandidateObservation] = []
        variant_param = "v1"
        if "variant=" in final_parts.query:
            for item in final_parts.query.split("&"):
                if item.startswith("variant="):
                    variant_param = item.split("=", 1)[1][:32]

        for item in raw_candidates[:MAX_CANDIDATES]:
            el_id = str(item.get("id", ""))
            locator_value = f"#{el_id}"
            if not ALLOWED_LOCATOR_RE.match(locator_value):
                continue
            loc = page.locator(locator_value)
            match_count = int(loc.count())
            visible = bool(loc.is_visible(timeout=policy.preflight_timeout_ms)) if match_count == 1 else False
            enabled = bool(loc.is_enabled(timeout=policy.preflight_timeout_ms)) if match_count == 1 else False
            observations.append(
                CandidateObservation(
                    locator_type="css_id",
                    locator_value=locator_value,
                    tag=str(item.get("tag", ""))[:32],
                    role=item.get("role"),
                    label=str(item.get("label", ""))[:64],
                    container_id=item.get("container_id"),
                    match_count=match_count,
                    visible=visible,
                    enabled=enabled,
                    page_origin=final_origin,
                    page_path=final_parts.path,
                    page_variant=variant_param,
                )
            )
        return observations

    if page_override is not None:
        return _inspect(page_override)

    with sync_playwright() as playwright:
        browser = playwright.chromium.launch(headless=True)
        context = browser.new_context(accept_downloads=False)
        page = context.new_page()
        try:
            return _inspect(page)
        finally:
            context.close()
            browser.close()


def evaluate_hard_gates(
    obs: CandidateObservation,
    *,
    original_workflow: Workflow,
    policy: RuntimePolicy,
) -> list[HardGateResult]:
    """Evaluate all mandatory hard safety gates before scoring."""
    return [
        HardGateResult(
            gate_name="exact_origin_and_route",
            passed=(obs.page_origin == policy.allowed_origin and obs.page_path == policy.allowed_path),
            reason=None if (obs.page_origin == policy.allowed_origin and obs.page_path == policy.allowed_path) else "Origin or route mismatch.",
        ),
        HardGateResult(
            gate_name="approved_candidate_locator",
            passed=(bool(ALLOWED_LOCATOR_RE.match(obs.locator_value)) and obs.locator_value in policy.repair_allowed_locators),
            reason=None if obs.locator_value in policy.repair_allowed_locators else f"Locator {obs.locator_value} is not in repair allowlist.",
        ),
        HardGateResult(
            gate_name="unique_resolution",
            passed=(obs.match_count == 1),
            reason=None if obs.match_count == 1 else f"Expected 1 match, found {obs.match_count}.",
        ),
        HardGateResult(
            gate_name="element_semantics",
            passed=(obs.tag == "button" and obs.role == "button"),
            reason=None if (obs.tag == "button" and obs.role == "button") else f"Expected button/button, got {obs.tag}/{obs.role}.",
        ),
        HardGateResult(
            gate_name="visible_and_enabled",
            passed=(obs.visible and obs.enabled),
            reason=None if (obs.visible and obs.enabled) else "Candidate is hidden or disabled.",
        ),
        HardGateResult(
            gate_name="preserved_workflow_intent",
            passed=(
                original_workflow.verification.expected_filename == "sales-2026-11.csv"
                and original_workflow.allowed_origins == [policy.allowed_origin]
            ),
            reason=None,
        ),
    ]


def score_candidate(obs: CandidateObservation, policy: RuntimePolicy) -> ScoreBreakdown:
    """Apply the authoritative 100-point deterministic scoring rubric."""
    semantic_role = 20 if (obs.tag == "button" and obs.role == "button") else 0
    intended_action = 25 if obs.locator_value in policy.repair_allowed_locators else 0

    normalized_label = _normalize_label(obs.label)
    if normalized_label == "export csv":
        label_similarity = 20
    elif "export" in normalized_label or "download" in normalized_label:
        label_similarity = 10
    else:
        label_similarity = 0

    container_context = 15 if obs.container_id == "report-center-heading" else 0
    locator_meta = 10 if (obs.locator_type == "css_id" and ALLOWED_LOCATOR_RE.match(obs.locator_value)) else 0
    visibility_enabled = 10 if (obs.visible and obs.enabled) else 0

    total = (
        semantic_role
        + intended_action
        + label_similarity
        + container_context
        + locator_meta
        + visibility_enabled
    )
    return ScoreBreakdown(
        semantic_role_compatibility=semantic_role,
        intended_action_compatibility=intended_action,
        approved_label_similarity=label_similarity,
        approved_container_context=container_context,
        locator_metadata_compatibility=locator_meta,
        visibility_and_enabled_state=visibility_enabled,
        total_score=total,
    )


def build_repaired_candidate_workflow(
    original_workflow: Workflow,
    proposed_locator: str,
) -> Workflow:
    """Build a distinct non-mutated child candidate Workflow with only step-4 locator patched."""
    if proposed_locator != "#download-report":
        raise ValueError(f"Unsupported W-01 repair locator: {proposed_locator}")

    payload = original_workflow.model_dump(mode="python")
    payload["version"] = original_workflow.version + 1
    payload["steps"][3]["locator"]["value"] = proposed_locator
    return Workflow.model_validate(payload, strict=True)


def compute_proposal_hash(proposal: RepairProposal | dict[str, Any]) -> str:
    """Compute canonical SHA-256 over immutable proposal fields (excluding proposal_hash)."""
    raw = proposal.model_dump(mode="json") if isinstance(proposal, RepairProposal) else dict(proposal)
    raw.pop("proposal_hash", None)
    canonical = json.dumps(raw, sort_keys=True, separators=(",", ":"), ensure_ascii=False)
    return hashlib.sha256(canonical.encode("utf-8")).hexdigest()


def evaluate_and_propose_repair(
    run_result: RunResult,
    original_workflow: Workflow,
    policy: RuntimePolicy,
    observations: list[CandidateObservation],
    *,
    proposal_id: str | None = None,
    ttl_seconds: int = DEFAULT_PROPOSAL_TTL_SECONDS,
    now_utc: datetime | None = None,
) -> RepairEvaluationResult:
    """Revalidate eligibility, apply hard gates, score candidates, and abstain or emit proposal."""
    if len(observations) > MAX_CANDIDATES:
        return RepairEvaluationResult(
            outcome="AMBIGUOUS",
            reason=f"Candidate count {len(observations)} exceeds limit ({MAX_CANDIDATES}).",
        )

    eligible, ineligibility_reason = evaluate_repair_eligibility(run_result, original_workflow, policy)
    if not eligible:
        return RepairEvaluationResult(
            outcome="NOT_ELIGIBLE",
            reason=ineligibility_reason or "Run is not eligible for repair.",
        )

    scored: list[ScoredCandidate] = []
    for obs in observations:
        gates = evaluate_hard_gates(obs, original_workflow=original_workflow, policy=policy)
        all_passed = all(g.passed for g in gates)
        breakdown = score_candidate(obs, policy)
        scored.append(
            ScoredCandidate(
                observation=obs,
                hard_gates=gates,
                all_hard_gates_passed=all_passed,
                score_breakdown=breakdown,
                total_score=breakdown.total_score,
            )
        )

    # Multiple candidates observed on page (e.g. ambiguous variant) -> abstain if >1 export-like controls exist
    # or if multiple gate-passing candidates lack >=15-pt separation.
    gate_passing = [c for c in scored if c.all_hard_gates_passed]
    gate_passing.sort(key=lambda c: (-c.total_score, c.observation.locator_value))

    if len(observations) > 1 and len(gate_passing) == 0:
        return RepairEvaluationResult(
            outcome="AMBIGUOUS",
            reason="Multiple candidate controls observed and none passed all hard safety gates.",
            candidates=scored,
        )

    if len(gate_passing) == 0:
        return RepairEvaluationResult(
            outcome="NO_CANDIDATE",
            reason="No candidate satisfied all mandatory hard safety gates.",
            candidates=scored,
        )

    top = gate_passing[0]
    if top.total_score < MIN_SCORE:
        return RepairEvaluationResult(
            outcome="NO_CANDIDATE",
            reason=f"Top candidate score {top.total_score} is below minimum threshold {MIN_SCORE}.",
            candidates=scored,
        )

    next_best_score: int | None = None
    separation_margin: int | None = None
    if len(gate_passing) >= 2:
        second = gate_passing[1]
        next_best_score = second.total_score
        separation_margin = top.total_score - second.total_score
        if separation_margin < MIN_SEPARATION:
            return RepairEvaluationResult(
                outcome="AMBIGUOUS",
                reason=f"Top candidate lead ({separation_margin}) is below minimum {MIN_SEPARATION}.",
                candidates=scored,
            )

    # Also abstain if multiple raw export-labeled candidates exist (e.g. .export-candidate buttons)
    export_like = [
        c for c in scored
        if c.observation.tag == "button"
        and _normalize_label(c.observation.label) == "export csv"
        and c.observation.visible
        and c.observation.enabled
    ]
    if len(export_like) > 1 and len(gate_passing) < 2:
        return RepairEvaluationResult(
            outcome="AMBIGUOUS",
            reason="Multiple indistinguishable export buttons observed on page.",
            candidates=scored,
        )

    original_hash = compute_workflow_hash(original_workflow)
    policy_hash = compute_policy_hash(policy)
    candidate_wf = build_repaired_candidate_workflow(original_workflow, top.observation.locator_value)
    candidate_hash = compute_workflow_hash(candidate_wf)

    current_time = (now_utc or datetime.now(timezone.utc)).astimezone(timezone.utc)
    bounded_ttl = max(1, min(ttl_seconds, 3600))
    created_str = current_time.isoformat().replace("+00:00", "Z")
    expires_str = (current_time + timedelta(seconds=bounded_ttl)).isoformat().replace("+00:00", "Z")

    actual_proposal_id = proposal_id or f"prop-{uuid.uuid4().hex[:12]}"
    proposal_body: dict[str, Any] = {
        "schema_version": "0.1.0",
        "proposal_id": actual_proposal_id,
        "failed_run_id": run_result.run_id,
        "workflow_id": original_workflow.workflow_id,
        "original_workflow_version": original_workflow.version,
        "original_workflow_hash": original_hash,
        "policy_id": policy.policy_id,
        "policy_hash": policy_hash,
        "failed_step_id": "step-4",
        "original_locator": "#export-csv",
        "proposed_locator": top.observation.locator_value,
        "candidate_workflow_hash": candidate_hash,
        "score": top.total_score,
        "score_breakdown": top.score_breakdown.model_dump(mode="python"),
        "next_best_score": next_best_score,
        "separation_margin": separation_margin,
        "hard_gates": [g.model_dump(mode="python") for g in top.hard_gates],
        "created_at": created_str,
        "expires_at": expires_str,
        "status": "AWAITING_APPROVAL",
    }
    proposal_body["proposal_hash"] = compute_proposal_hash(proposal_body)
    proposal = RepairProposal.model_validate(proposal_body, strict=True)

    revision = RepairedWorkflowCandidate(
        workflow=candidate_wf,
        parent_workflow_hash=original_hash,
        repair_proposal_id=proposal.proposal_id,
        status="PROPOSED",
    )

    return RepairEvaluationResult(
        outcome="PROPOSAL_CREATED",
        proposal=proposal,
        candidate_revision=revision,
        candidates=scored,
    )
