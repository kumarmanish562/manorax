import { useCallback, useEffect, useMemo, useRef, useState } from "react";
import { useNavigate } from "react-router-dom";
import { RefreshCw, Search, Upload } from "lucide-react";
import { Pagination } from "@/components/common/Pagination";
import { EmptyState, ErrorState, LoadingState, PageHeader } from "@/components/common/StatePanels";
import { Button } from "@/components/ui/button";
import { Input } from "@/components/ui/input";
import { Label } from "@/components/ui/label";
import { useAuth } from "@/features/auth/AuthProvider";
import { WorkflowImportDialog } from "@/features/workflows/WorkflowImportDialog";
import { WorkflowTable } from "@/features/workflows/WorkflowTable";
import { listWorkflows } from "@/features/workflows/workflow-api";
import type { ImportWorkflowResult, WorkflowSummary } from "@/features/workflows/workflow-types";
import { ApiClientError } from "@/lib/api-errors";

const PAGE_SIZE = 20;

export function WorkflowsPage() {
  const { apiClient } = useAuth();
  const navigate = useNavigate();

  const [items, setItems] = useState<WorkflowSummary[]>([]);
  const [total, setTotal] = useState(0);
  const [offset, setOffset] = useState(0);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);
  const [pageFilter, setPageFilter] = useState("");
  const [importOpen, setImportOpen] = useState(false);

  const requestSeqRef = useRef(0);
  const controllerRef = useRef<AbortController | null>(null);

  const loadWorkflows = useCallback(
    async (targetOffset: number) => {
      controllerRef.current?.abort();
      const controller = new AbortController();
      controllerRef.current = controller;
      const seq = ++requestSeqRef.current;

      setLoading(true);
      setError(null);

      try {
        const res = await listWorkflows(apiClient, {
          limit: PAGE_SIZE,
          offset: targetOffset,
          signal: controller.signal,
        });
        if (controller.signal.aborted || seq !== requestSeqRef.current) {
          return;
        }
        setItems(res.items);
        setTotal(res.total);
      } catch (err) {
        if (err instanceof DOMException && err.name === "AbortError") {
          return;
        }
        if (seq !== requestSeqRef.current) {
          return;
        }
        setItems([]);
        setError(err instanceof ApiClientError ? err.message : "Failed to load workflows.");
      } finally {
        if (!controller.signal.aborted && seq === requestSeqRef.current) {
          setLoading(false);
        }
      }
    },
    [apiClient],
  );

  useEffect(() => {
    void loadWorkflows(offset);
    return () => {
      controllerRef.current?.abort();
    };
  }, [loadWorkflows, offset]);

  const filteredItems = useMemo(() => {
    const query = pageFilter.trim().toLowerCase();
    if (!query) {
      return items;
    }
    return items.filter(
      (wf) =>
        wf.workflow_id.toLowerCase().includes(query) ||
        wf.name.toLowerCase().includes(query),
    );
  }, [items, pageFilter]);

  const handleImported = (result: ImportWorkflowResult) => {
    setImportOpen(false);
    void loadWorkflows(0);
    navigate(`/workflows/${encodeURIComponent(result.workflow.workflow_id)}`, {
      state: {
        importNotice: result.created
          ? "Workflow imported and initial revision persisted."
          : "Identical recording already imported — opened existing workflow.",
      },
    });
  };

  return (
    <div className="space-y-6">
      <PageHeader
        title="Workflows"
        description="Deterministic workflows generated from approved MANORAX recorder exports."
        actions={
          <>
            <Button type="button" variant="outline" size="sm" onClick={() => void loadWorkflows(offset)}>
              <RefreshCw className="h-3.5 w-3.5" aria-hidden="true" />
              Refresh
            </Button>
            <Button type="button" size="sm" onClick={() => setImportOpen(true)}>
              <Upload className="h-3.5 w-3.5" aria-hidden="true" />
              Import recording
            </Button>
          </>
        }
      />

      <div className="flex flex-col gap-2 sm:flex-row sm:items-end sm:justify-between">
        <div className="w-full max-w-md space-y-1.5">
          <Label htmlFor="workflow-page-filter">Filter current page</Label>
          <div className="relative">
            <Search
              className="pointer-events-none absolute left-2.5 top-2.5 h-4 w-4 text-muted-foreground"
              aria-hidden="true"
            />
            <Input
              id="workflow-page-filter"
              value={pageFilter}
              onChange={(e) => setPageFilter(e.target.value)}
              placeholder="Filter current page by workflow ID or name..."
              className="pl-8"
            />
          </div>
          <p className="text-[11px] text-muted-foreground">
            Client-side filter applies to the current page only (server-side search is not exposed by /api/v1/workflows).
          </p>
        </div>
        {pageFilter.trim() && !loading && !error ? (
          <p className="text-xs text-muted-foreground">
            Showing {filteredItems.length} matching of {items.length} on this page
          </p>
        ) : null}
      </div>

      {loading ? <LoadingState label="Loading workflows" /> : null}
      {!loading && error ? (
        <ErrorState message={error} onRetry={() => void loadWorkflows(offset)} />
      ) : null}
      {!loading && !error && total === 0 ? (
        <EmptyState
          title="No persisted workflows"
          description="Import a stopped Chrome MV3 recorder export JSON to generate and persist your first workflow."
          action={
            <Button type="button" size="sm" onClick={() => setImportOpen(true)}>
              <Upload className="h-3.5 w-3.5" aria-hidden="true" />
              Import recording
            </Button>
          }
        />
      ) : null}
      {!loading && !error && total > 0 && filteredItems.length === 0 ? (
        <EmptyState
          title="No workflows match the current-page filter"
          description="Clear the filter or navigate to another page."
          action={
            <Button type="button" variant="outline" size="sm" onClick={() => setPageFilter("")}>
              Clear filter
            </Button>
          }
        />
      ) : null}
      {!loading && !error && filteredItems.length > 0 ? (
        <div className="space-y-4">
          <WorkflowTable workflows={filteredItems} />
          <Pagination
            total={total}
            limit={PAGE_SIZE}
            offset={offset}
            onPageChange={(nextOffset) => {
              setPageFilter("");
              setOffset(nextOffset);
            }}
          />
        </div>
      ) : null}

      <WorkflowImportDialog
        open={importOpen}
        onClose={() => setImportOpen(false)}
        onImported={handleImported}
        onRefreshWorkflows={() => void loadWorkflows(offset)}
      />
    </div>
  );
}
