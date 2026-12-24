"""Authenticated workflow run creation, listing, and detail API routes."""

from __future__ import annotations

from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, Path, Query, Request, Response, status

from manorax.api.errors import SECURITY_HEADERS
from manorax.api.schemas.jobs import ExecutionJobResponse
from manorax.api.schemas.runs import ExecuteWorkflowRequest, RunDetailResponse, RunListResponse
from manorax.api.security.dependencies import (
    AuthenticatedSession,
    require_authenticated_csrf,
    require_authenticated_session,
)
from manorax.api.services.execution_worker import WorkerUnavailableError
from manorax.api.services.orchestrator import (
    ApplicationOrchestrator,
    ApprovalRequiredError,
    RunNotFoundError,
    StaleRevisionError,
)
from manorax.api.services.workflow_service import WorkflowNotFoundError

router = APIRouter(tags=["runs"])

WorkflowIdPath = Annotated[str, Path(pattern=r"^[a-zA-Z0-9_-]{2,64}$")]
RunIdPath = Annotated[str, Path(pattern=r"^[a-zA-Z0-9_-]{4,64}$")]


def _apply_no_store(response: Response) -> None:
    for key, value in SECURITY_HEADERS.items():
        response.headers[key] = value


def _get_orchestrator(request: Request) -> ApplicationOrchestrator:
    orch: ApplicationOrchestrator | None = getattr(request.app.state, "orchestrator", None)
    if orch is None:
        raise HTTPException(status_code=500, detail="Execution orchestrator unavailable.")
    return orch


@router.post(
    "/workflows/{workflow_id}/runs",
    response_model=ExecutionJobResponse,
    status_code=status.HTTP_202_ACCEPTED,
)
def create_workflow_run(
    workflow_id: WorkflowIdPath,
    payload: ExecuteWorkflowRequest,
    response: Response,
    _session: AuthenticatedSession = Depends(require_authenticated_csrf),
    orchestrator: ApplicationOrchestrator = Depends(_get_orchestrator),
) -> ExecutionJobResponse:
    _apply_no_store(response)
    try:
        return orchestrator.request_execution(workflow_id, revision_id=payload.revision_id)
    except WorkflowNotFoundError as exc:
        raise HTTPException(status_code=404, detail="Workflow or revision not found.") from exc
    except ApprovalRequiredError as exc:
        raise HTTPException(status_code=403, detail="APPROVAL_REQUIRED") from exc
    except StaleRevisionError as exc:
        raise HTTPException(status_code=409, detail="STALE_REVISION: active revision changed before dispatch.") from exc
    except WorkerUnavailableError as exc:
        raise HTTPException(status_code=503, detail="Execution capacity unavailable.") from exc


@router.get("/runs", response_model=RunListResponse)
def list_runs(
    response: Response,
    workflow_id: Annotated[str | None, Query(pattern=r"^[a-zA-Z0-9_-]{2,64}$")] = None,
    limit: Annotated[int, Query(ge=1, le=100)] = 50,
    offset: Annotated[int, Query(ge=0, le=10000)] = 0,
    _session: AuthenticatedSession = Depends(require_authenticated_session),
    orchestrator: ApplicationOrchestrator = Depends(_get_orchestrator),
) -> RunListResponse:
    _apply_no_store(response)
    return orchestrator.list_runs(workflow_id=workflow_id, limit=limit, offset=offset)


@router.get("/runs/{run_id}", response_model=RunDetailResponse)
def get_run_detail(
    run_id: RunIdPath,
    response: Response,
    _session: AuthenticatedSession = Depends(require_authenticated_session),
    orchestrator: ApplicationOrchestrator = Depends(_get_orchestrator),
) -> RunDetailResponse:
    _apply_no_store(response)
    try:
        return orchestrator.get_run_detail(run_id)
    except RunNotFoundError as exc:
        raise HTTPException(status_code=404, detail="Run not found.") from exc
