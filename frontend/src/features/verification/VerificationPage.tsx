import { useCallback, useEffect, useRef, useState } from "react";
import { Link } from "react-router-dom";
import { ArrowRight, RefreshCw } from "lucide-react";
import { Pagination } from "@/components/common/Pagination";
import { EmptyState, ErrorState, LoadingState, PageHeader } from "@/components/common/StatePanels";
import { Badge } from "@/components/ui/badge";
import { Button } from "@/components/ui/button";
import { useAuth } from "@/features/auth/AuthProvider";
import { listExecutionRuns } from "@/features/executions/execution-api";
import type { RunSummary } from "@/features/executions/execution-types";
import { getRunVerification } from "@/features/verification/verification-api";
import type { VerificationDetailResponse } from "@/features/verification/verification-types";
import { ApiClientError } from "@/lib/api-errors";

const PAGE_SIZE = 20;

export function VerificationPage() {
  const { apiClient } = useAuth();
  const [runs, setRuns] = useState<RunSummary[]>([]);
  const [total, setTotal] = useState(0);
  const [offset, setOffset] = useState(0);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);
  const [checkedByRun, setCheckedByRun] = useState<Record<string, VerificationDetailResponse | "missing">>({});
  const [checkingRunId, setCheckingRunId] = useState<string | null>(null);

  const reqSeqRef = useRef(0);
  const controllerRef = useRef<AbortController | null>(null);

  const loadRuns = useCallback(
    async (targetOffset: number) => {
      controllerRef.current?.abort();
      const controller = new AbortController();
      controllerRef.current = controller;
      const seq = ++reqSeqRef.current;

      setLoading(true);
      setError(null);
      try {
        const res = await listExecutionRuns(apiClient, {
          limit: PAGE_SIZE,
          offset: targetOffset,
          signal: controller.signal,
        });
        if (controller.signal.aborted || seq !== reqSeqRef.current) return;
        setRuns(res.items);
        setTotal(res.total);
      } catch (err) {
        if (err instanceof DOMException && err.name === "AbortError") return;
        if (seq !== reqSeqRef.current) return;
        setRuns([]);
        setError(err instanceof ApiClientError ? err.message : "Failed to load runs for verification.");
      } finally {
        if (!controller.signal.aborted && seq === reqSeqRef.current) {
          setLoading(false);
        }
      }
    },
    [apiClient],
  );

  useEffect(() => {
    void loadRuns(offset);
    return () => {
      controllerRef.current?.abort();
    };
  }, [loadRuns, offset]);

  const handleCheckRun = async (runId: string) => {
    setCheckingRunId(runId);
    try {
      const res = await getRunVerification(apiClient, runId);
      setCheckedByRun((prev) => ({ ...prev, [runId]: res ?? "missing" }));
    } catch {
      // Leave unchecked on transient error; user can inspect run detail directly
    } finally {
      setCheckingRunId(null);
    }
  };

  return (
    <div className="space-y-6">
      <PageHeader
        title="Outcome Verification"
        description="Run-centric independent verification workspace. Global verification totals are not exposed by the API."
        actions={
          <Button type="button" variant="outline" size="sm" onClick={() => void loadRuns(offset)}>
            <RefreshCw className="h-3.5 w-3.5" aria-hidden="true" />
            Refresh
          </Button>
        }
      />

      {loading ? <LoadingState label="Loading runs for verification" /> : null}
      {!loading && error ? <ErrorState message={error} onRetry={() => void loadRuns(offset)} /> : null}
      {!loading && !error && runs.length === 0 ? (
        <EmptyState
          title="No execution runs available"
          description="Execute a workflow first, then independently verify its output from the run detail page."
          action={
            <Link to="/workflows">
              <Button type="button" variant="outline" size="sm">
                Browse workflows
              </Button>
            </Link>
          }
        />
      ) : null}
      {!loading && !error && runs.length > 0 ? (
        <div className="space-y-4">
          <div className="overflow-x-auto rounded-lg border border-border bg-card">
            <table className="w-full border-collapse text-left text-sm">
              <thead className="border-b border-border bg-background/60 text-xs uppercase tracking-wide text-muted-foreground">
                <tr>
                  <th className="px-4 py-3 font-medium">Run ID</th>
                  <th className="px-4 py-3 font-medium">Revision</th>
                  <th className="px-4 py-3 font-medium">Execution Status</th>
                  <th className="px-4 py-3 font-medium">Verification State</th>
                  <th className="px-4 py-3 text-right font-medium">Action</th>
                </tr>
              </thead>
              <tbody className="divide-y divide-border">
                {runs.map((run) => {
                  const cached = checkedByRun[run.run_id];
                  return (
                    <tr key={run.run_id} className="hover:bg-background/40">
                      <td className="px-4 py-3 font-mono text-xs text-foreground">{run.run_id}</td>
                      <td className="px-4 py-3 font-mono text-xs text-muted-foreground">{run.revision_id}</td>
                      <td className="px-4 py-3">
                        <Badge variant={run.status === "ACTIONS_COMPLETED" ? "success" : "destructive"}>
                          {run.status}
                        </Badge>
                      </td>
                      <td className="px-4 py-3 text-xs">
                        {cached === undefined ? (
                          <Button
                            type="button"
                            variant="outline"
                            size="sm"
                            disabled={checkingRunId === run.run_id}
                            onClick={() => void handleCheckRun(run.run_id)}
                          >
                            {checkingRunId === run.run_id ? "Checking..." : "Check status"}
                          </Button>
                        ) : cached === "missing" ? (
                          <Badge variant="neutral">Not verified yet</Badge>
                        ) : (
                          <Badge
                            variant={
                              cached.status === "VERIFIED"
                                ? "success"
                                : cached.status === "NOT_VERIFIED"
                                  ? "destructive"
                                  : "warning"
                            }
                          >
                            {cached.status}
                          </Badge>
                        )}
                      </td>
                      <td className="px-4 py-3 text-right">
                        <Link
                          to={`/runs/${encodeURIComponent(run.run_id)}`}
                          className="inline-flex items-center gap-1 text-xs font-medium text-primary hover:underline"
                        >
                          Open run verification
                          <ArrowRight className="h-3.5 w-3.5" aria-hidden="true" />
                        </Link>
                      </td>
                    </tr>
                  );
                })}
              </tbody>
            </table>
          </div>
          <Pagination total={total} limit={PAGE_SIZE} offset={offset} onPageChange={setOffset} />
        </div>
      ) : null}
    </div>
  );
}
