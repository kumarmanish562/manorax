import { useEffect, useId, useRef, useState } from "react";
import { RotateCcw, X } from "lucide-react";
import { Alert } from "@/components/ui/alert";
import { Button } from "@/components/ui/button";
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from "@/components/ui/card";
import { Input } from "@/components/ui/input";
import { Label } from "@/components/ui/label";
import { useAuth } from "@/features/auth/AuthProvider";
import { rollbackWorkflowRevision } from "@/features/revisions/revision-api";
import type { RevisionSummary } from "@/features/workflows/workflow-types";
import { ApiClientError } from "@/lib/api-errors";

export function RollbackDialog({
  open,
  workflowId,
  currentActiveRevisionId,
  targetRevisionId,
  onClose,
  onRolledBack,
}: {
  open: boolean;
  workflowId: string;
  currentActiveRevisionId: string | null;
  targetRevisionId: string;
  onClose: () => void;
  onRolledBack: (rolledBack: RevisionSummary) => void;
}) {
  const { apiClient } = useAuth();
  const titleId = useId();
  const reasonInputId = useId();
  const closeRef = useRef<HTMLButtonElement | null>(null);
  const previousFocusRef = useRef<HTMLElement | null>(null);
  const submitLockRef = useRef(false);

  const [reason, setReason] = useState("Owner rollback to prior revision");
  const [isSubmitting, setIsSubmitting] = useState(false);
  const [errorMessage, setErrorMessage] = useState<string | null>(null);
  const [uncertainOutcome, setUncertainOutcome] = useState(false);

  useEffect(() => {
    if (!open) return;
    setReason("Owner rollback to prior revision");
    setErrorMessage(null);
    setUncertainOutcome(false);
    previousFocusRef.current = document.activeElement instanceof HTMLElement ? document.activeElement : null;
    closeRef.current?.focus();

    const handleKey = (e: KeyboardEvent) => {
      if (e.key === "Escape" && !submitLockRef.current) onClose();
    };
    window.addEventListener("keydown", handleKey);
    return () => {
      window.removeEventListener("keydown", handleKey);
      previousFocusRef.current?.focus();
    };
  }, [open, onClose]);

  if (!open) return null;

  const handleConfirm = async () => {
    if (submitLockRef.current || reason.trim().length < 3) return;
    if (!currentActiveRevisionId) {
      setErrorMessage("Current active revision is unavailable. Refresh workflow details before rolling back.");
      return;
    }
    submitLockRef.current = true;
    setIsSubmitting(true);
    setErrorMessage(null);
    setUncertainOutcome(false);

    try {
      const rolledBack = await rollbackWorkflowRevision(apiClient, workflowId, {
        target_revision_id: targetRevisionId,
        reason: reason.trim(),
        expected_active_revision_id: currentActiveRevisionId,
        confirm_rollback: true,
      });
      onRolledBack(rolledBack);
    } catch (err) {
      if (err instanceof ApiClientError && (err.status === 0 || err.status === 502 || err.status === 504)) {
        setUncertainOutcome(true);
        setErrorMessage(
          "Rollback request lost connection before confirmation. Refresh workflow revisions before retrying.",
        );
      } else {
        setErrorMessage(err instanceof ApiClientError ? err.message : "Revision rollback failed.");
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
            <CardTitle id={titleId}>Roll Back Active Revision</CardTitle>
            <CardDescription className="mt-1">
              Restore a prior revision as active while preserving all revision and verification history.
            </CardDescription>
          </div>
          <Button
            ref={closeRef}
            type="button"
            variant="ghost"
            size="icon"
            disabled={isSubmitting}
            onClick={onClose}
            aria-label="Close rollback dialog"
          >
            <X className="h-4 w-4" aria-hidden="true" />
          </Button>
        </CardHeader>

        <CardContent className="space-y-4 pt-4 text-xs">
          <dl className="grid grid-cols-2 gap-3 rounded-md border border-border bg-background/60 p-3">
            <div>
              <dt className="text-muted-foreground">Current Active Revision</dt>
              <dd className="mt-0.5 font-mono text-foreground">{currentActiveRevisionId ?? "None"}</dd>
            </div>
            <div>
              <dt className="text-muted-foreground">Rollback Target</dt>
              <dd className="mt-0.5 font-mono text-warning">{targetRevisionId}</dd>
            </div>
          </dl>

          <div className="space-y-1.5">
            <Label htmlFor={reasonInputId}>Rollback Reason</Label>
            <Input
              id={reasonInputId}
              value={reason}
              onChange={(e) => setReason(e.target.value)}
              disabled={isSubmitting}
              minLength={3}
              maxLength={256}
            />
          </div>

          <Alert variant="warning">
            Rollback preserves all historical revisions and verification records, does not delete consumed approval
            credentials, and does not automatically execute the rollback target.
          </Alert>

          {errorMessage ? (
            <Alert variant={uncertainOutcome ? "warning" : "destructive"}>{errorMessage}</Alert>
          ) : null}

          <div className="flex items-center justify-end gap-2 border-t border-border pt-3">
            <Button type="button" variant="outline" disabled={isSubmitting} onClick={onClose}>
              Cancel
            </Button>
            <Button
              type="button"
              variant="destructive"
              disabled={isSubmitting || reason.trim().length < 3}
              onClick={() => void handleConfirm()}
            >
              <RotateCcw className="h-3.5 w-3.5" aria-hidden="true" />
              {isSubmitting ? "Rolling back..." : "Confirm rollback"}
            </Button>
          </div>
        </CardContent>
      </Card>
    </div>
  );
}
