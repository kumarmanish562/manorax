import { useCallback, useEffect, useRef, useState } from "react";
import { Link } from "react-router-dom";
import { ArrowRight, RefreshCw } from "lucide-react";
import { Pagination } from "@/components/common/Pagination";
import { EmptyState, ErrorState, LoadingState, PageHeader } from "@/components/common/StatePanels";
import { Badge } from "@/components/ui/badge";
import { Button } from "@/components/ui/button";
import { Input } from "@/components/ui/input";
import { Label } from "@/components/ui/label";
import { useAuth } from "@/features/auth/AuthProvider";
import { listExecutionRuns } from "@/features/executions/execution-api";
import type { RunSummary } from "@/features/executions/execution-types";
import { ApiClientError } from "@/lib/api-errors";

const PAGE_SIZE = 20;

function runStatusVariant(status: string): "success" | "destructive" | "warning" | "default" {
  if (status === "ACTIONS_COMPLETED") return "success";
  if (status === "FAILED") return "destructive";
  if (status === "OUTCOME_UNKNOWN") return "warning";
  return "default";
}

export function RunsPage() {
  const { apiClient } = useAuth();
  const [runs, setRuns] = useState<RunSummary[]>([]);
  const [total, setTotal] = useState(0);
  const [offset, setOffset] = useState(0);
  const [workflowFilter, setWorkflowFilter] = useState("");
  const [appliedWorkflowFilter, setAppliedWorkflowFilter] = useState("");
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);

  const reqSeqRef = useRef(0);
  const controllerRef = useRef<AbortController | null>(null);

  const loadRuns = useCallback(
    async (targetOffset: number, wfFilter: string) => {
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
          workflowId: wfFilter || undefined,
          signal: controller.signal,
        });
        if (controller.signal.aborted || seq !== reqSeqRef.current) return;
        setRuns(res.items);
        setTotal(res.total);
      } catch (err) {
        if (err instanceof DOMException && err.name === "AbortError") return;
        if (seq !== reqSeqRef.current) return;
        setRuns([]);
        setError(err instanceof ApiClientError ? err.message : "Failed to load execution runs.");
      } finally {
        if (!controller.signal.aborted && seq === reqSeqRef.current) {
          setLoading(false);
        }
      }
    },
    [apiClient],
  );

  useEffect(() => {
    void loadRuns(offset, appliedWorkflowFilter);
    return () => {
      controllerRef.current?.abort();
    };
  }, [loadRuns, offset, appliedWorkflowFilter]);

  return (
    <div className="space-y-6">
      <PageHeader
        title="Execution Runs"
        description="Persisted deterministic Playwright runs. ACTIONS_COMPLETED does not imply VERIFIED."
        actions={
          <Button
            type="button"
            variant="outline"
            size="sm"
            onClick={() => void loadRuns(offset, appliedWorkflowFilter)}
          >
            <RefreshCw className="h-3.5 w-3.5" aria-hidden="true" />
            Refresh
          </Button>
        }
      />

      <form
        className="flex flex-col gap-2 sm:flex-row sm:items-end"
        onSubmit={(e) => {
          e.preventDefault();
          setOffset(0);
          setAppliedWorkflowFilter(workflowFilter.trim());
        }}
      >
        <div className="w-full max-w-sm space-y-1.5">
          <Label htmlFor="runs-workflow-filter">Filter by workflow ID</Label>
          <Input
            id="runs-workflow-filter"
            value={workflowFilter}
            onChange={(e) => setWorkflowFilter(e.target.value)}
            placeholder="e.g. w01-report-download"
          />
        </div>
        <div className="flex gap-2">
          <Button type="submit" variant="outline" size="sm">
            Apply filter
          </Button>
          {appliedWorkflowFilter ? (
            <Button
              type="button"
              variant="ghost"
              size="sm"
              onClick={() => {
                setWorkflowFilter("");
                setAppliedWorkflowFilter("");
                setOffset(0);
              }}
            >
              Clear
            </Button>
          ) : null}
        </div>
      </form>

      {loading ? <LoadingState label="Loading execution runs" /> : null}
      {!loading && error ? (
        <ErrorState message={error} onRetry={() => void loadRuns(offset, appliedWorkflowFilter)} />
      ) : null}
      {!loading && !error && runs.length === 0 ? (
        <EmptyState
          title="No execution runs recorded"
          description="Open an imported workflow to confirm and dispatch a deterministic execution run."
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
                  <th className="px-4 py-3 font-medium">Workflow / Revision</th>
                  <th className="px-4 py-3 font-medium">Execution Status</th>
                  <th className="px-4 py-3 font-medium">Failure</th>
                  <th className="px-4 py-3 font-medium">Created</th>
                  <th className="px-4 py-3 text-right font-medium">Action</th>
                </tr>
              </thead>
              <tbody className="divide-y divide-border">
                {runs.map((run) => (
                  <tr key={run.run_id} className="hover:bg-background/40">
                    <td className="px-4 py-3 font-mono text-xs text-foreground">
                      <Link to={`/runs/${encodeURIComponent(run.run_id)}`} className="hover:text-primary hover:underline">
                        {run.run_id}
                      </Link>
                    </td>
                    <td className="px-4 py-3 text-xs">
                      <div className="font-mono text-foreground">{run.workflow_id}</div>
                      <div className="font-mono text-muted-foreground">{run.revision_id}</div>
                    </td>
                    <td className="px-4 py-3">
                      <Badge variant={runStatusVariant(run.status)}>{run.status}</Badge>
                    </td>
                    <td className="px-4 py-3 font-mono text-xs text-muted-foreground">
                      {run.failure_code ? `${run.failure_code} (${run.failed_step_id ?? "step"})` : "None"}
                    </td>
                    <td className="px-4 py-3 font-mono text-xs text-muted-foreground">
                      {run.created_at.slice(0, 19).replace("T", " ")}
                    </td>
                    <td className="px-4 py-3 text-right">
                      <Link
                        to={`/runs/${encodeURIComponent(run.run_id)}`}
                        className="inline-flex items-center gap-1 text-xs font-medium text-primary hover:underline"
                      >
                        View run
                        <ArrowRight className="h-3.5 w-3.5" aria-hidden="true" />
                      </Link>
                    </td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
          <Pagination total={total} limit={PAGE_SIZE} offset={offset} onPageChange={setOffset} />
        </div>
      ) : null}
    </div>
  );
}
