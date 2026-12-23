"""Authenticated repair proposal, APPROVE/DENY decision, and repaired execution API routes."""

from __future__ import annotations

from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, Path, Query, Request, Response, status

from manorax.api.errors import SECURITY_HEADERS
from manorax.api.schemas.jobs import ExecutionJobResponse
from manorax.api.schemas.repairs import (
    ApprovalDecisionRequest,
    ApprovalSummaryResponse,
    ExecuteRepairedRunRequest,
    RepairProposalDetailResponse,
    RepairProposalListResponse,
)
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
)
from manorax.api.services.repair_service import (
    ApprovalVault,
    ProposalNotFoundError,
    ProposalStateConflictError,
    RepairAbstentionError,
    RepairNotEligibleError,
    RepairService,
)
from manorax.approval import ApprovalError
from manorax.execution_schemas import RuntimePolicy
from manorax.store import ManoraxStore

router = APIRouter(tags=["repairs"])

RunIdPath = Annotated[str, Path(pattern=r"^[a-zA-Z0-9_-]{4,64}$")]
ProposalIdPath = Annotated[str, Path(pattern=r"^[a-zA-Z0-9_-]{4,64}$")]


def _apply_no_store(response: Response) -> None:
    for key, value in SECURITY_HEADERS.items():
        response.headers[key] = value


def _get_repair_service(request: Request) -> RepairService:
    store: ManoraxStore | None = getattr(request.app.state, "store", None)
    vault: ApprovalVault | None = getattr(request.app.state, "approval_vault", None)
    policy: RuntimePolicy | None = getattr(request.app.state, "runtime_policy", None)
    if store is None or vault is None:
        raise HTTPException(status_code=500, detail="Repair service unavailable.")
    return RepairService(store, vault, policy=policy)


def _get_orchestrator(request: Request) -> ApplicationOrchestrator:
    orch: ApplicationOrchestrator | None = getattr(request.app.state, "orchestrator", None)
    if orch is None:
        raise HTTPException(status_code=500, detail="Execution orchestrator unavailable.")
    return orch


@router.post("/runs/{run_id}/repair-proposals", response_model=RepairProposalDetailResponse)
def create_repair_proposal(
    run_id: RunIdPath,
    response: Response,
    _session: AuthenticatedSession = Depends(require_authenticated_csrf),
    service: RepairService = Depends(_get_repair_service),
) -> RepairProposalDetailResponse:
    _apply_no_store(response)
    try:
        detail, created = service.generate_proposal_for_run(run_id)
    except RunNotFoundError as exc:
        raise HTTPException(status_code=404, detail="Run not found.") from exc
    except RepairNotEligibleError as exc:
        raise HTTPException(status_code=400, detail="Run is not eligible for repair.") from exc
    except RepairAbstentionError as exc:
        raise HTTPException(status_code=409, detail="Repair abstained safely.") from exc

    response.status_code = status.HTTP_201_CREATED if created else status.HTTP_200_OK
    return detail


@router.get("/repair-proposals", response_model=RepairProposalListResponse)
def list_repair_proposals(
    response: Response,
    workflow_id: Annotated[str | None, Query(pattern=r"^[a-zA-Z0-9_-]{2,64}$")] = None,
    limit: Annotated[int, Query(ge=1, le=100)] = 50,
    offset: Annotated[int, Query(ge=0, le=10000)] = 0,
    _session: AuthenticatedSession = Depends(require_authenticated_session),
    service: RepairService = Depends(_get_repair_service),
) -> RepairProposalListResponse:
    _apply_no_store(response)
    return service.list_proposals(workflow_id=workflow_id, limit=limit, offset=offset)


@router.get("/repair-proposals/{proposal_id}", response_model=RepairProposalDetailResponse)
def get_repair_proposal_detail(
    proposal_id: ProposalIdPath,
    response: Response,
    _session: AuthenticatedSession = Depends(require_authenticated_session),
    service: RepairService = Depends(_get_repair_service),
) -> RepairProposalDetailResponse:
    _apply_no_store(response)
    try:
        return service.get_proposal_detail(proposal_id)
    except ProposalNotFoundError as exc:
        raise HTTPException(status_code=404, detail="Repair proposal not found.") from exc


@router.post("/repair-proposals/{proposal_id}/decision", response_model=ApprovalSummaryResponse)
def decide_repair_proposal(
    proposal_id: ProposalIdPath,
    payload: ApprovalDecisionRequest,
    response: Response,
    _session: AuthenticatedSession = Depends(require_authenticated_csrf),
    service: RepairService = Depends(_get_repair_service),
) -> ApprovalSummaryResponse:
    _apply_no_store(response)
    try:
        return service.decide_proposal(proposal_id, payload.decision)
    except ProposalNotFoundError as exc:
        raise HTTPException(status_code=404, detail="Repair proposal not found.") from exc
    except ProposalStateConflictError as exc:
        raise HTTPException(status_code=409, detail="Proposal decision conflict.") from exc
    except ApprovalError as exc:
        raise HTTPException(status_code=409, detail=exc.failure_code) from exc


@router.post(
    "/repair-proposals/{proposal_id}/runs",
    response_model=ExecutionJobResponse,
    status_code=status.HTTP_202_ACCEPTED,
)
def execute_repaired_proposal(
    proposal_id: ProposalIdPath,
    payload: ExecuteRepairedRunRequest,
    response: Response,
    _session: AuthenticatedSession = Depends(require_authenticated_csrf),
    orchestrator: ApplicationOrchestrator = Depends(_get_orchestrator),
) -> ExecutionJobResponse:
    _apply_no_store(response)
    try:
        return orchestrator.request_repaired_execution(proposal_id, payload.approval_id)
    except ProposalNotFoundError as exc:
        raise HTTPException(status_code=404, detail="Repair proposal not found.") from exc
    except (ApprovalRequiredError, ApprovalError) as exc:
        code = getattr(exc, "failure_code", "APPROVAL_REQUIRED")
        if code in {"APPROVAL_REUSED", "APPROVAL_EXPIRED"}:
            raise HTTPException(status_code=409, detail=code) from exc
        raise HTTPException(status_code=403, detail=code) from exc
    except ProposalStateConflictError as exc:
        raise HTTPException(status_code=409, detail="Proposal is not in an executable approved state.") from exc
    except WorkerUnavailableError as exc:
        raise HTTPException(status_code=503, detail="Execution capacity unavailable.") from exc
