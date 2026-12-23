"""Isolated subprocess entrypoint invoking MANORAX deterministic Playwright executor."""

from __future__ import annotations

import json
import sys
from pathlib import Path

from manorax.authorization_schemas import PromotedExecutionAuthContext
from manorax.database import create_sqlite_engine
from manorax.execution_schemas import RuntimePolicy
from manorax.executor import execute_workflow
from manorax.repair_schemas import ApprovalRecord, RepairProposal
from manorax.schemas import Workflow
from manorax.store import ManoraxStore


def main() -> int:
    raw = sys.stdin.read()
    payload = json.loads(raw)
    workflow = Workflow.model_validate_json(payload["workflow_json"], strict=True)
    policy = RuntimePolicy.model_validate_json(payload["policy_json"], strict=True)
    output_dir = Path(payload["output_dir"])
    run_id = str(payload["run_id"])
    expected_hash = str(payload["expected_workflow_hash"])

    repair_approval = None
    repair_proposal = None
    original_workflow = None
    approval_store = None
    promoted_auth = None
    auth_store = None
    engine = None

    try:
        if payload.get("repair_approval_json") is not None:
            engine = create_sqlite_engine(payload["db_path"])
            store = ManoraxStore(engine)
            approval_store = store.approval_store
            repair_approval = ApprovalRecord.model_validate_json(payload["repair_approval_json"], strict=True)
            repair_proposal = RepairProposal.model_validate_json(payload["repair_proposal_json"], strict=True)
            original_workflow = Workflow.model_validate_json(payload["original_workflow_json"], strict=True)
        elif payload.get("promoted_auth_json") is not None:
            engine = create_sqlite_engine(payload["db_path"])
            auth_store = ManoraxStore(engine)
            promoted_auth = PromotedExecutionAuthContext.model_validate_json(
                payload["promoted_auth_json"], strict=True
            )

        result = execute_workflow(
            workflow,
            policy,
            output_dir,
            expected_workflow_hash=expected_hash,
            run_id=run_id,
            repair_approval=repair_approval,
            approval_store=approval_store,
            repair_proposal=repair_proposal,
            original_workflow=original_workflow,
            promoted_auth=promoted_auth,
            auth_store=auth_store,
            run_registry=None,
        )
    finally:
        if engine is not None:
            engine.dispose()

    sys.stdout.write(result.model_dump_json() + "\n")
    sys.stdout.flush()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
