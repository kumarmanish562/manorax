import { Link } from "react-router-dom";
import { ArrowRight, Upload } from "lucide-react";
import { EmptyState, ErrorState, LoadingState } from "@/components/common/StatePanels";
import { Badge } from "@/components/ui/badge";
import { Button } from "@/components/ui/button";
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from "@/components/ui/card";
import type { WorkflowSummary } from "@/features/workflows/workflow-types";

export function RecentWorkflows({
  workflows,
  loading,
  error,
  onRetry,
  onOpenImport,
}: {
  workflows: WorkflowSummary[];
  loading: boolean;
  error: string | null;
  onRetry: () => void;
  onOpenImport: () => void;
}) {
  return (
    <Card>
      <CardHeader className="flex flex-row items-center justify-between gap-2">
        <div>
          <CardTitle>Recent Workflows</CardTitle>
          <CardDescription>Latest persisted workflows in the local SQLite store.</CardDescription>
        </div>
        <Link
          to="/workflows"
          className="inline-flex items-center gap-1 text-xs font-medium text-primary hover:underline"
        >
          View all
          <ArrowRight className="h-3.5 w-3.5" aria-hidden="true" />
        </Link>
      </CardHeader>
      <CardContent>
        {loading ? <LoadingState label="Loading recent workflows" /> : null}
        {!loading && error ? <ErrorState message={error} onRetry={onRetry} /> : null}
        {!loading && !error && workflows.length === 0 ? (
          <EmptyState
            title="No workflows imported yet"
            description="Import a stopped MANORAX Chrome MV3 recorder export JSON to create your first deterministic workflow."
            action={
              <Button type="button" size="sm" onClick={onOpenImport}>
                <Upload className="h-3.5 w-3.5" aria-hidden="true" />
                Import recording
              </Button>
            }
          />
        ) : null}
        {!loading && !error && workflows.length > 0 ? (
          <ul className="divide-y divide-border">
            {workflows.map((wf) => (
              <li key={wf.workflow_id} className="flex flex-col gap-2 py-3 first:pt-0 last:pb-0 sm:flex-row sm:items-center sm:justify-between">
                <div className="min-w-0">
                  <Link
                    to={`/workflows/${encodeURIComponent(wf.workflow_id)}`}
                    className="block truncate text-sm font-medium text-foreground hover:text-primary hover:underline"
                  >
                    {wf.name}
                  </Link>
                  <p className="mt-0.5 truncate font-mono text-xs text-muted-foreground">
                    {wf.workflow_id}
                    {wf.active_version !== null ? ` · v${wf.active_version}` : ""}
                  </p>
                </div>
                <div className="flex shrink-0 items-center gap-2">
                  {wf.active_lifecycle_status ? (
                    <Badge variant="default">{wf.active_lifecycle_status}</Badge>
                  ) : null}
                  <Link
                    to={`/workflows/${encodeURIComponent(wf.workflow_id)}`}
                    className="text-xs font-medium text-primary hover:underline"
                  >
                    Inspect
                  </Link>
                </div>
              </li>
            ))}
          </ul>
        ) : null}
      </CardContent>
    </Card>
  );
}
