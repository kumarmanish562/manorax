import { useCallback, useEffect, useRef, useState } from "react";
import { Link, useNavigate, useParams } from "react-router-dom";
import { ArrowLeft, FileText } from "lucide-react";
import { ErrorState, LoadingState, PageHeader } from "@/components/common/StatePanels";
import { Badge } from "@/components/ui/badge";
import { Button } from "@/components/ui/button";
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from "@/components/ui/card";
import { useAuth } from "@/features/auth/AuthProvider";
import { FailureDetails } from "@/features/executions/FailureDetails";
import { RunTimeline } from "@/features/executions/RunTimeline";
import { getRunDetail } from "@/features/executions/execution-api";
import type { RunDetailResponse } from "@/features/executions/execution-types";
import { requestRepairProposal } from "@/features/repairs/repair-api";
import { ApiClientError } from "@/lib/api-errors";

function runBadgeVariant(status: string): "success" | "destructive" | "warning" | "default" {
  if (status === "ACTIONS_COMPLETED") return "success";
  if (status === "FAILED") return "destructive";
  if (status === "OUTCOME_UNKNOWN") return "warning";
  return "default";
}

export function RunDetailPage() {
  const { runId } = useParams();
  const navigate = useNavigate();
  const { apiClient } = useAuth();

  const [run, setRun] = useState<RunDetailResponse | null>(null);
  const [loading, setLoading] = useState(true);
  const [notFound, setNotFound] = useState(false);
  const [error, setError] = useState<string | null>(null);

  const [isGeneratingRepair, setIsGeneratingRepair] = useState(false);
  const [generateError, setGenerateError] = useState<string | null>(null);
  const generateLockRef = useRef(false);
  const controllerRef = useRef<AbortController | null>(null);

  const loadRun = useCallback(async () => {
    if (!runId) {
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
      const detail = await getRunDetail(apiClient, runId, controller.signal);
      if (!controller.signal.aborted) {
        setRun(detail);
      }
    } catch (err) {
      if (err instanceof DOMException && err.name === "AbortError") return;
      if (err instanceof ApiClientError && err.status === 404) {
        setNotFound(true);
        setRun(null);
      } else {
        setError(err instanceof ApiClientError ? err.message : "Failed to load run detail.");
      }
    } finally {
      if (!controller.signal.aborted) {
        setLoading(false);
      }
    }
  }, [apiClient, runId]);

  useEffect(() => {
    void loadRun();
    return () => {
      controllerRef.current?.abort();
    };
  }, [loadRun]);

  const handleGenerateRepair = async () => {
    if (!run || generateLockRef.current) return;
    generateLockRef.current = true;
    setIsGeneratingRepair(true);
    setGenerateError(null);

    try {
      const result = await requestRepairProposal(apiClient, run.run_id);
      navigate(`/repairs/${encodeURIComponent(result.proposal.proposal_id)}`, {
        state: {
          proposalNotice: result.created
            ? "Repair proposal generated and awaiting explicit human decision."
            : "Opened existing repair proposal for this failed run.",
        },
      });
    } catch (err) {
      setGenerateError(err instanceof ApiClientError ? err.message : "Failed to generate repair proposal.");
    } finally {
      generateLockRef.current = false;
      setIsGeneratingRepair(false);
    }
  };

  if (loading) {
    return <LoadingState label="Loading run detail" />;
  }

  if (notFound) {
    return (
      <div className="space-y-4">
        <PageHeader
          title="Run Not Found"
          actions={
            <Link to="/runs">
              <Button type="button" variant="outline" size="sm">
                <ArrowLeft className="h-3.5 w-3.5" aria-hidden="true" />
                Back to runs
              </Button>
            </Link>
          }
        />
        <ErrorState message={`Execution run "${runId ?? ""}" was not found.`} />
      </div>
    );
  }

  if (error || !run) {
    return (
      <div className="space-y-4">
        <PageHeader
          title="Run Detail"
          actions={
            <Link to="/runs">
              <Button type="button" variant="outline" size="sm">
                <ArrowLeft className="h-3.5 w-3.5" aria-hidden="true" />
                Back to runs
              </Button>
            </Link>
          }
        />
        <ErrorState message={error ?? "Unable to load run detail."} onRetry={() => void loadRun()} />
      </div>
    );
  }

  return (
    <div className="space-y-6">
      <PageHeader
        title={`Run ${run.run_id}`}
        description={`Workflow ${run.workflow_id} · Revision ${run.revision_id}`}
        actions={
          <Link to="/runs">
            <Button type="button" variant="outline" size="sm">
              <ArrowLeft className="h-3.5 w-3.5" aria-hidden="true" />
              Back to runs
            </Button>
          </Link>
        }
      />

      <div className="grid gap-4 sm:grid-cols-2 lg:grid-cols-4">
        <Card>
          <CardContent className="pt-4">
            <p className="text-xs text-muted-foreground">Execution Outcome</p>
            <div className="mt-1.5">
              <Badge variant={runBadgeVariant(run.status)}>{run.status}</Badge>
            </div>
            <p className="mt-1 text-[11px] text-muted-foreground">
              {run.status === "ACTIONS_COMPLETED" ? "Browser actions completed (not yet VERIFIED)" : "Persisted worker status"}
            </p>
          </CardContent>
        </Card>
        <Card>
          <CardContent className="pt-4">
            <p className="text-xs text-muted-foreground">Verification State</p>
            <div className="mt-1.5">
              <Badge variant="neutral">Not verified here</Badge>
            </div>
            <p className="mt-1 text-[11px] text-muted-foreground">Independent verification belongs to BUILD-011</p>
          </CardContent>
        </Card>
        <Card>
          <CardContent className="pt-4">
            <p className="text-xs text-muted-foreground">Policy ID</p>
            <p className="mt-1 font-mono text-xs font-semibold text-foreground">{run.policy_id}</p>
          </CardContent>
        </Card>
        <Card>
          <CardContent className="pt-4">
            <p className="text-xs text-muted-foreground">Created</p>
            <p className="mt-1 font-mono text-xs font-semibold text-foreground">{run.created_at}</p>
          </CardContent>
        </Card>
      </div>

      <FailureDetails
        run={run}
        isGenerating={isGeneratingRepair}
        generateError={generateError}
        onGenerateRepair={() => void handleGenerateRepair()}
      />

      <RunTimeline steps={run.steps} />

      <Card>
        <CardHeader>
          <CardTitle>Captured Artifacts</CardTitle>
          <CardDescription>
            Sanitized artifact metadata only. Artifact downloads and verification belong to BUILD-011.
          </CardDescription>
        </CardHeader>
        <CardContent>
          {run.artifacts.length === 0 ? (
            <p className="text-sm text-muted-foreground">No artifacts were recorded for this run.</p>
          ) : (
            <ul className="divide-y divide-border text-xs">
              {run.artifacts.map((art) => (
                <li key={art.artifact_id} className="flex flex-col gap-1 py-2.5 first:pt-0 last:pb-0 sm:flex-row sm:items-center sm:justify-between">
                  <div className="flex items-center gap-2">
                    <FileText className="h-4 w-4 text-primary" aria-hidden="true" />
                    <span className="font-mono font-medium text-foreground">{art.relative_path}</span>
                    <Badge variant="neutral">{art.artifact_id}</Badge>
                  </div>
                  <div className="font-mono text-muted-foreground">
                    {art.size_bytes} B · sha256:{art.sha256.slice(0, 12)}...
                  </div>
                </li>
              ))}
            </ul>
          )}
        </CardContent>
      </Card>
    </div>
  );
}
