import { Pagination } from "@/components/common/Pagination";
import { EmptyState, ErrorState, LoadingState } from "@/components/common/StatePanels";
import { Badge } from "@/components/ui/badge";
import { Button } from "@/components/ui/button";
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from "@/components/ui/card";
import type { RevisionSummary } from "@/features/workflows/workflow-types";

export function RevisionHistory({
  revisions,
  total,
  limit,
  offset,
  activeRevisionId,
  selectedRevisionId,
  loading,
  error,
  onRetry,
  onPageChange,
  onSelectRevision,
  onPromoteRevision,
  onRollbackRevision,
}: {
  revisions: RevisionSummary[];
  total: number;
  limit: number;
  offset: number;
  activeRevisionId: string | null;
  selectedRevisionId: string | null;
  loading: boolean;
  error: string | null;
  onRetry: () => void;
  onPageChange: (nextOffset: number) => void;
  onSelectRevision: (revisionId: string) => void;
  onPromoteRevision?: (revisionId: string) => void;
  onRollbackRevision?: (revisionId: string) => void;
}) {
  if (loading) {
    return <LoadingState label="Loading revision history" />;
  }
  if (error) {
    return <ErrorState message={error} onRetry={onRetry} />;
  }
  if (revisions.length === 0) {
    return (
      <EmptyState
        title="No revisions recorded"
        description="No persisted revisions were returned for this workflow."
      />
    );
  }

  return (
    <Card>
      <CardHeader>
        <CardTitle>Revision History</CardTitle>
        <CardDescription>
          Immutable persisted revisions. ACTIVE indicates the current pointer and does not imply VERIFIED.
        </CardDescription>
      </CardHeader>
      <CardContent className="space-y-4">
        <ul className="divide-y divide-border">
          {revisions.map((rev) => {
            const isActive = activeRevisionId !== null && rev.revision_id === activeRevisionId;
            const isSelected = selectedRevisionId === rev.revision_id;
            return (
              <li
                key={rev.revision_id}
                className="flex flex-col gap-3 py-3 first:pt-0 last:pb-0 sm:flex-row sm:items-center sm:justify-between"
              >
                <div className="min-w-0 space-y-1">
                  <div className="flex flex-wrap items-center gap-2">
                    <span className="font-mono text-sm font-semibold text-foreground">{rev.revision_id}</span>
                    <Badge variant="neutral">v{rev.version}</Badge>
                    <Badge variant="default">{rev.lifecycle_status}</Badge>
                    {isActive ? <Badge variant="success">Active</Badge> : null}
                  </div>
                  <p className="font-mono text-xs text-muted-foreground">
                    Hash: {rev.workflow_hash.slice(0, 16)}...
                    {rev.parent_revision_id ? ` · Parent: ${rev.parent_revision_id}` : ""}
                    {rev.repair_proposal_id ? ` · Repair: ${rev.repair_proposal_id}` : ""}
                  </p>
                  <p className="font-mono text-[11px] text-muted-foreground">Created: {rev.created_at}</p>
                </div>
                <div className="flex flex-wrap items-center gap-2">
                  {onPromoteRevision && !isActive && rev.repair_proposal_id ? (
                    <Button
                      type="button"
                      variant="outline"
                      size="sm"
                      onClick={() => onPromoteRevision(rev.revision_id)}
                    >
                      Promote candidate
                    </Button>
                  ) : null}
                  {onRollbackRevision && !isActive ? (
                    <Button
                      type="button"
                      variant="outline"
                      size="sm"
                      onClick={() => onRollbackRevision(rev.revision_id)}
                    >
                      Roll back to this
                    </Button>
                  ) : null}
                  <Button
                    type="button"
                    variant={isSelected ? "default" : "outline"}
                    size="sm"
                    onClick={() => onSelectRevision(rev.revision_id)}
                  >
                    {isSelected ? "Inspecting" : "Inspect revision"}
                  </Button>
                </div>
              </li>
            );
          })}
        </ul>
        <Pagination total={total} limit={limit} offset={offset} onPageChange={onPageChange} />
      </CardContent>
    </Card>
  );
}
