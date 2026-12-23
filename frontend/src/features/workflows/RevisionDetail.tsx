import { OutcomeSpecification } from "@/features/workflows/OutcomeSpecification";
import { WorkflowStepViewer } from "@/features/workflows/WorkflowStepViewer";
import type { RevisionDetailResponse } from "@/features/workflows/workflow-types";
import { ErrorState, LoadingState } from "@/components/common/StatePanels";
import { Badge } from "@/components/ui/badge";
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from "@/components/ui/card";

export function RevisionDetail({
  revision,
  activeRevisionId,
  loading,
  error,
  onRetry,
}: {
  revision: RevisionDetailResponse | null;
  activeRevisionId: string | null;
  loading: boolean;
  error: string | null;
  onRetry: () => void;
}) {
  if (loading) {
    return <LoadingState label="Loading revision detail" />;
  }
  if (error) {
    return <ErrorState message={error} onRetry={onRetry} />;
  }
  if (!revision) {
    return null;
  }

  const isActive = activeRevisionId !== null && revision.revision_id === activeRevisionId;

  return (
    <div className="space-y-4">
      <Card>
        <CardHeader>
          <div className="flex flex-wrap items-center justify-between gap-2">
            <div>
              <CardTitle className="font-mono text-base">{revision.revision_id}</CardTitle>
              <CardDescription>
                Immutable revision v{revision.version} · Lifecycle state does not imply verification or execution authorization
              </CardDescription>
            </div>
            <div className="flex items-center gap-2">
              {isActive ? <Badge variant="success">Active revision</Badge> : null}
              <Badge variant="default">{revision.lifecycle_status}</Badge>
            </div>
          </div>
        </CardHeader>
        <CardContent>
          <dl className="grid gap-3 text-xs sm:grid-cols-2 lg:grid-cols-3">
            <div>
              <dt className="text-muted-foreground">Workflow hash (SHA-256)</dt>
              <dd className="mt-0.5 break-all font-mono text-foreground">{revision.workflow_hash}</dd>
            </div>
            <div>
              <dt className="text-muted-foreground">Parent revision</dt>
              <dd className="mt-0.5 font-mono text-foreground">{revision.parent_revision_id ?? "None (initial)"}</dd>
            </div>
            <div>
              <dt className="text-muted-foreground">Repair proposal</dt>
              <dd className="mt-0.5 font-mono text-foreground">{revision.repair_proposal_id ?? "None"}</dd>
            </div>
            <div>
              <dt className="text-muted-foreground">Source session</dt>
              <dd className="mt-0.5 font-mono text-foreground">{revision.source_session_id}</dd>
            </div>
            <div>
              <dt className="text-muted-foreground">Allowed origins</dt>
              <dd className="mt-0.5 font-mono text-foreground">{revision.allowed_origins.join(", ")}</dd>
            </div>
            <div>
              <dt className="text-muted-foreground">Created</dt>
              <dd className="mt-0.5 font-mono text-foreground">{revision.created_at}</dd>
            </div>
          </dl>
        </CardContent>
      </Card>

      <WorkflowStepViewer steps={revision.steps} />
      <OutcomeSpecification verification={revision.verification} />
    </div>
  );
}
