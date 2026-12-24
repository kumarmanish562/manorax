import { Badge } from "@/components/ui/badge";
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from "@/components/ui/card";
import type { WorkflowStepSummary } from "@/features/workflows/workflow-types";

export function WorkflowStepViewer({ steps }: { steps: WorkflowStepSummary[] }) {
  if (steps.length === 0) {
    return (
      <Card>
        <CardContent className="py-8 text-center text-sm text-muted-foreground">
          No persisted workflow steps are available.
        </CardContent>
      </Card>
    );
  }

  return (
    <Card>
      <CardHeader>
        <CardTitle>Structured Workflow Steps</CardTitle>
        <CardDescription>
          Read-only deterministic action sequence in persisted order ({steps.length} steps).
        </CardDescription>
      </CardHeader>
      <CardContent>
        <ol className="space-y-3">
          {steps.map((step, index) => (
            <li
              key={step.id}
              className="rounded-lg border border-border bg-background/60 p-4"
            >
              <div className="flex flex-wrap items-center justify-between gap-2">
                <div className="flex items-center gap-2.5">
                  <span className="inline-flex h-6 w-6 items-center justify-center rounded-md bg-primary/15 font-mono text-xs font-semibold text-primary">
                    {String(index + 1).padStart(2, "0")}
                  </span>
                  <span className="font-mono text-sm font-semibold text-foreground">{step.action}</span>
                  <Badge variant="neutral" className="font-mono">
                    {step.id}
                  </Badge>
                </div>
                <span className="font-mono text-[11px] text-muted-foreground">
                  Source events: {step.source_event_ids.join(", ") || "none"}
                </span>
              </div>

              <dl className="mt-3 grid gap-2 text-xs sm:grid-cols-2">
                {step.url ? (
                  <div className="sm:col-span-2">
                    <dt className="text-muted-foreground">Approved URL</dt>
                    <dd className="mt-0.5 break-all font-mono text-foreground">{step.url}</dd>
                  </div>
                ) : null}
                {step.locator ? (
                  <div>
                    <dt className="text-muted-foreground">Target locator</dt>
                    <dd className="mt-0.5 font-mono text-foreground">{step.locator}</dd>
                  </div>
                ) : null}
                {step.value ? (
                  <div>
                    <dt className="text-muted-foreground">Recorded value</dt>
                    <dd className="mt-0.5 font-mono text-foreground">{step.value}</dd>
                  </div>
                ) : null}
                {step.artifact_id ? (
                  <div>
                    <dt className="text-muted-foreground">Expected artifact ID</dt>
                    <dd className="mt-0.5 font-mono text-foreground">{step.artifact_id}</dd>
                  </div>
                ) : null}
              </dl>
            </li>
          ))}
        </ol>
      </CardContent>
    </Card>
  );
}
