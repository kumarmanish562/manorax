import { AlertTriangle, Wrench } from "lucide-react";
import { Alert } from "@/components/ui/alert";
import { Badge } from "@/components/ui/badge";
import { Button } from "@/components/ui/button";
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from "@/components/ui/card";
import type { RunDetailResponse } from "@/features/executions/execution-types";

export function FailureDetails({
  run,
  isGenerating,
  generateError,
  onGenerateRepair,
}: {
  run: RunDetailResponse;
  isGenerating: boolean;
  generateError: string | null;
  onGenerateRepair: () => void;
}) {
  if (run.status !== "FAILED" && run.status !== "OUTCOME_UNKNOWN" && !run.failure_code) {
    return null;
  }

  return (
    <Card className="border-destructive/40">
      <CardHeader>
        <div className="flex flex-wrap items-center justify-between gap-2">
          <div>
            <CardTitle className="flex items-center gap-2 text-base">
              <AlertTriangle className="h-4 w-4 text-destructive" aria-hidden="true" />
              Failure &amp; Self-Healing Eligibility
            </CardTitle>
            <CardDescription>
              Authoritative backend failure classification and repair eligibility predicate.
            </CardDescription>
          </div>
          <Badge variant={run.repair_eligible ? "warning" : "destructive"}>
            {run.repair_eligible ? "Repair eligible" : "Not repair eligible"}
          </Badge>
        </div>
      </CardHeader>
      <CardContent className="space-y-4 text-xs">
        <dl className="grid gap-3 sm:grid-cols-3">
          <div>
            <dt className="text-muted-foreground">Failure classification</dt>
            <dd className="mt-0.5 font-mono text-foreground">{run.failure_code ?? "UNCLASSIFIED"}</dd>
          </div>
          <div>
            <dt className="text-muted-foreground">Failed step</dt>
            <dd className="mt-0.5 font-mono text-foreground">{run.failed_step_id ?? "None"}</dd>
          </div>
          <div>
            <dt className="text-muted-foreground">Run outcome</dt>
            <dd className="mt-0.5 font-mono text-foreground">{run.status}</dd>
          </div>
        </dl>

        {!run.repair_eligible && run.repair_ineligibility_reason ? (
          <Alert variant="warning">{run.repair_ineligibility_reason}</Alert>
        ) : null}

        {generateError ? <Alert variant="destructive">{generateError}</Alert> : null}

        {run.repair_eligible ? (
          <div className="flex flex-wrap items-center justify-between gap-3 rounded-md border border-border bg-background/60 p-3">
            <p className="text-muted-foreground">
              Requesting a repair proposal discovers and scores deterministic candidates only. It does not approve or
              execute a repair.
            </p>
            <Button type="button" size="sm" disabled={isGenerating} onClick={onGenerateRepair}>
              <Wrench className="h-3.5 w-3.5" aria-hidden="true" />
              {isGenerating ? "Generating..." : "Generate repair proposal"}
            </Button>
          </div>
        ) : null}
      </CardContent>
    </Card>
  );
}
