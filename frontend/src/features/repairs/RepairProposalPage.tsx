import { useCallback, useEffect, useRef, useState } from "react";
import { Link, useLocation, useParams, useSearchParams } from "react-router-dom";
import { ArrowLeft, CheckCircle2, Play, ShieldX } from "lucide-react";
import { ErrorState, LoadingState, PageHeader } from "@/components/common/StatePanels";
import { Alert } from "@/components/ui/alert";
import { Badge } from "@/components/ui/badge";
import { Button } from "@/components/ui/button";
import { Card, CardContent } from "@/components/ui/card";
import { useAuth } from "@/features/auth/AuthProvider";
import { JobStatusPanel } from "@/features/executions/JobStatusPanel";
import type { ExecutionJobResponse } from "@/features/executions/execution-types";
import { useJobPolling } from "@/features/executions/useJobPolling";
import { RepairComparison } from "@/features/repairs/RepairComparison";
import { RepairDecisionDialog } from "@/features/repairs/RepairDecisionDialog";
import { RepairedExecutionDialog } from "@/features/repairs/RepairedExecutionDialog";
import { getRepairProposalDetail } from "@/features/repairs/repair-api";
import type {
  ApprovalDecision,
  ApprovalSummaryResponse,
  RepairProposalDetailResponse,
} from "@/features/repairs/repair-types";
import { ApiClientError } from "@/lib/api-errors";

function statusVariant(status: string): "success" | "warning" | "destructive" | "default" {
  if (status === "APPROVED" || status === "EXECUTED") return "success";
  if (status === "AWAITING_APPROVAL") return "warning";
  if (status === "DENIED" || status === "EXPIRED") return "destructive";
  return "default";
}

