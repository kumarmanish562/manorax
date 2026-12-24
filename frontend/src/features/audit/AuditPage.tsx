import { useCallback, useEffect, useRef, useState } from "react";
import { RefreshCw } from "lucide-react";
import { Pagination } from "@/components/common/Pagination";
import { EmptyState, ErrorState, LoadingState, PageHeader } from "@/components/common/StatePanels";
import { Badge } from "@/components/ui/badge";
import { Button } from "@/components/ui/button";
import { Input } from "@/components/ui/input";
import { Label } from "@/components/ui/label";
import { useAuth } from "@/features/auth/AuthProvider";
import { listAuditHistory } from "@/features/audit/audit-api";
import type { AuditEventItem } from "@/features/workflows/workflow-types";
import { ApiClientError } from "@/lib/api-errors";

const PAGE_SIZE = 20;

export function AuditPage() {
  const { apiClient } = useAuth();
  const [events, setEvents] = useState<AuditEventItem[]>([]);
  const [total, setTotal] = useState(0);
  const [offset, setOffset] = useState(0);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);

  const [workflowFilter, setWorkflowFilter] = useState("");
  const [runFilter, setRunFilter] = useState("");
  const [eventTypeFilter, setEventTypeFilter] = useState("");
  const [applied, setApplied] = useState({ workflowId: "", runId: "", eventType: "" });
  const [expandedId, setExpandedId] = useState<number | null>(null);

  const reqSeqRef = useRef(0);
  const controllerRef = useRef<AbortController | null>(null);

  const loadAudit = useCallback(
    async (targetOffset: number, filters: typeof applied) => {
      controllerRef.current?.abort();
      const controller = new AbortController();
      controllerRef.current = controller;
      const seq = ++reqSeqRef.current;

      setLoading(true);
      setError(null);
      try {
        const res = await listAuditHistory(apiClient, {
          workflowId: filters.workflowId || undefined,
          runId: filters.runId || undefined,
          eventType: filters.eventType || undefined,
          limit: PAGE_SIZE,
          offset: targetOffset,
          signal: controller.signal,
        });
        if (controller.signal.aborted || seq !== reqSeqRef.current) return;
        setEvents(res.items);
        setTotal(res.total);
      } catch (err) {
        if (err instanceof DOMException && err.name === "AbortError") return;
        if (seq !== reqSeqRef.current) return;
        setEvents([]);
        setError(err instanceof ApiClientError ? err.message : "Failed to load audit history.");
      } finally {
        if (!controller.signal.aborted && seq === reqSeqRef.current) {
          setLoading(false);
        }
      }
    },
    [apiClient],
  );

  useEffect(() => {
    void loadAudit(offset, applied);
    return () => {
      controllerRef.current?.abort();
    };
  }, [loadAudit, offset, applied]);

  return (
    <div className="space-y-6">
      <PageHeader
        title="Audit History"
        description="Append-only sanitized lifecycle audit log from /api/v1/audit."
        actions={
          <Button type="button" variant="outline" size="sm" onClick={() => void loadAudit(offset, applied)}>
            <RefreshCw className="h-3.5 w-3.5" aria-hidden="true" />
            Refresh
          </Button>
        }
      />

      <form
        className="grid gap-3 rounded-lg border border-border bg-card p-4 sm:grid-cols-4 sm:items-end"
        onSubmit={(e) => {
          e.preventDefault();
          setOffset(0);
          setApplied({
            workflowId: workflowFilter.trim(),
            runId: runFilter.trim(),
            eventType: eventTypeFilter.trim().toUpperCase(),
          });
        }}
      >
        <div className="space-y-1.5">
          <Label htmlFor="audit-workflow-filter">Workflow ID</Label>
          <Input
            id="audit-workflow-filter"
            value={workflowFilter}
            onChange={(e) => setWorkflowFilter(e.target.value)}
            placeholder="w01-report-download"
          />
        </div>
        <div className="space-y-1.5">
          <Label htmlFor="audit-run-filter">Run ID</Label>
          <Input
            id="audit-run-filter"
            value={runFilter}
            onChange={(e) => setRunFilter(e.target.value)}
            placeholder="run-..."
          />
        </div>
        <div className="space-y-1.5">
          <Label htmlFor="audit-type-filter">Event Type</Label>
          <Input
            id="audit-type-filter"
            value={eventTypeFilter}
            onChange={(e) => setEventTypeFilter(e.target.value)}
            placeholder="REVISION_PROMOTED"
          />
        </div>
        <div className="flex gap-2">
          <Button type="submit" variant="outline" size="sm">
            Apply filters
          </Button>
          {applied.workflowId || applied.runId || applied.eventType ? (
            <Button
              type="button"
              variant="ghost"
              size="sm"
              onClick={() => {
                setWorkflowFilter("");
                setRunFilter("");
                setEventTypeFilter("");
                setApplied({ workflowId: "", runId: "", eventType: "" });
                setOffset(0);
              }}
            >
              Clear
            </Button>
          ) : null}
        </div>
      </form>

      {loading ? <LoadingState label="Loading audit history" /> : null}
      {!loading && error ? <ErrorState message={error} onRetry={() => void loadAudit(offset, applied)} /> : null}
      {!loading && !error && events.length === 0 ? (
        <EmptyState
          title="No audit events match"
          description="No persisted audit records were returned for the current filter."
        />
      ) : null}
      {!loading && !error && events.length > 0 ? (
        <div className="space-y-4">
          <div className="divide-y divide-border rounded-lg border border-border bg-card">
            {events.map((evt) => {
              const isExpanded = expandedId === evt.event_id;
              return (
                <div key={evt.event_id} className="p-4 text-xs">
                  <div className="flex flex-wrap items-center justify-between gap-2">
                    <div className="flex flex-wrap items-center gap-2">
                      <span className="font-mono text-muted-foreground">#{evt.event_id}</span>
                      <Badge variant="default" className="font-mono">
                        {evt.event_type}
                      </Badge>
                      {evt.workflow_id ? <span className="font-mono text-foreground">{evt.workflow_id}</span> : null}
                      {evt.revision_id ? <span className="font-mono text-muted-foreground">{evt.revision_id}</span> : null}
                      {evt.run_id ? <span className="font-mono text-muted-foreground">run: {evt.run_id}</span> : null}
                    </div>
                    <div className="flex items-center gap-3">
                      <span className="font-mono text-muted-foreground">{evt.created_at}</span>
                      <Button
                        type="button"
                        variant="ghost"
                        size="sm"
                        onClick={() => setExpandedId(isExpanded ? null : evt.event_id)}
                      >
                        {isExpanded ? "Hide detail" : "Inspect detail"}
                      </Button>
                    </div>
                  </div>
                  {isExpanded ? (
                    <pre className="mt-3 overflow-x-auto rounded-md border border-border bg-background/70 p-3 font-mono text-[11px] text-foreground">
                      {JSON.stringify(evt.detail, null, 2)}
                    </pre>
                  ) : null}
                </div>
              );
            })}
          </div>
          <Pagination total={total} limit={PAGE_SIZE} offset={offset} onPageChange={setOffset} />
        </div>
      ) : null}
    </div>
  );
}
