import { Badge } from "@/components/ui/badge";
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from "@/components/ui/card";
import type { StepSummary } from "@/features/executions/execution-types";

function stepVariant(status: string): "success" | "destructive" | "warning" | "neutral" {
  if (status === "COMPLETED" || status === "ACTIONS_COMPLETED") return "success";
  if (status === "FAILED") return "destructive";
  if (status === "SKIPPED" || status === "BLOCKED") return "warning";
  return "neutral";
}

export function RunTimeline({ steps }: { steps: StepSummary[] }) {
  return (
    <Card>
      <CardHeader>
        <CardTitle>Execution Timeline</CardTitle>
        <CardDescription>
          Persisted step outcomes in execution order ({steps.length} recorded steps).
        </CardDescription>
      </CardHeader>
      <CardContent>
        {steps.length === 0 ? (
          <p className="text-sm text-muted-foreground">No step execution records were returned for this run.</p>
        ) : (
          <ol className="space-y-3">
            {steps.map((step, index) => (
              <li key={step.step_id} className="rounded-lg border border-border bg-background/60 p-4 text-xs">
                <div className="flex flex-wrap items-center justify-between gap-2">
                  <div className="flex items-center gap-2">
                    <span className="inline-flex h-6 w-6 items-center justify-center rounded-md bg-primary/15 font-mono font-semibold text-primary">
                      {String(index + 1).padStart(2, "0")}
                    </span>
                    <span className="font-mono text-sm font-semibold text-foreground">{step.action}</span>
                    <Badge variant="neutral" className="font-mono">
                      {step.step_id}
                    </Badge>
                  </div>
                  <div className="flex items-center gap-2">
                    <Badge variant="neutral" className="font-mono">
                      {step.dispatch_state}
                    </Badge>
                    <Badge variant={stepVariant(step.status)}>{step.status}</Badge>
                  </div>
                </div>

                <dl className="mt-3 grid gap-2 sm:grid-cols-2">
                  {step.locator ? (
                    <div>
                      <dt className="text-muted-foreground">Locator</dt>
                      <dd className="mt-0.5 font-mono text-foreground">{step.locator}</dd>
                    </div>
                  ) : null}
                  {step.failure_code ? (
                    <div>
                      <dt className="text-muted-foreground">Failure code</dt>
                      <dd className="mt-0.5 font-mono text-destructive">{step.failure_code}</dd>
                    </div>
                  ) : null}
                  {step.reason ? (
                    <div className="sm:col-span-2">
                      <dt className="text-muted-foreground">Detail</dt>
                      <dd className="mt-0.5 text-foreground">{step.reason}</dd>
                    </div>
                  ) : null}
                </dl>
              </li>
            ))}
          </ol>
        )}
      </CardContent>
    </Card>
  );
}
