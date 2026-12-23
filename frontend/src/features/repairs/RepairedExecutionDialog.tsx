import { useEffect, useId, useRef, useState } from "react";
import { Play, X } from "lucide-react";
import { Alert } from "@/components/ui/alert";
import { Button } from "@/components/ui/button";
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from "@/components/ui/card";
import { useAuth } from "@/features/auth/AuthProvider";
import type { ExecutionJobResponse } from "@/features/executions/execution-types";
import { requestRepairedExecution } from "@/features/repairs/repair-api";
import type { RepairProposalDetailResponse } from "@/features/repairs/repair-types";
import { ApiClientError } from "@/lib/api-errors";

export function RepairedExecutionDialog({
  open,
  proposal,
  approvalId,
  onClose,
  onDispatched,
}: {
  open: boolean;
  proposal: RepairProposalDetailResponse;
  approvalId: string;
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
    if (!open) return;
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
    if (submitLockRef.current) return;
    submitLockRef.current = true;
    setIsSubmitting(true);
    setErrorMessage(null);
    setUncertainOutcome(false);

    try {
      const job = await requestRepairedExecution(apiClient, proposal.proposal_id, approvalId);
      onDispatched(job);
    } catch (err) {
      if (err instanceof ApiClientError) {
        if (err.status === 0 || err.status === 502 || err.status === 504) {
          setUncertainOutcome(true);
          setErrorMessage(
            "Repaired execution request lost connection before receiving confirmation. Check Execution Runs before retrying.",
          );
        } else {
          setErrorMessage(err.message);
        }
      } else {
        setErrorMessage("Failed to dispatch repaired execution.");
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
            <CardTitle id={titleId}>Confirm Repaired Execution</CardTitle>
            <CardDescription className="mt-1">
              Dispatch one bounded Playwright run using the single-use approval binding.
            </CardDescription>
          </div>
          <Button
            ref={closeRef}
            type="button"
            variant="ghost"
            size="icon"
            disabled={isSubmitting}
            onClick={onClose}
            aria-label="Close repaired execution dialog"
          >
            <X className="h-4 w-4" aria-hidden="true" />
          </Button>
        </CardHeader>

        <CardContent className="space-y-4 pt-4 text-xs">
          <dl className="grid grid-cols-2 gap-3 rounded-md border border-border bg-background/60 p-3">
            <div>
              <dt className="text-muted-foreground">Proposal ID</dt>
              <dd className="mt-0.5 font-mono text-foreground">{proposal.proposal_id}</dd>
            </div>
            <div>
              <dt className="text-muted-foreground">Approval ID</dt>
              <dd className="mt-0.5 font-mono text-foreground">{approvalId}</dd>
            </div>
            <div>
              <dt className="text-muted-foreground">Candidate Revision</dt>
              <dd className="mt-0.5 font-mono text-foreground">{proposal.candidate_revision_id}</dd>
            </div>
            <div>
              <dt className="text-muted-foreground">Proposed Locator</dt>
              <dd className="mt-0.5 font-mono text-success">{proposal.proposed_locator}</dd>
            </div>
          </dl>

          <p className="text-muted-foreground">
            The backend validates the server-held single-use approval nonce and consumes it atomically on dispatch. This
            does not promote the candidate revision.
          </p>

          {errorMessage ? (
            <Alert variant={uncertainOutcome ? "warning" : "destructive"}>{errorMessage}</Alert>
          ) : null}

          <div className="flex items-center justify-end gap-2 border-t border-border pt-3">
            <Button type="button" variant="outline" disabled={isSubmitting} onClick={onClose}>
              Cancel
            </Button>
            <Button type="button" disabled={isSubmitting} onClick={handleConfirm}>
              <Play className="h-3.5 w-3.5" aria-hidden="true" />
              {isSubmitting ? "Dispatching..." : "Confirm repaired execution"}
            </Button>
          </div>
        </CardContent>
      </Card>
    </div>
  );
}
