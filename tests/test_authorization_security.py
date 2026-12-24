"""Concurrency, reservation-lock, and recovery tests for Option B authorization."""

from __future__ import annotations

import threading
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import pytest

from manorax.authorization import AuthorizationService, PromotedAuthorizationError
from manorax.revision_service import rollback_active_revision
from manorax.store import ExecutionBusyError, PersistenceConflictError
from tests.test_authorization import _setup_promoted_v2


def test_concurrent_promoted_claim_allows_only_one_and_blocks_rollback_while_reserved(tmp_path: Path) -> None:
    store, wf_v1, cand_v2, pol, _ = _setup_promoted_v2(tmp_path)
    try:
        ctx = AuthorizationService.issue_promoted_reservation_and_job(
            store,
            workflow_id=wf_v1.workflow_id,
            job_id="job-conc-1",
            reservation_id="res-conc-1",
            policy=pol,
        )

        # Rollback is blocked while reservation is RESERVED
        with pytest.raises(PersistenceConflictError):
            rollback_active_revision(
                store,
                workflow_id=wf_v1.workflow_id,
                target_revision_id="w01-report-download:v1",
                expected_active_revision_id="w01-report-download:v2",
                authorized_by="owner",
            )

        # Second concurrent issue_promoted_reservation_and_job is blocked (ExecutionBusyError)
        with pytest.raises(ExecutionBusyError):
            AuthorizationService.issue_promoted_reservation_and_job(
                store,
                workflow_id=wf_v1.workflow_id,
                job_id="job-conc-2",
                reservation_id="res-conc-2",
                policy=pol,
            )

        # Simultaneous claims on the same PromotedExecutionAuthContext allow at most 1
        barrier = threading.Barrier(6)

        def _claim() -> str:
            barrier.wait(timeout=5.0)
            try:
                AuthorizationService.consume_promoted_authorization(store, ctx, workflow=cand_v2, policy=pol)
                return "CLAIMED"
            except PromotedAuthorizationError as exc:
                return exc.failure_code

        with ThreadPoolExecutor(max_workers=6) as pool:
            outcomes = list(pool.map(lambda _: _claim(), range(6)))

        assert outcomes.count("CLAIMED") == 1
        assert outcomes.count("APPROVAL_REUSED") == 5

        # Startup recovery marks unstarted/interrupted Option B job safely without auto-replaying
        recovered = store.recover_interrupted_jobs_and_reservations(is_pid_alive=lambda _pid: False)
        assert recovered >= 1
        res_after = store.get_reservation("res-conc-1")
        assert res_after is not None and res_after.status == "ORPHANED" and res_after.consumed is True
    finally:
        store.engine.dispose()
