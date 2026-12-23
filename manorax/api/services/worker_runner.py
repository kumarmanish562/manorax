"""Isolated subprocess entrypoint invoking MANORAX deterministic Playwright executor."""

from __future__ import annotations

import json
import sys
from pathlib import Path

from manorax.execution_schemas import RuntimePolicy
from manorax.executor import execute_workflow
from manorax.schemas import Workflow


def main() -> int:
    raw = sys.stdin.read()
    payload = json.loads(raw)
    workflow = Workflow.model_validate_json(payload["workflow_json"], strict=True)
    policy = RuntimePolicy.model_validate_json(payload["policy_json"], strict=True)
    output_dir = Path(payload["output_dir"])
    run_id = str(payload["run_id"])
    expected_hash = str(payload["expected_workflow_hash"])

    result = execute_workflow(
        workflow,
        policy,
        output_dir,
        expected_workflow_hash=expected_hash,
        run_id=run_id,
        run_registry=None,
    )
    sys.stdout.write(result.model_dump_json() + "\n")
    sys.stdout.flush()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
