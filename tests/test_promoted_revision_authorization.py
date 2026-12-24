"""Direct execute_workflow security tests proving fail-closed Option B enforcement before browser launch."""

from __future__ import annotations

from pathlib import Path
from typing import Any

import pytest

from manorax.authorization import AuthorizationService
from manorax.authorization_schemas import PromotedExecutionAuthContext
from manorax.execution_schemas import RuntimePolicy
from manorax.executor import compute_policy_hash, execute_workflow
from manorax.generator import compute_workflow_hash
from manorax.repair import build_repaired_candidate_workflow
from manorax.verification_schemas import W01_OUTCOME_SPEC
from tests.test_authorization import _setup_promoted_v2


def test_direct_executor_rejects_fabricated_or_forged_promoted_auth_before_browser_launch(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    browser_launched = {"called": False}

    def _spy_playwright(*_args: Any, **_kwargs: Any) -> Any:
        browser_launched["called"] = True
        raise AssertionError("Browser must NOT launch on unauthorized execute_workflow call")

    monkeypatch.setattr("manorax.executor.sync_playwright", _spy_playwright)

    store, wf_v1, cand_v2, pol, ver_id = _setup_promoted_v2(tmp_path)
    try:
        v2_hash = compute_workflow_hash(cand_v2)
        pol_hash = compute_policy_hash(pol)

        # 1. Direct call with no approval or promoted_auth -> BLOCKED / APPROVAL_REQUIRED
        r1 = execute_workflow(cand_v2, pol, tmp_path / "d1")
        assert r1.status == "BLOCKED" and r1.failure_code == "APPROVAL_REQUIRED"

        # 2. Direct call with fabricated PromotedExecutionAuthContext & no store -> BLOCKED
        fake_ctx = PromotedExecutionAuthContext(
            authorization_id="auth-fake",
            reservation_id="res-fake",
            job_id="job-fake",
            workflow_id=cand_v2.workflow_id,
            revision_id="w01-report-download:v2",
            workflow_hash=v2_hash,
            policy_id=pol.policy_id,
            policy_hash=pol_hash,
            outcome_spec_id="sales-2026-11",
            outcome_spec_hash=W01_OUTCOME_SPEC.canonical_hash(),
            request_auth_token="fake-token-1234567890",
            repair_proposal_id="prop-001",
            historical_approval_id="appr-001",
            verification_id=ver_id,
        )
        r2 = execute_workflow(cand_v2, pol, tmp_path / "d2", promoted_auth=fake_ctx)
        assert r2.status == "BLOCKED" and r2.failure_code == "APPROVAL_REQUIRED"

        # 3. Direct call with fabricated context + real store (no reservation row) -> BLOCKED
        r3 = execute_workflow(cand_v2, pol, tmp_path / "d3", promoted_auth=fake_ctx, auth_store=store)
        assert r3.status == "BLOCKED" and r3.failure_code == "APPROVAL_REQUIRED"

        # 4. Issue real context, then tamper workflow / policy / replay -> all BLOCKED before browser launch
        real_ctx = AuthorizationService.issue_promoted_reservation_and_job(
            store,
            workflow_id=wf_v1.workflow_id,
            job_id="job-sec-1",
            reservation_id="res-sec-1",
            policy=pol,
        )
        bad_wf = cand_v2.model_copy(update={"version": 3})
        r4 = execute_workflow(bad_wf, pol, tmp_path / "d4", promoted_auth=real_ctx, auth_store=store)
        assert r4.status == "BLOCKED" and r4.failure_code == "APPROVAL_MISMATCH"

        bad_pol = pol.model_copy(update={"action_timeout_ms": 2000})
        r5 = execute_workflow(cand_v2, bad_pol, tmp_path / "d5", promoted_auth=real_ctx, auth_store=store)
        assert r5.status == "BLOCKED" and r5.failure_code == "APPROVAL_MISMATCH"

        wrong_job_ctx = real_ctx.model_copy(update={"job_id": "job-other"})
        r6 = execute_workflow(cand_v2, pol, tmp_path / "d6", promoted_auth=wrong_job_ctx, auth_store=store)
        assert r6.status == "BLOCKED" and r6.failure_code == "APPROVAL_MISMATCH"

        assert browser_launched["called"] is False
    finally:
        store.engine.dispose()
