import { useCallback, useEffect, useRef, useState } from "react";
import { Link, useLocation, useParams, useSearchParams } from "react-router-dom";
import { ArrowLeft, CheckCircle2, Play } from "lucide-react";
import { ErrorState, LoadingState, PageHeader } from "@/components/common/StatePanels";
import { Alert } from "@/components/ui/alert";
import { Badge } from "@/components/ui/badge";
import { Button } from "@/components/ui/button";
import { Card, CardContent } from "@/components/ui/card";
import { useAuth } from "@/features/auth/AuthProvider";
import { JobStatusPanel } from "@/features/executions/JobStatusPanel";
import { RunExecutionDialog } from "@/features/executions/RunExecutionDialog";
import type { ExecutionJobResponse } from "@/features/executions/execution-types";
import { useJobPolling } from "@/features/executions/useJobPolling";
import { PromotionDialog } from "@/features/revisions/PromotionDialog";
import { RollbackDialog } from "@/features/revisions/RollbackDialog";
import { OutcomeSpecification } from "@/features/workflows/OutcomeSpecification";
import { RevisionDetail } from "@/features/workflows/RevisionDetail";
import { RevisionHistory } from "@/features/workflows/RevisionHistory";
import { WorkflowStepViewer } from "@/features/workflows/WorkflowStepViewer";
import {
  getWorkflowDetail,
  getWorkflowRevisionDetail,
  listWorkflowRevisions,
} from "@/features/workflows/workflow-api";
import type {
  RevisionDetailResponse,
  RevisionSummary,
  WorkflowDetailResponse,
} from "@/features/workflows/workflow-types";
import { ApiClientError } from "@/lib/api-errors";
import { cn } from "@/lib/utils";

type DetailTab = "steps" | "revisions" | "outcome";
const REVISION_PAGE_SIZE = 20;

