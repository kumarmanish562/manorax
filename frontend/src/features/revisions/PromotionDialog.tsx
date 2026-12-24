import { useEffect, useId, useRef, useState } from "react";
import { CheckCircle2, X } from "lucide-react";
import { Alert } from "@/components/ui/alert";
import { Button } from "@/components/ui/button";
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from "@/components/ui/card";
import { Input } from "@/components/ui/input";
import { Label } from "@/components/ui/label";
import { useAuth } from "@/features/auth/AuthProvider";
import { promoteWorkflowRevision } from "@/features/revisions/revision-api";
import type { RevisionSummary } from "@/features/workflows/workflow-types";
import { ApiClientError } from "@/lib/api-errors";

export function PromotionDialog({
  open,
  workflowId,
  expectedActiveRevisionId,
  candidateRevisionId,
  initialVerificationId,
  onClose,
  onPromoted,
}: {
  open: boolean;
  workflowId: string;
  expectedActiveRevisionId: string | null;
  candidateRevisionId: string;
  initialVerificationId?: string | null;
  onClose: () => void;
  onPromoted: (promoted: RevisionSummary) => void;
}) {
  const { apiClient } = useAuth();
  const titleId = useId();
  const verificationInputId = useId();
  const closeRef = useRef<HTMLButtonElement | null>(null);
  const previousFocusRef = useRef<HTMLElement | null>(null);
  const submitLockRef = useRef(false);

  const [verificationId, setVerificationId] = useState(initialVerificationId ?? "");
  const [isSubmitting, setIsSubmitting] = useState(false);
  const [errorMessage, setErrorMessage] = useState<string | null>(null);
  const [uncertainOutcome, setUncertainOutcome] = useState(false);

  useEffect(() => {
    if (!open) return;
    setVerificationId(initialVerificationId ?? "");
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
  }, [open, initialVerificationId, onClose]);

  if (!open) return null;

  const handleConfirm = async () => {
    if (submitLockRef.current || !verificationId.trim()) return;
    submitLockRef.current = true;
    setIsSubmitting(true);
    setErrorMessage(null);
    setUncertainOutcome(false);

    try {
      const promoted = await promoteWorkflowRevision(apiClient, workflowId, {
        candidate_revision_id: candidateRevisionId,
        verification_id: verificationId.trim(),
        expected_active_revision_id: expectedActiveRevisionId,
        confirm_promotion: true,
      });
      onPromoted(promoted);
    } catch (err) {
      if (err instanceof ApiClientError && (err.status === 0 || err.status === 502 || err.status === 504)) {
        setUncertainOutcome(true);
        setErrorMessage(
          "Promotion request lost connection before confirmation. Refresh workflow revisions before retrying.",
        );
      } else {
        setErrorMessage(err instanceof ApiClientError ? err.message : "Revision promotion failed.");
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
            <CardTitle id={titleId}>Promote Verified Candidate Revision</CardTitle>
            <CardDescription className="mt-1">
              Compare-and-swap active pointer transition using an independent VERIFIED outcome.
            </CardDescription>
          </div>
          <Button
            ref={closeRef}
            type="button"
            variant="ghost"
            size="icon"
            disabled={isSubmitting}
            onClick={onClose}
            aria-label="Close promotion dialog"
          >
            <X className="h-4 w-4" aria-hidden="true" />
          </Button>
        </CardHeader>

        <CardContent className="space-y-4 pt-4 text-xs">
          <dl className="grid grid-cols-2 gap-3 rounded-md border border-border bg-background/60 p-3">
            <div>
              <dt className="text-muted-foreground">Workflow ID</dt>
              <dd className="mt-0.5 font-mono text-foreground">{workflowId}</dd>
            </div>
            <div>
              <dt className="text-muted-foreground">Expected Active Revision</dt>
              <dd className="mt-0.5 font-mono text-foreground">{expectedActiveRevisionId ?? "None"}</dd>
            </div>
            <div className="col-span-2">
              <dt className="text-muted-foreground">Candidate Revision to Promote</dt>
              <dd className="mt-0.5 font-mono text-success">{candidateRevisionId}</dd>
            </div>
          </dl>

          <div className="space-y-1.5">
            <Label htmlFor={verificationInputId}>Trusted Verification ID</Label>
            <Input
              id={verificationInputId}
              value={verificationId}
              onChange={(e) => setVerificationId(e.target.value)}
              placeholder="ver-..."
              disabled={isSubmitting}
              className="font-mono"
            />
          </div>

          <p className="text-muted-foreground">
            Promotion updates the workflow&apos;s active revision pointer only. It does not automatically execute the
            promoted revision and preserves all historical revisions.
          </p>

          {errorMessage ? (
            <Alert variant={uncertainOutcome ? "warning" : "destructive"}>{errorMessage}</Alert>
          ) : null}

          <div className="flex items-center justify-end gap-2 border-t border-border pt-3">
            <Button type="button" variant="outline" disabled={isSubmitting} onClick={onClose}>
              Cancel
            </Button>
            <Button
              type="button"
              disabled={isSubmitting || verificationId.trim().length < 4}
              onClick={() => void handleConfirm()}
            >
              <CheckCircle2 className="h-3.5 w-3.5" aria-hidden="true" />
              {isSubmitting ? "Promoting..." : "Confirm promotion"}
            </Button>
          </div>
        </CardContent>
      </Card>
    </div>
  );
}