export function RepairProposalPage() {
  const { proposalId } = useParams();
  const location = useLocation();
  const [searchParams, setSearchParams] = useSearchParams();
  const { apiClient } = useAuth();

  const initialNotice =
    typeof (location.state as { proposalNotice?: unknown } | null)?.proposalNotice === "string"
      ? (location.state as { proposalNotice: string }).proposalNotice
      : null;

  const [proposal, setProposal] = useState<RepairProposalDetailResponse | null>(null);
  const [loading, setLoading] = useState(true);
  const [notFound, setNotFound] = useState(false);
  const [error, setError] = useState<string | null>(null);
  const [notice, setNotice] = useState<string | null>(initialNotice);

  const [pendingDecision, setPendingDecision] = useState<ApprovalDecision | null>(null);
  const [execDialogOpen, setExecDialogOpen] = useState(false);
  const [activeJob, setActiveJob] = useState<ExecutionJobResponse | null>(null);
  const monitoredJobId = activeJob?.job_id ?? searchParams.get("job");

  const controllerRef = useRef<AbortController | null>(null);

  const loadProposal = useCallback(async () => {
    if (!proposalId) {
      setNotFound(true);
      setLoading(false);
      return;
    }
    controllerRef.current?.abort();
    const controller = new AbortController();
    controllerRef.current = controller;

    setLoading(true);
    setError(null);
    setNotFound(false);

    try {
      const detail = await getRepairProposalDetail(apiClient, proposalId, controller.signal);
      if (!controller.signal.aborted) {
        setProposal(detail);
      }
    } catch (err) {
      if (err instanceof DOMException && err.name === "AbortError") return;
      if (err instanceof ApiClientError && err.status === 404) {
        setNotFound(true);
        setProposal(null);
      } else {
        setError(err instanceof ApiClientError ? err.message : "Failed to load repair proposal.");
      }
    } finally {
      if (!controller.signal.aborted) {
        setLoading(false);
      }
    }
  }, [apiClient, proposalId]);

  useEffect(() => {
    void loadProposal();
    return () => {
      controllerRef.current?.abort();
    };
  }, [loadProposal]);

  const polling = useJobPolling(monitoredJobId, {
    onTerminal: () => {
      void loadProposal();
    },
  });

  if (loading) {
    return <LoadingState label="Loading repair proposal" />;
  }

  if (notFound) {
    return (
      <div className="space-y-4">
        <PageHeader
          title="Repair Proposal Not Found"
          actions={
            <Link to="/repairs">
              <Button type="button" variant="outline" size="sm">
                <ArrowLeft className="h-3.5 w-3.5" aria-hidden="true" />
                Back to repair center
              </Button>
            </Link>
          }
        />
        <ErrorState message={`Repair proposal "${proposalId ?? ""}" was not found.`} />
      </div>
    );
  }

  if (error || !proposal) {
    return (
      <div className="space-y-4">
        <PageHeader
          title="Repair Proposal"
          actions={
            <Link to="/repairs">
              <Button type="button" variant="outline" size="sm">
                <ArrowLeft className="h-3.5 w-3.5" aria-hidden="true" />
                Back to repair center
              </Button>
            </Link>
          }
        />
        <ErrorState message={error ?? "Unable to load repair proposal."} onRetry={() => void loadProposal()} />
      </div>
    );
  }

  const canDecide = proposal.lifecycle_status === "AWAITING_APPROVAL";
  const canExecuteRepaired =
    proposal.lifecycle_status === "APPROVED" && Boolean(proposal.latest_approval_id);

  const handleDecided = (summary: ApprovalSummaryResponse) => {
    setPendingDecision(null);
    setNotice(
      summary.decision === "APPROVE"
        ? `Repair approved (approval ${summary.approval_id}). You may now explicitly confirm repaired execution.`
        : `Repair proposal denied (decision ${summary.approval_id}). Repaired execution is blocked.`,
    );
    void loadProposal();
  };

  const handleDispatched = (job: ExecutionJobResponse) => {
    setExecDialogOpen(false);
    setActiveJob(job);
    setSearchParams({ job: job.job_id }, { replace: true });
    setNotice(`Repaired execution job ${job.job_id} accepted (HTTP 202). Monitoring status below.`);
    void loadProposal();
  };

  return (
    <div className="space-y-6">
      <PageHeader
        title={`Proposal ${proposal.proposal_id}`}
        description={`Workflow ${proposal.workflow_id} · Failed run ${proposal.failed_run_id}`}
        actions={
          <div className="flex flex-wrap items-center gap-2">
            <Link to="/repairs">
              <Button type="button" variant="outline" size="sm">
                <ArrowLeft className="h-3.5 w-3.5" aria-hidden="true" />
                Back to repair center
              </Button>
            </Link>
            {canDecide ? (
              <>
                <Button
                  type="button"
                  variant="destructive"
                  size="sm"
                  onClick={() => setPendingDecision("DENY")}
                >
                  <ShieldX className="h-3.5 w-3.5" aria-hidden="true" />
                  Deny repair
                </Button>
                <Button type="button" size="sm" onClick={() => setPendingDecision("APPROVE")}>
                  <CheckCircle2 className="h-3.5 w-3.5" aria-hidden="true" />
                  Approve repair
                </Button>
              </>
            ) : null}
            {canExecuteRepaired ? (
              <Button type="button" size="sm" onClick={() => setExecDialogOpen(true)}>
                <Play className="h-3.5 w-3.5" aria-hidden="true" />
                Execute approved repair
              </Button>
            ) : null}
          </div>
        }
      />

      {notice ? (
        <Alert variant="default" className="border-primary/40 bg-primary/10 text-foreground">
          {notice}
        </Alert>
      ) : null}

      <div className="grid gap-4 sm:grid-cols-2 lg:grid-cols-4">
        <Card>
          <CardContent className="pt-4">
            <p className="text-xs text-muted-foreground">Proposal Lifecycle</p>
            <div className="mt-1.5">
              <Badge variant={statusVariant(proposal.lifecycle_status)}>{proposal.lifecycle_status}</Badge>
            </div>
          </CardContent>
        </Card>
        <Card>
          <CardContent className="pt-4">
            <p className="text-xs text-muted-foreground">Latest Approval</p>
            <p className="mt-1 font-mono text-xs font-semibold text-foreground">
              {proposal.latest_approval_id
                ? `${proposal.latest_approval_id} (${proposal.latest_decision ?? ""})`
                : "No decision yet"}
            </p>
          </CardContent>
        </Card>
        <Card>
          <CardContent className="pt-4">
            <p className="text-xs text-muted-foreground">Policy Binding</p>
            <p className="mt-1 font-mono text-xs font-semibold text-foreground">{proposal.policy_id}</p>
          </CardContent>
        </Card>
        <Card>
          <CardContent className="pt-4">
            <p className="text-xs text-muted-foreground">Expires</p>
            <p className="mt-1 font-mono text-xs font-semibold text-foreground">{proposal.expires_at}</p>
          </CardContent>
        </Card>
      </div>

      {monitoredJobId ? (
        <JobStatusPanel
          acceptedJobId={monitoredJobId}
          job={polling.job}
          isPolling={polling.isPolling}
          monitoringUnavailable={polling.monitoringUnavailable}
          errorMessage={polling.errorMessage}
        />
      ) : null}

      <RepairComparison proposal={proposal} />

      <RepairDecisionDialog
        open={pendingDecision !== null}
        decision={pendingDecision}
        proposal={proposal}
        onClose={() => setPendingDecision(null)}
        onDecided={handleDecided}
      />

      {proposal.latest_approval_id ? (
        <RepairedExecutionDialog
          open={execDialogOpen}
          proposal={proposal}
          approvalId={proposal.latest_approval_id}
          onClose={() => setExecDialogOpen(false)}
          onDispatched={handleDispatched}
        />
      ) : null}
    </div>
  );
}
