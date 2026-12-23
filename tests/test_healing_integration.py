"""End-to-end real Chromium integration tests for P-EXP-006 and P-EXP-007."""

from __future__ import annotations

import json
import socket
import threading
import time
import urllib.error
import urllib.request
from collections.abc import Iterator
from contextlib import contextmanager
from pathlib import Path
from typing import Any

import pytest
import uvicorn

from fixture.app import create_app
from manorax.approval import ApprovalStore
from manorax.execution_schemas import RuntimePolicy
from manorax.executor import execute_workflow
from manorax.generator import compute_workflow_hash
from manorax.repair import discover_v2_candidates, evaluate_and_propose_repair
from manorax.schemas import Workflow

WORKFLOW_FIXTURE_PATH = Path(__file__).resolve().parent / "fixtures" / "workflow-v1.json"


def _load_workflow() -> Workflow:
    return Workflow.model_validate(json.loads(WORKFLOW_FIXTURE_PATH.read_text(encoding="utf-8")), strict=True)


def _is_port_free(port: int) -> bool:
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
        return sock.connect_ex(("127.0.0.1", port)) != 0


@contextmanager
def _run_fixture_8765() -> Iterator[Any]:
    if not _is_port_free(8765):
        pytest.skip("Port 8765 is already in use; skipping 127.0.0.1:8765 browser test.")
    app = create_app(default_variant="v1", force_variant=None)
    config = uvicorn.Config(app, host="127.0.0.1", port=8765, log_level="warning")
    server = uvicorn.Server(config)
    thread = threading.Thread(target=server.run, daemon=True)
    thread.start()

    deadline = time.monotonic() + 10.0
    while time.monotonic() < deadline:
        try:
            with urllib.request.urlopen("http://127.0.0.1:8765/health", timeout=1.0) as resp:
                if resp.status == 200:
                    break
        except (urllib.error.URLError, ConnectionError, TimeoutError):
            time.sleep(0.05)
    else:
        server.should_exit = True
        thread.join(timeout=2.0)
        raise RuntimeError("Fixture server failed to start on 127.0.0.1:8765")

    try:
        yield app
    finally:
        server.should_exit = True
        thread.join(timeout=5.0)


def test_end_to_end_v1_v2_failure_discovery_approval_and_repaired_replay(tmp_path: Path) -> None:
    original_workflow = _load_workflow()
    original_hash = compute_workflow_hash(original_workflow)
    policy = RuntimePolicy()
    store = ApprovalStore()

    with _run_fixture_8765() as app:
        # 1-3. Execute original workflow on V1 -> ACTIONS_COMPLETED + CSV
        v1_res = execute_workflow(original_workflow, policy, tmp_path / "v1", run_id="e2e-v1")
        assert v1_res.status == "ACTIONS_COMPLETED"
        assert len(v1_res.artifacts) == 1

        # 4-6. Mutate server to V2 -> LOCATOR_NOT_FOUND, not_dispatched
        app.state.force_variant = "v2"
        v2_fail = execute_workflow(original_workflow, policy, tmp_path / "v2-fail", run_id="e2e-v2-fail")
        assert v2_fail.status == "FAILED"
        assert v2_fail.failure_code == "LOCATOR_NOT_FOUND"
        assert v2_fail.steps[3].dispatch_state == "not_dispatched"

        # 7-10. Real Chromium read-only discovery + hard gates + scoring + immutable proposal
        observations = discover_v2_candidates(policy)
        assert len(observations) == 1
        assert observations[0].locator_value == "#download-report"

        eval_res = evaluate_and_propose_repair(v2_fail, original_workflow, policy, observations)
        assert eval_res.outcome == "PROPOSAL_CREATED"
        assert eval_res.proposal is not None and eval_res.candidate_revision is not None
        proposal = eval_res.proposal
        cand_wf = eval_res.candidate_revision.workflow
        assert proposal.score == 100

        # 11. Attempt execution without approval -> BLOCKED
        unauth_res = execute_workflow(cand_wf, policy, tmp_path / "unauth", run_id="e2e-unauth")
        assert unauth_res.status == "BLOCKED"
        assert unauth_res.failure_code == "APPROVAL_REQUIRED"

        # 12. Explicit DENY -> BLOCKED
        deny_rec = store.issue_decision(proposal, "DENY", original_workflow=original_workflow, policy=policy)
        deny_res = execute_workflow(
            cand_wf,
            policy,
            tmp_path / "deny",
            run_id="e2e-deny",
            repair_approval=deny_rec,
            approval_store=store,
            repair_proposal=proposal,
            original_workflow=original_workflow,
        )
        assert deny_res.status == "BLOCKED"
        assert deny_res.failure_code == "APPROVAL_DENIED"

        # 13-17. Explicit APPROVE -> consumed once -> repaired V2 replay ACTIONS_COMPLETED + CSV
        appr_rec = store.issue_decision(proposal, "APPROVE", original_workflow=original_workflow, policy=policy)
        repaired_dir = tmp_path / "repaired"
        repaired_res = execute_workflow(
            cand_wf,
            policy,
            repaired_dir,
            run_id="e2e-repaired",
            repair_approval=appr_rec,
            approval_store=store,
            repair_proposal=proposal,
            original_workflow=original_workflow,
        )
        assert repaired_res.status == "ACTIONS_COMPLETED"
        assert len(repaired_res.artifacts) == 1
        assert repaired_res.artifacts[0].relative_path == "sales-2026-11.csv"
        assert (repaired_dir / "sales-2026-11.csv").exists()
        assert repaired_res.repair_proposal_id == proposal.proposal_id
        assert repaired_res.approval_id == appr_rec.approval_id

        # 18-20. Reuse blocked & original workflow hash preserved
        reuse_res = execute_workflow(
            cand_wf,
            policy,
            tmp_path / "reuse",
            run_id="e2e-reuse",
            repair_approval=appr_rec,
            approval_store=store,
            repair_proposal=proposal,
            original_workflow=original_workflow,
        )
        assert reuse_res.status == "BLOCKED"
        assert reuse_res.failure_code == "APPROVAL_REUSED"
        assert compute_workflow_hash(original_workflow) == original_hash


def test_real_browser_ambiguous_variant_causes_abstention(tmp_path: Path) -> None:
    original_workflow = _load_workflow()
    policy = RuntimePolicy()

    with _run_fixture_8765() as app:
        app.state.force_variant = "ambiguous"
        fail_res = execute_workflow(original_workflow, policy, tmp_path / "ambig-fail", run_id="e2e-ambig")
        assert fail_res.status == "FAILED"
        assert fail_res.failure_code == "LOCATOR_NOT_FOUND"

        observations = discover_v2_candidates(policy)
        assert len(observations) == 2
        eval_res = evaluate_and_propose_repair(fail_res, original_workflow, policy, observations)
        assert eval_res.outcome == "AMBIGUOUS"
        assert eval_res.proposal is None
