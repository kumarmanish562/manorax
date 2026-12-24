import { useEffect, useId, useRef, useState } from "react";
import { AlertTriangle, Play, X } from "lucide-react";
import { Alert } from "@/components/ui/alert";
import { Badge } from "@/components/ui/badge";
import { Button } from "@/components/ui/button";
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from "@/components/ui/card";
import { useAuth } from "@/features/auth/AuthProvider";
import { requestWorkflowExecution } from "@/features/executions/execution-api";
import type { ExecutionJobResponse } from "@/features/executions/execution-types";
import type { WorkflowDetailResponse } from "@/features/workflows/workflow-types";
import { ApiClientError } from "@/lib/api-errors";

export function RunExecutionDialog({
  open,
  workflow,
  onClose,
  onDispatched,
}: {
  open: boolean;
  workflow: WorkflowDetailResponse;
  onClose: () => void;
  onDispatched: (job: ExecutionJobResponse) => void;
}) {
  const { apiClient } = useAuth();
  const titleId = useId();
  const closeRef = useRef<HTMLButtonElement | null>(null);
  const previousFocusRef = useRef<HTMLElement | null>(null);
  const submitLockRef = useRef(false);

  const [isSubmitting, setIsSubmitting] = useState(false);
  const [errorMessage, setErrorMessage] = useState<string | null>(null);
  const [uncertainOutcome, setUncertainOutcome] = useState(false);

  useEffect(() => {
    if (!open) {
      return;
    }
    setErrorMessage(null);
    setUncertainOutcome(false);
    previousFocusRef.current = document.activeElement instanceof HTMLElement ? document.activeElement : null;
    closeRef.current?.focus();

    const handleKey = (e: KeyboardEvent) => {
      if (e.key === "Escape" && !submitLockRef.current) {
        onClose();
      }
    };
    window.addEventListener("keydown", handleKey);
    return () => {
      window.removeEventListener("keydown", handleKey);
      previousFocusRef.current?.focus();
    };
  }, [open, onClose]);

  if (!open) {
    return null;
  }

  const handleConfirm = async () => {
    if (submitLockRef.current) {
      return;
    }
    submitLockRef.current = true;
    setIsSubmitting(true);
    setErrorMessage(null);
    setUncertainOutcome(false);

    try {
      const job = await requestWorkflowExecution(apiClient, workflow.workflow_id, workflow.active_revision_id);
      onDispatched(job);
    } catch (err) {
      if (err instanceof ApiClientError) {
        if (err.status === 0 || err.status === 502 || err.status === 504) {
          setUncertainOutcome(true);
          setErrorMessage(
            "Execution dispatch lost connection before receiving confirmation and may have been queued on the backend. Inspect Execution Runs before retrying.",
          );
        } else {
          setErrorMessage(err.message);
        }
      } else {
        setErrorMessage("Failed to dispatch workflow execution.");
      }
    } finally {
      submitLockRef.current = false;
      setIsSubmitting(false);
    }
  };

  return (
    <div
      className="fixed inset-0 z-50 flex items-center justify-center bg-black/70 p-4"
      role="dialog"
      aria-modal="true"
      aria-labelledby={titleId}
    >
      <Card className="w-full max-w-lg shadow-xl">
        <CardHeader className="flex flex-row items-start justify-between gap-4 border-b border-border pb-4">
          <div>
            <CardTitle id={titleId}>Confirm Workflow Execution</CardTitle>
            <CardDescription className="mt-1">
              MANORAX will launch a deterministic Playwright browser run against the approved origin.
            </CardDescription>
          </div>
          <Button
            ref={closeRef}
            type="button"
            variant="ghost"
            size="icon"
            disabled={isSubmitting}
            onClick={onClose}
            aria-label="Close execution confirmation"
          >
            <X className="h-4 w-4" aria-hidden="true" />
          </Button>
        </CardHeader>

        <CardContent className="space-y-4 pt-4 text-xs">
          <dl className="grid grid-cols-2 gap-3 rounded-md border border-border bg-background/60 p-3">
            <div>
              <dt className="text-muted-foreground">Workflow ID</dt>
              <dd className="mt-0.5 font-mono text-foreground">{workflow.workflow_id}</dd>
            </div>
            <div>
              <dt className="text-muted-foreground">Active Revision</dt>
              <dd className="mt-0.5 font-mono text-foreground">
                {workflow.active_revision_id ?? "None"}
                {workflow.active_version !== null ? ` (v${workflow.active_version})` : ""}
              </dd>
            </div>
            <div>
              <dt className="text-muted-foreground">Revision Lifecycle</dt>
              <dd className="mt-1">
                <Badge variant="default">{workflow.active_lifecycle_status ?? "UNKNOWN"}</Badge>
              </dd>
            </div>
            <div>
              <dt className="text-muted-foreground">Approved Origin</dt>
              <dd className="mt-0.5 truncate font-mono text-foreground">
                {workflow.allowed_origins.join(", ")}
              </dd>
            </div>
          </dl>

          <p className="text-muted-foreground">
            Cancelling this dialog aborts submission only; once accepted (HTTP 202), an execution job cannot be cancelled
            from the UI.
          </p>

          {errorMessage ? (
            <Alert variant={uncertainOutcome ? "warning" : "destructive"} className="flex items-start gap-2">
              <AlertTriangle className="mt-0.5 h-4 w-4 shrink-0" aria-hidden="true" />
              <span>{errorMessage}</span>
            </Alert>
          ) : null}

          <div className="flex items-center justify-end gap-2 border-t border-border pt-3">
            <Button type="button" variant="outline" disabled={isSubmitting} onClick={onClose}>
              Cancel
            </Button>
            <Button
              type="button"
              disabled={isSubmitting || !workflow.active_revision_id}
              onClick={handleConfirm}
            >
              <Play className="h-3.5 w-3.5" aria-hidden="true" />
              {isSubmitting ? "Dispatching..." : "Confirm execution"}
            </Button>
          </div>
        </CardContent>
      </Card>
    </div>
  );
}
