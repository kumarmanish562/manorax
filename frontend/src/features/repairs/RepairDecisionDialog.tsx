import { useEffect, useId, useRef, useState } from "react";
import { AlertTriangle, CheckCircle2, ShieldAlert, X } from "lucide-react";
import { Alert } from "@/components/ui/alert";
import { Button } from "@/components/ui/button";
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from "@/components/ui/card";
import { useAuth } from "@/features/auth/AuthProvider";
import { submitRepairDecision } from "@/features/repairs/repair-api";
import type {
  ApprovalDecision,
  ApprovalSummaryResponse,
  RepairProposalDetailResponse,
} from "@/features/repairs/repair-types";
import { ApiClientError } from "@/lib/api-errors";

export function RepairDecisionDialog({
  open,
  decision,
  proposal,
  onClose,
  onDecided,
}: {
  open: boolean;
  decision: ApprovalDecision | null;
  proposal: RepairProposalDetailResponse;
  onClose: () => void;
  onDecided: (summary: ApprovalSummaryResponse) => void;
}) {
  const { apiClient } = useAuth();
  const titleId = useId();
  const closeRef = useRef<HTMLButtonElement | null>(null);
  const previousFocusRef = useRef<HTMLElement | null>(null);
  const submitLockRef = useRef(false);

  const [isSubmitting, setIsSubmitting] = useState(false);
  const [errorMessage, setErrorMessage] = useState<string | null>(null);

  useEffect(() => {
    if (!open) return;
    setErrorMessage(null);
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

  if (!open || !decision) {
    return null;
  }

  const isApprove = decision === "APPROVE";

  const handleConfirm = async () => {
    if (submitLockRef.current) return;
    submitLockRef.current = true;
    setIsSubmitting(true);
    setErrorMessage(null);

    try {
      const summary = await submitRepairDecision(apiClient, proposal.proposal_id, decision);
      onDecided(summary);
    } catch (err) {
      setErrorMessage(err instanceof ApiClientError ? err.message : "Failed to record repair decision.");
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
            <CardTitle id={titleId}>{isApprove ? "Approve Repair Proposal" : "Deny Repair Proposal"}</CardTitle>
            <CardDescription className="mt-1">
              Explicit human decision for proposal {proposal.proposal_id}
            </CardDescription>
          </div>
          <Button
            ref={closeRef}
            type="button"
            variant="ghost"
            size="icon"
            disabled={isSubmitting}
            onClick={onClose}
            aria-label="Close decision dialog"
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
              <dt className="text-muted-foreground">Candidate Revision</dt>
              <dd className="mt-0.5 font-mono text-foreground">{proposal.candidate_revision_id}</dd>
            </div>
            <div>
              <dt className="text-muted-foreground">Original Locator</dt>
              <dd className="mt-0.5 font-mono text-destructive">{proposal.original_locator}</dd>
            </div>
            <div>
              <dt className="text-muted-foreground">Proposed Locator</dt>
              <dd className="mt-0.5 font-mono text-success">{proposal.proposed_locator}</dd>
            </div>
          </dl>

          {isApprove ? (
            <Alert variant="warning" className="flex items-start gap-2">
              <AlertTriangle className="mt-0.5 h-4 w-4 shrink-0" aria-hidden="true" />
              <span>
                Approving authorizes this specific repair proposal only. It does not automatically execute the repaired
                workflow, verify the output, or promote the candidate revision.
              </span>
            </Alert>
          ) : (
            <Alert variant="destructive" className="flex items-start gap-2">
              <ShieldAlert className="mt-0.5 h-4 w-4 shrink-0" aria-hidden="true" />
              <span>
                Denying permanently blocks repaired execution for this proposal and preserves the original workflow and
                run history without launching browser actions.
              </span>
            </Alert>
          )}

          {errorMessage ? <Alert variant="destructive">{errorMessage}</Alert> : null}

          <div className="flex items-center justify-end gap-2 border-t border-border pt-3">
            <Button type="button" variant="outline" disabled={isSubmitting} onClick={onClose}>
              Cancel
            </Button>
            <Button
              type="button"
              variant={isApprove ? "default" : "destructive"}
              disabled={isSubmitting}
              onClick={handleConfirm}
            >
              {isApprove ? <CheckCircle2 className="h-3.5 w-3.5" aria-hidden="true" /> : null}
              {isSubmitting ? "Submitting..." : isApprove ? "Confirm approval" : "Confirm denial"}
            </Button>
          </div>
        </CardContent>
      </Card>
    </div>
  );
}
