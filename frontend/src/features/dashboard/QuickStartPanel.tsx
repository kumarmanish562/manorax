import { Activity, FileJson, ShieldCheck } from "lucide-react";
import { EmptyState, ErrorState, LoadingState } from "@/components/common/StatePanels";
import { Badge } from "@/components/ui/badge";
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from "@/components/ui/card";
import type { AuditEventItem } from "@/features/workflows/workflow-types";

export function QuickStartPanel({
  auditEvents,
  auditLoading,
  auditError,
  onRetryAudit,
}: {
  auditEvents: AuditEventItem[];
  auditLoading: boolean;
  auditError: string | null;
  onRetryAudit: () => void;
}) {
  return (
    <div className="space-y-4">
      <Card>
        <CardHeader>
          <CardTitle>Quick Start</CardTitle>
          <CardDescription>Deterministic local automation onboarding</CardDescription>
        </CardHeader>
        <CardContent>
          <ol className="space-y-3 text-xs text-muted-foreground">
            <li className="flex items-start gap-2.5">
              <FileJson className="mt-0.5 h-4 w-4 shrink-0 text-primary" aria-hidden="true" />
              <span>
                <strong className="text-foreground">1. Export a recording:</strong> Stop a session in the MANORAX Chrome
                MV3 extension and save the <code className="font-mono text-foreground">.json</code> export.
              </span>
            </li>
            <li className="flex items-start gap-2.5">
              <Activity className="mt-0.5 h-4 w-4 shrink-0 text-primary" aria-hidden="true" />
              <span>
                <strong className="text-foreground">2. Import &amp; inspect:</strong> Import the JSON to deterministically
                generate and persist a versioned workflow without running browser actions.
              </span>
            </li>
            <li className="flex items-start gap-2.5">
              <ShieldCheck className="mt-0.5 h-4 w-4 shrink-0 text-primary" aria-hidden="true" />
              <span>
                <strong className="text-foreground">3. Execute &amp; heal (BUILD-010/011):</strong> Run, repair approval,
                and independent verification controls will connect to these persisted workflows next.
              </span>
            </li>
          </ol>
        </CardContent>
      </Card>

      <Card>
        <CardHeader>
          <CardTitle>Recent Activity</CardTitle>
          <CardDescription>Append-only audit events from /api/v1/audit</CardDescription>
        </CardHeader>
        <CardContent>
          {auditLoading ? <LoadingState label="Loading recent audit activity" /> : null}
          {!auditLoading && auditError ? <ErrorState message={auditError} onRetry={onRetryAudit} /> : null}
          {!auditLoading && !auditError && auditEvents.length === 0 ? (
            <EmptyState
              title="No audit activity yet"
              description="Import a recording to record your first workflow audit event."
            />
          ) : null}
          {!auditLoading && !auditError && auditEvents.length > 0 ? (
            <ul className="space-y-2.5 text-xs">
              {auditEvents.map((evt) => (
                <li key={evt.event_id} className="flex items-start justify-between gap-2 border-b border-border pb-2 last:border-0 last:pb-0">
                  <div className="min-w-0">
                    <Badge variant="neutral" className="font-mono text-[11px]">
                      {evt.event_type}
                    </Badge>
                    {evt.workflow_id ? (
                      <p className="mt-1 truncate font-mono text-muted-foreground">{evt.workflow_id}</p>
                    ) : null}
                  </div>
                  <span className="shrink-0 font-mono text-[11px] text-muted-foreground">
                    {evt.created_at.slice(0, 19).replace("T", " ")}
                  </span>
                </li>
              ))}
            </ul>
          ) : null}
        </CardContent>
      </Card>
    </div>
  );
}