export function WorkflowDetailPage() {
  const { workflowId } = useParams();
  const location = useLocation();
  const [searchParams, setSearchParams] = useSearchParams();
  const { apiClient } = useAuth();

  const importNotice =
    typeof (location.state as { importNotice?: unknown } | null)?.importNotice === "string"
      ? ((location.state as { importNotice: string }).importNotice)
      : null;

  const initialPromoteVerificationId =
    typeof (location.state as { promoteVerificationId?: unknown } | null)?.promoteVerificationId === "string"
      ? ((location.state as { promoteVerificationId: string }).promoteVerificationId)
      : null;

  const [activeTab, setActiveTab] = useState<DetailTab>(initialPromoteVerificationId ? "revisions" : "steps");
  const [lifecycleNotice, setLifecycleNotice] = useState<string | null>(null);
  const [promoteCandidateId, setPromoteCandidateId] = useState<string | null>(null);
  const [rollbackTargetId, setRollbackTargetId] = useState<string | null>(null);
  const [workflow, setWorkflow] = useState<WorkflowDetailResponse | null>(null);
  const [workflowLoading, setWorkflowLoading] = useState(true);
  const [workflowError, setWorkflowError] = useState<string | null>(null);
  const [notFound, setNotFound] = useState(false);

  const [revisions, setRevisions] = useState<RevisionSummary[]>([]);
  const [revisionsTotal, setRevisionsTotal] = useState(0);
  const [revisionsOffset, setRevisionsOffset] = useState(0);
  const [revisionsLoading, setRevisionsLoading] = useState(false);
  const [revisionsError, setRevisionsError] = useState<string | null>(null);

  const [selectedRevisionId, setSelectedRevisionId] = useState<string | null>(null);
  const [revisionDetail, setRevisionDetail] = useState<RevisionDetailResponse | null>(null);
  const [revisionDetailLoading, setRevisionDetailLoading] = useState(false);
  const [revisionDetailError, setRevisionDetailError] = useState<string | null>(null);

  const [execDialogOpen, setExecDialogOpen] = useState(false);
  const urlJobId = searchParams.get("job");
  const [activeJob, setActiveJob] = useState<ExecutionJobResponse | null>(null);
  const monitoredJobId = activeJob?.job_id ?? urlJobId;

  const polling = useJobPolling(monitoredJobId);

  const detailControllerRef = useRef<AbortController | null>(null);
  const revListControllerRef = useRef<AbortController | null>(null);
  const revDetailControllerRef = useRef<AbortController | null>(null);

  const loadWorkflow = useCallback(async () => {
    if (!workflowId) {
      setNotFound(true);
      setWorkflowLoading(false);
      return;
    }
    detailControllerRef.current?.abort();
    const controller = new AbortController();
    detailControllerRef.current = controller;

    setWorkflowLoading(true);
    setWorkflowError(null);
    setNotFound(false);

    try {
      const data = await getWorkflowDetail(apiClient, workflowId, controller.signal);
      if (!controller.signal.aborted) {
        setWorkflow(data);
      }
    } catch (err) {
      if (err instanceof DOMException && err.name === "AbortError") {
        return;
      }
      if (err instanceof ApiClientError && err.status === 404) {
        setNotFound(true);
        setWorkflow(null);
      } else {
        setWorkflowError(err instanceof ApiClientError ? err.message : "Failed to load workflow detail.");
      }
    } finally {
      if (!controller.signal.aborted) {
        setWorkflowLoading(false);
      }
    }
  }, [apiClient, workflowId]);

  const loadRevisions = useCallback(
    async (targetOffset: number) => {
      if (!workflowId) {
        return;
      }
      revListControllerRef.current?.abort();
      const controller = new AbortController();
      revListControllerRef.current = controller;

      setRevisionsLoading(true);
      setRevisionsError(null);

      try {
        const res = await listWorkflowRevisions(apiClient, workflowId, {
          limit: REVISION_PAGE_SIZE,
          offset: targetOffset,
          signal: controller.signal,
        });
        if (!controller.signal.aborted) {
          setRevisions(res.items);
          setRevisionsTotal(res.total);
        }
      } catch (err) {
        if (err instanceof DOMException && err.name === "AbortError") {
          return;
        }
        setRevisionsError(err instanceof ApiClientError ? err.message : "Failed to load revisions.");
      } finally {
        if (!controller.signal.aborted) {
          setRevisionsLoading(false);
        }
      }
    },
    [apiClient, workflowId],
  );

  const loadRevisionDetail = useCallback(
    async (revisionId: string) => {
      if (!workflowId) {
        return;
      }
      revDetailControllerRef.current?.abort();
      const controller = new AbortController();
      revDetailControllerRef.current = controller;

      setSelectedRevisionId(revisionId);
      setRevisionDetailLoading(true);
      setRevisionDetailError(null);

      try {
        const detail = await getWorkflowRevisionDetail(apiClient, workflowId, revisionId, controller.signal);
        if (!controller.signal.aborted) {
          setRevisionDetail(detail);
        }
      } catch (err) {
        if (err instanceof DOMException && err.name === "AbortError") {
          return;
        }
        setRevisionDetail(null);
        setRevisionDetailError(err instanceof ApiClientError ? err.message : "Failed to load revision detail.");
      } finally {
        if (!controller.signal.aborted) {
          setRevisionDetailLoading(false);
        }
      }
    },
    [apiClient, workflowId],
  );

  useEffect(() => {
    setSelectedRevisionId(null);
    setRevisionDetail(null);
    setRevisionsOffset(0);
    void loadWorkflow();
    return () => {
      detailControllerRef.current?.abort();
      revListControllerRef.current?.abort();
      revDetailControllerRef.current?.abort();
    };
  }, [loadWorkflow]);

  useEffect(() => {
    if (workflow && !notFound) {
      void loadRevisions(revisionsOffset);
    }
  }, [workflow, notFound, revisionsOffset, loadRevisions]);

  if (workflowLoading) {
    return <LoadingState label="Loading workflow detail" />;
  }

  if (notFound) {
    return (
      <div className="space-y-4">
        <PageHeader
          title="Workflow Not Found"
          description="The requested workflow could not be located in the local MANORAX store."
          actions={
            <Link to="/workflows">
              <Button type="button" variant="outline" size="sm">
                <ArrowLeft className="h-3.5 w-3.5" aria-hidden="true" />
                Back to workflows
              </Button>
            </Link>
          }
        />
        <ErrorState message={`Workflow "${workflowId ?? ""}" was not found.`} />
      </div>
    );
  }

  if (workflowError || !workflow) {
    return (
      <div className="space-y-4">
        <PageHeader
          title="Workflow Detail"
          actions={
            <Link to="/workflows">
              <Button type="button" variant="outline" size="sm">
                <ArrowLeft className="h-3.5 w-3.5" aria-hidden="true" />
                Back to workflows
              </Button>
            </Link>
          }
        />
        <ErrorState
          message={workflowError ?? "Unable to load workflow detail."}
          onRetry={() => void loadWorkflow()}
        />
      </div>
    );
  }

  return (
    <div className="space-y-6">
      <PageHeader
        title={workflow.name}
        description={`Workflow ${workflow.workflow_id} · Deterministic local automation specification`}
        actions={
          <>
            <Link to="/workflows">
              <Button type="button" variant="outline" size="sm">
                <ArrowLeft className="h-3.5 w-3.5" aria-hidden="true" />
                Back to workflows
              </Button>
            </Link>
            <Button
              type="button"
              size="sm"
              disabled={!workflow.active_revision_id}
              onClick={() => setExecDialogOpen(true)}
            >
              <Play className="h-3.5 w-3.5" aria-hidden="true" />
              Execute active revision
            </Button>
          </>
        }
      />

      {monitoredJobId ? (
        <JobStatusPanel
          acceptedJobId={monitoredJobId}
          job={polling.job}
          isPolling={polling.isPolling}
          monitoringUnavailable={polling.monitoringUnavailable}
          errorMessage={polling.errorMessage}
        />
      ) : null}

      {importNotice || lifecycleNotice ? (
        <Alert
          variant="default"
          className="flex items-center gap-2 border-success/40 bg-success/10 text-success"
        >
          <CheckCircle2 className="h-4 w-4 shrink-0" aria-hidden="true" />
          <span>{lifecycleNotice ?? importNotice}</span>
        </Alert>
      ) : null}

      <div className="grid gap-4 sm:grid-cols-2 lg:grid-cols-4">
        <Card className="min-w-0">
          <CardContent className="pt-4">
            <p className="text-xs text-muted-foreground">Active Lifecycle</p>
            <div className="mt-1.5">
              <Badge variant="default">{workflow.active_lifecycle_status ?? "UNKNOWN"}</Badge>
            </div>
          </CardContent>
        </Card>
        <Card className="min-w-0">
          <CardContent className="pt-4">
            <p className="text-xs text-muted-foreground">Active Revision</p>
            <p className="mt-1 break-all font-mono text-sm font-semibold text-foreground">
              {workflow.active_revision_id ?? "None"}
              {workflow.active_version !== null ? ` (v${workflow.active_version})` : ""}
            </p>
          </CardContent>
        </Card>
        <Card className="min-w-0">
          <CardContent className="pt-4">
            <p className="text-xs text-muted-foreground">Workflow Steps</p>
            <p className="mt-1 text-lg font-bold text-foreground">{workflow.steps.length}</p>
          </CardContent>
        </Card>
        <Card className="min-w-0">
          <CardContent className="pt-4">
            <p className="text-xs text-muted-foreground">Approved Origin</p>
            <p className="mt-1 break-all font-mono text-xs font-medium text-foreground">
              {workflow.allowed_origins.join(", ")}
            </p>
          </CardContent>
        </Card>
      </div>

      <Card className="min-w-0">
        <CardContent className="pt-4">
          <dl className="grid gap-3 text-xs sm:grid-cols-2 lg:grid-cols-4">
            <div className="min-w-0">
              <dt className="text-muted-foreground">Source session</dt>
              <dd className="mt-0.5 break-all font-mono text-foreground">{workflow.source_session_id}</dd>
            </div>
            <div className="min-w-0">
              <dt className="text-muted-foreground">Policy ID</dt>
              <dd className="mt-0.5 break-all font-mono text-foreground">{workflow.metadata.policy_id}</dd>
            </div>
            <div className="min-w-0">
              <dt className="text-muted-foreground">Input classification</dt>
              <dd className="mt-0.5 break-all font-mono text-foreground">{workflow.metadata.input_classification}</dd>
            </div>
            <div className="min-w-0">
              <dt className="text-muted-foreground">Created</dt>
              <dd className="mt-0.5 break-all font-mono text-foreground">{workflow.created_at}</dd>
            </div>
          </dl>
        </CardContent>
      </Card>

      <div role="tablist" aria-label="Workflow detail sections" className="flex flex-wrap gap-2 border-b border-border pb-2">
        {(
          [
            { id: "steps", label: "Workflow steps" },
            { id: "revisions", label: `Revision history (${revisionsTotal})` },
            { id: "outcome", label: "Outcome specification" },
          ] as const
        ).map((tab) => (
          <button
            key={tab.id}
            type="button"
            role="tab"
            aria-selected={activeTab === tab.id}
            onClick={() => setActiveTab(tab.id)}
            className={cn(
              "rounded-md px-3 py-1.5 text-sm font-medium transition-colors focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-ring",
              activeTab === tab.id
                ? "bg-primary/15 text-primary"
                : "text-muted-foreground hover:bg-accent hover:text-foreground",
            )}
          >
            {tab.label}
          </button>
        ))}
      </div>

      {activeTab === "steps" ? <WorkflowStepViewer steps={workflow.steps} /> : null}

      {activeTab === "revisions" ? (
        <div className="space-y-6">
          <RevisionHistory
            revisions={revisions}
            total={revisionsTotal}
            limit={REVISION_PAGE_SIZE}
            offset={revisionsOffset}
            activeRevisionId={workflow.active_revision_id}
            selectedRevisionId={selectedRevisionId}
            loading={revisionsLoading}
            error={revisionsError}
            onRetry={() => void loadRevisions(revisionsOffset)}
            onPageChange={setRevisionsOffset}
            onSelectRevision={(revId) => void loadRevisionDetail(revId)}
            onPromoteRevision={(revId) => setPromoteCandidateId(revId)}
            onRollbackRevision={(revId) => setRollbackTargetId(revId)}
          />
          {selectedRevisionId ? (
            <RevisionDetail
              revision={revisionDetail}
              activeRevisionId={workflow.active_revision_id}
              loading={revisionDetailLoading}
              error={revisionDetailError}
              onRetry={() => void loadRevisionDetail(selectedRevisionId)}
            />
          ) : null}
        </div>
      ) : null}

      {activeTab === "outcome" ? <OutcomeSpecification verification={workflow.verification} /> : null}

      <RunExecutionDialog
        open={execDialogOpen}
        workflow={workflow}
        onClose={() => setExecDialogOpen(false)}
        onDispatched={(job) => {
          setExecDialogOpen(false);
          setActiveJob(job);
          setSearchParams({ job: job.job_id }, { replace: true });
        }}
      />

      {promoteCandidateId ? (
        <PromotionDialog
          open={true}
          workflowId={workflow.workflow_id}
          expectedActiveRevisionId={workflow.active_revision_id}
          candidateRevisionId={promoteCandidateId}
          initialVerificationId={initialPromoteVerificationId}
          onClose={() => setPromoteCandidateId(null)}
          onPromoted={(promoted) => {
            setPromoteCandidateId(null);
            setLifecycleNotice(`Promoted ${promoted.revision_id} as the active revision.`);
            void loadWorkflow();
            void loadRevisions(revisionsOffset);
          }}
        />
      ) : null}

      {rollbackTargetId ? (
        <RollbackDialog
          open={true}
          workflowId={workflow.workflow_id}
          currentActiveRevisionId={workflow.active_revision_id}
          targetRevisionId={rollbackTargetId}
          onClose={() => setRollbackTargetId(null)}
          onRolledBack={(rolledBack) => {
            setRollbackTargetId(null);
            setLifecycleNotice(`Rolled back active revision to ${rolledBack.revision_id}.`);
            void loadWorkflow();
            void loadRevisions(revisionsOffset);
          }}
        />
      ) : null}
    </div>
  );
}
