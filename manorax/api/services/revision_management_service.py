"""Application service for verified revision promotion, rollback, and redacted audit queries."""

from __future__ import annotations

import json
from typing import Any

from manorax.api.schemas.audit import AuditEventItem, AuditEventListResponse
from manorax.api.schemas.workflows import RevisionSummary
from manorax.api.services.workflow_service import WorkflowNotFoundError
from manorax.db_models import WorkflowRevisionModel
from manorax.execution_schemas import RuntimePolicy
from manorax.revision_service import promote_verified_candidate, rollback_active_revision
from manorax.store import ManoraxStore
from manorax.verification_schemas import W01_OUTCOME_SPEC, OutcomeSpecification

REDACTED_DETAIL_KEYS = frozenset(
    {"nonce", "nonce_digest", "session_token", "csrf_token", "bootstrap_code", "auth_token_digest"}
)


def _to_rev_summary(rev: WorkflowRevisionModel) -> RevisionSummary:
    return RevisionSummary(
        revision_id=rev.revision_id,
        workflow_id=rev.workflow_id,
        version=rev.version,
        workflow_hash=rev.workflow_hash,
        parent_revision_id=rev.parent_revision_id,
        repair_proposal_id=rev.repair_proposal_id,
        lifecycle_status=rev.lifecycle_status,
        created_at=rev.created_at,
    )


def _sanitize_value(value: Any) -> Any:
    if isinstance(value, dict):
        return {
            k: ("[REDACTED]" if str(k).lower() in REDACTED_DETAIL_KEYS else _sanitize_value(v))
            for k, v in value.items()
        }
    if isinstance(value, list):
        return [_sanitize_value(item) for item in value]
    return value


def _sanitize_audit_detail(raw_json: str) -> dict[str, Any]:
    parsed = json.loads(raw_json)
    if not isinstance(parsed, dict):
        return {}
    return _sanitize_value(parsed)


class RevisionManagementService:
    """Orchestrates verified promotion, rollback, and audit history queries."""

    def __init__(
        self,
        store: ManoraxStore,
        *,
        policy: RuntimePolicy | None = None,
        outcome_spec: OutcomeSpecification = W01_OUTCOME_SPEC,
    ) -> None:
        self._store = store
        self._policy = policy if policy is not None else RuntimePolicy()
        self._outcome_spec = outcome_spec

    def promote(
        self,
        *,
        workflow_id: str,
        candidate_revision_id: str,
        verification_id: str,
        expected_active_revision_id: str | None = None,
    ) -> RevisionSummary:
        if self._store.get_workflow_record(workflow_id) is None:
            raise WorkflowNotFoundError(f"Workflow {workflow_id} not found.")
        rev = promote_verified_candidate(
            self._store,
            workflow_id=workflow_id,
            candidate_revision_id=candidate_revision_id,
            verification_id=verification_id,
            policy=self._policy,
            outcome_spec=self._outcome_spec,
            expected_active_revision_id=expected_active_revision_id,
        )
        return _to_rev_summary(rev)

    def rollback(
        self,
        *,
        workflow_id: str,
        target_revision_id: str,
        reason: str,
        expected_active_revision_id: str | None = None,
    ) -> RevisionSummary:
        if self._store.get_workflow_record(workflow_id) is None:
            raise WorkflowNotFoundError(f"Workflow {workflow_id} not found.")
        rev = rollback_active_revision(
            self._store,
            workflow_id=workflow_id,
            target_revision_id=target_revision_id,
            authorized_by="owner",
            reason=reason,
            expected_active_revision_id=expected_active_revision_id,
        )
        return _to_rev_summary(rev)

    def list_audit(
        self,
        *,
        workflow_id: str | None = None,
        run_id: str | None = None,
        event_type: str | None = None,
        limit: int = 50,
        offset: int = 0,
    ) -> AuditEventListResponse:
        rows, total = self._store.list_audit_events_paginated(
            workflow_id=workflow_id,
            run_id=run_id,
            event_type=event_type,
            limit=limit,
            offset=offset,
        )
        items = [
            AuditEventItem(
                event_id=r.event_id,
                event_type=r.event_type,
                workflow_id=r.workflow_id,
                revision_id=r.revision_id,
                run_id=r.run_id,
                proposal_id=r.proposal_id,
                approval_id=r.approval_id,
                verification_id=r.verification_id,
                detail=_sanitize_audit_detail(r.detail_json),
                created_at=r.created_at,
            )
            for r in rows
        ]
        return AuditEventListResponse(items=items, total=total, limit=limit, offset=offset)
