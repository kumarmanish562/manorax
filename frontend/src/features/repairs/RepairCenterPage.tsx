import { useCallback, useEffect, useRef, useState } from "react";
import { Link } from "react-router-dom";
import { ArrowRight, RefreshCw } from "lucide-react";
import { Pagination } from "@/components/common/Pagination";
import { EmptyState, ErrorState, LoadingState, PageHeader } from "@/components/common/StatePanels";
import { Badge } from "@/components/ui/badge";
import { Button } from "@/components/ui/button";
import { useAuth } from "@/features/auth/AuthProvider";
import { listRepairProposals } from "@/features/repairs/repair-api";
import type { RepairProposalSummary } from "@/features/repairs/repair-types";
import { ApiClientError } from "@/lib/api-errors";

const PAGE_SIZE = 20;

function proposalVariant(status: string): "success" | "warning" | "destructive" | "default" {
  if (status === "APPROVED" || status === "EXECUTED") return "success";
  if (status === "AWAITING_APPROVAL") return "warning";
  if (status === "DENIED" || status === "EXPIRED") return "destructive";
  return "default";
}

export function RepairCenterPage() {
  const { apiClient } = useAuth();
  const [proposals, setProposals] = useState<RepairProposalSummary[]>([]);
  const [total, setTotal] = useState(0);
  const [offset, setOffset] = useState(0);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);

  const reqSeqRef = useRef(0);
  const controllerRef = useRef<AbortController | null>(null);

  const loadProposals = useCallback(
    async (targetOffset: number) => {
      controllerRef.current?.abort();
      const controller = new AbortController();
      controllerRef.current = controller;
      const seq = ++reqSeqRef.current;

      setLoading(true);
      setError(null);

      try {
        const res = await listRepairProposals(apiClient, {
          limit: PAGE_SIZE,
          offset: targetOffset,
          signal: controller.signal,
        });
        if (controller.signal.aborted || seq !== reqSeqRef.current) return;
        setProposals(res.items);
        setTotal(res.total);
      } catch (err) {
        if (err instanceof DOMException && err.name === "AbortError") return;
        if (seq !== reqSeqRef.current) return;
        setProposals([]);
        setError(err instanceof ApiClientError ? err.message : "Failed to load repair proposals.");
      } finally {
        if (!controller.signal.aborted && seq === reqSeqRef.current) {
          setLoading(false);
        }
      }
    },
    [apiClient],
  );

  useEffect(() => {
    void loadProposals(offset);
    return () => {
      controllerRef.current?.abort();
    };
  }, [loadProposals, offset]);

  return (
    <div className="space-y-6">
      <PageHeader
        title="Repair Center"
        description="Deterministic repair proposals awaiting or recording explicit human approval."
        actions={
          <Button type="button" variant="outline" size="sm" onClick={() => void loadProposals(offset)}>
            <RefreshCw className="h-3.5 w-3.5" aria-hidden="true" />
            Refresh
          </Button>
        }
      />

      {loading ? <LoadingState label="Loading repair proposals" /> : null}
      {!loading && error ? (
        <ErrorState message={error} onRetry={() => void loadProposals(offset)} />
      ) : null}
      {!loading && !error && proposals.length === 0 ? (
        <EmptyState
          title="No repair proposals generated"
          description="When an eligible workflow run fails with a supported locator error, request a repair proposal from its run detail page."
          action={
            <Link to="/runs">
              <Button type="button" variant="outline" size="sm">
                View execution runs
              </Button>
            </Link>
          }
        />
      ) : null}
      {!loading && !error && proposals.length > 0 ? (
        <div className="space-y-4">
          <div className="overflow-x-auto rounded-lg border border-border bg-card">
            <table className="w-full border-collapse text-left text-sm">
              <thead className="border-b border-border bg-background/60 text-xs uppercase tracking-wide text-muted-foreground">
                <tr>
                  <th className="px-4 py-3 font-medium">Proposal</th>
                  <th className="px-4 py-3 font-medium">Revisions</th>
                  <th className="px-4 py-3 font-medium">Locator Change</th>
                  <th className="px-4 py-3 font-medium">Score</th>
                  <th className="px-4 py-3 font-medium">Status</th>
                  <th className="px-4 py-3 text-right font-medium">Action</th>
                </tr>
              </thead>
              <tbody className="divide-y divide-border">
                {proposals.map((prop) => (
                  <tr key={prop.proposal_id} className="hover:bg-background/40">
                    <td className="px-4 py-3 text-xs">
                      <Link
                        to={`/repairs/${encodeURIComponent(prop.proposal_id)}`}
                        className="font-mono font-medium text-foreground hover:text-primary hover:underline"
                      >
                        {prop.proposal_id}
                      </Link>
                      <div className="mt-0.5 font-mono text-muted-foreground">Run: {prop.failed_run_id}</div>
                    </td>
                    <td className="px-4 py-3 font-mono text-xs text-muted-foreground">
                      {prop.original_revision_id} → {prop.candidate_revision_id}
                    </td>
                    <td className="px-4 py-3 font-mono text-xs">
                      <span className="text-destructive">{prop.original_locator}</span>
                      <span className="mx-1.5 text-muted-foreground">→</span>
                      <span className="text-success">{prop.proposed_locator}</span>
                    </td>
                    <td className="px-4 py-3 font-mono text-xs text-foreground">{prop.score}/100</td>
                    <td className="px-4 py-3">
                      <Badge variant={proposalVariant(prop.lifecycle_status)}>{prop.lifecycle_status}</Badge>
                    </td>
                    <td className="px-4 py-3 text-right">
                      <Link
                        to={`/repairs/${encodeURIComponent(prop.proposal_id)}`}
                        className="inline-flex items-center gap-1 text-xs font-medium text-primary hover:underline"
                      >
                        View proposal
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
