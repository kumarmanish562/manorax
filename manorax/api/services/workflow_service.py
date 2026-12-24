"""Application service orchestrating recording import, deterministic generation, and read queries."""

from __future__ import annotations

from typing import Any

from manorax.api.schemas.workflows import (
    RevisionDetailResponse,
    RevisionListResponse,
    RevisionSummary,
    WorkflowDetailResponse,
    WorkflowListResponse,
    WorkflowStepSummary,
    WorkflowSummary,
)
from manorax.db_models import WorkflowModel, WorkflowRevisionModel
from manorax.generator import generate_workflow
from manorax.schemas import DownloadStep, NavigateStep, SelectOptionStep, Workflow
from manorax.store import ManoraxStore


class WorkflowNotFoundError(LookupError):
    """Raised when a requested workflow or owned revision does not exist."""


def _summarize_steps(workflow: Workflow) -> list[WorkflowStepSummary]:
    items: list[WorkflowStepSummary] = []
    for step in workflow.steps:
        event_ids = [ref.event_id for ref in step.source_events]
        if isinstance(step, NavigateStep):
            items.append(
                WorkflowStepSummary(
                    id=step.id,
                    action=step.action,
                    url=step.url,
                    source_event_ids=event_ids,
                )
            )
        elif isinstance(step, SelectOptionStep):
            items.append(
                WorkflowStepSummary(
                    id=step.id,
                    action=step.action,
                    locator=step.locator.value,
                    value=step.value,
                    source_event_ids=event_ids,
                )
            )
        elif isinstance(step, DownloadStep):
            items.append(
                WorkflowStepSummary(
                    id=step.id,
                    action=step.action,
                    locator=step.locator.value,
                    artifact_id=step.artifact_id,
                    source_event_ids=event_ids,
                )
            )
    return items


def _build_workflow_detail(wf_row: WorkflowModel, rev_row: WorkflowRevisionModel) -> WorkflowDetailResponse:
    workflow = Workflow.model_validate_json(rev_row.workflow_json, strict=True)
    return WorkflowDetailResponse(
        workflow_id=wf_row.workflow_id,
        name=wf_row.name,
        schema_version=workflow.schema_version,
        active_revision_id=wf_row.active_revision_id,
        active_version=rev_row.version,
        active_lifecycle_status=rev_row.lifecycle_status,
        active_workflow_hash=rev_row.workflow_hash,
        source_session_id=workflow.source_session_id,
        allowed_origins=list(workflow.allowed_origins),
        steps=_summarize_steps(workflow),
        verification=workflow.verification,
        metadata=workflow.metadata,
        created_at=wf_row.created_at,
    )


def _build_revision_summary(rev_row: WorkflowRevisionModel) -> RevisionSummary:
    return RevisionSummary(
        revision_id=rev_row.revision_id,
        workflow_id=rev_row.workflow_id,
        version=rev_row.version,
        workflow_hash=rev_row.workflow_hash,
        parent_revision_id=rev_row.parent_revision_id,
        repair_proposal_id=rev_row.repair_proposal_id,
        lifecycle_status=rev_row.lifecycle_status,
        created_at=rev_row.created_at,
    )


def _build_revision_detail(rev_row: WorkflowRevisionModel) -> RevisionDetailResponse:
    workflow = Workflow.model_validate_json(rev_row.workflow_json, strict=True)
    return RevisionDetailResponse(
        revision_id=rev_row.revision_id,
        workflow_id=rev_row.workflow_id,
        version=rev_row.version,
        workflow_hash=rev_row.workflow_hash,
        parent_revision_id=rev_row.parent_revision_id,
        repair_proposal_id=rev_row.repair_proposal_id,
        lifecycle_status=rev_row.lifecycle_status,
        source_session_id=workflow.source_session_id,
        allowed_origins=list(workflow.allowed_origins),
        steps=_summarize_steps(workflow),
        verification=workflow.verification,
        metadata=workflow.metadata,
        created_at=rev_row.created_at,
    )


class WorkflowService:
    """Stateless application service delegating generation and persistence to existing core modules."""

    def __init__(self, store: ManoraxStore) -> None:
        self._store = store

    def import_recording(self, session_payload: dict[str, Any]) -> tuple[WorkflowDetailResponse, bool]:
        """Validate recording, deterministically generate W-01 workflow, and persist via ManoraxStore."""
        workflow = generate_workflow(session_payload, input_classification="recorder_export")
        existed_before = self._store.get_workflow_record(workflow.workflow_id) is not None
        self._store.save_initial_workflow(workflow)
        record = self._store.get_workflow_record(workflow.workflow_id)
        if record is None or record[1] is None:
            raise WorkflowNotFoundError("Persisted workflow could not be retrieved.")
        return _build_workflow_detail(record[0], record[1]), (not existed_before)

    def list_workflows(self, *, limit: int, offset: int) -> WorkflowListResponse:
        rows, total = self._store.list_workflows(limit=limit, offset=offset)
        items = [
            WorkflowSummary(
                workflow_id=wf.workflow_id,
                name=wf.name,
                active_revision_id=wf.active_revision_id,
                active_version=rev.version if rev is not None else None,
                active_lifecycle_status=rev.lifecycle_status if rev is not None else None,
                created_at=wf.created_at,
            )
            for wf, rev in rows
        ]
        return WorkflowListResponse(items=items, total=total, limit=limit, offset=offset)

    def get_workflow_detail(self, workflow_id: str) -> WorkflowDetailResponse:
        record = self._store.get_workflow_record(workflow_id)
        if record is None or record[1] is None:
            raise WorkflowNotFoundError(f"Workflow {workflow_id} not found.")
        return _build_workflow_detail(record[0], record[1])

    def list_revisions(self, workflow_id: str, *, limit: int, offset: int) -> RevisionListResponse:
        if self._store.get_workflow_record(workflow_id) is None:
            raise WorkflowNotFoundError(f"Workflow {workflow_id} not found.")
        rows, total = self._store.list_revisions(workflow_id, limit=limit, offset=offset)
        return RevisionListResponse(
            items=[_build_revision_summary(row) for row in rows],
            total=total,
            limit=limit,
            offset=offset,
        )

    def get_revision_detail(self, workflow_id: str, revision_id: str) -> RevisionDetailResponse:
        rev_row = self._store.get_revision_record(workflow_id, revision_id)
        if rev_row is None:
            raise WorkflowNotFoundError("Workflow revision not found.")
        return _build_revision_detail(rev_row)
