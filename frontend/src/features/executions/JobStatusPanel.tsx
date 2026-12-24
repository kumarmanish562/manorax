import { Link } from "react-router-dom";
import { AlertTriangle, ArrowRight, CheckCircle2, Clock, Loader2 } from "lucide-react";
import { Alert } from "@/components/ui/alert";
import { Badge } from "@/components/ui/badge";
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from "@/components/ui/card";
import type { JobStatusResponse } from "@/features/executions/execution-types";

function jobStatusVariant(status: string): "success" | "warning" | "destructive" | "default" {
  if (status === "COMPLETED") return "success";
  if (status === "FAILED") return "destructive";
  if (status === "OUTCOME_UNKNOWN" || status === "QUEUED" || status === "RUNNING") return "warning";
  return "default";
}

export function JobStatusPanel({
  acceptedJobId,
  job,
  isPolling,
  monitoringUnavailable,
  errorMessage,
}: {
  acceptedJobId: string;
  job: JobStatusResponse | null;
  isPolling: boolean;
  monitoringUnavailable: boolean;
  errorMessage: string | null;
}) {
  const status = job?.status ?? "QUEUED";

  return (
    <Card>
      <CardHeader>
        <div className="flex flex-wrap items-center justify-between gap-2">
          <div>
            <CardTitle className="flex items-center gap-2 text-base">
              {isPolling ? <Loader2 className="h-4 w-4 animate-spin text-primary" aria-hidden="true" /> : null}
              {status === "COMPLETED" ? <CheckCircle2 className="h-4 w-4 text-success" aria-hidden="true" /> : null}
              {status === "FAILED" || status === "OUTCOME_UNKNOWN" ? (
                <AlertTriangle className="h-4 w-4 text-warning" aria-hidden="true" />
              ) : null}
              {!isPolling && status === "QUEUED" ? <Clock className="h-4 w-4 text-muted-foreground" aria-hidden="true" /> : null}
              Execution Job {acceptedJobId}
            </CardTitle>
            <CardDescription>
              Job completion reflects worker lifecycle only; independent verification requires BUILD-011.
            </CardDescription>
          </div>
          <Badge variant={jobStatusVariant(status)}>{status}</Badge>
        </div>
      </CardHeader>
      <CardContent className="space-y-3 text-xs">
        <dl className="grid gap-3 sm:grid-cols-2 lg:grid-cols-4">
          <div>
            <dt className="text-muted-foreground">Job ID</dt>
            <dd className="mt-0.5 font-mono text-foreground">{job?.job_id ?? acceptedJobId}</dd>
          </div>
          <div>
            <dt className="text-muted-foreground">Revision</dt>
            <dd className="mt-0.5 font-mono text-foreground">{job?.revision_id ?? "Pending..."}</dd>
          </div>
          <div>
            <dt className="text-muted-foreground">Run ID</dt>
            <dd className="mt-0.5 font-mono text-foreground">{job?.run_id ?? "Pending creation"}</dd>
          </div>
          <div>
            <dt className="text-muted-foreground">Error code</dt>
            <dd className="mt-0.5 font-mono text-foreground">{job?.error_code ?? "None"}</dd>
          </div>
        </dl>

        {errorMessage ? (
          <Alert variant={monitoringUnavailable ? "warning" : "destructive"}>{errorMessage}</Alert>
        ) : null}

        {job?.run_id ? (
          <div className="pt-1">
            <Link
              to={`/runs/${encodeURIComponent(job.run_id)}`}
              className="inline-flex items-center gap-1 font-medium text-primary hover:underline"
            >
              Inspect execution run ({job.run_id})
              <ArrowRight className="h-3.5 w-3.5" aria-hidden="true" />
            </Link>
          </div>
        ) : null}
      </CardContent>
    </Card>
  );
}
