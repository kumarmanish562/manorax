import { useCallback, useEffect, useRef, useState } from "react";
import { Link } from "react-router-dom";
import { ArrowRight, CheckCircle2, ShieldAlert, ShieldCheck } from "lucide-react";
import { ErrorState, LoadingState } from "@/components/common/StatePanels";
import { Alert } from "@/components/ui/alert";
import { Badge } from "@/components/ui/badge";
import { Button } from "@/components/ui/button";
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from "@/components/ui/card";
import { useAuth } from "@/features/auth/AuthProvider";
import type { RunDetailResponse } from "@/features/executions/execution-types";
import { VerificationChecks } from "@/features/verification/VerificationChecks";
import { getRunVerification, verifyRunOutcome } from "@/features/verification/verification-api";
import type { VerificationDetailResponse } from "@/features/verification/verification-types";
import { ApiClientError } from "@/lib/api-errors";

function statusVariant(status: string): "success" | "destructive" | "warning" {
  if (status === "VERIFIED") return "success";
  if (status === "NOT_VERIFIED") return "destructive";
  return "warning";
}

export function VerificationPanel({ run }: { run: RunDetailResponse }) {
  const { apiClient } = useAuth();
  const [verification, setVerification] = useState<VerificationDetailResponse | null>(null);
  const [loading, setLoading] = useState(true);
  const [loadError, setLoadError] = useState<string | null>(null);
  const [isVerifying, setIsVerifying] = useState(false);
  const [verifyError, setVerifyError] = useState<string | null>(null);
  const [uncertainOutcome, setUncertainOutcome] = useState(false);

  const verifyLockRef = useRef(false);
  const controllerRef = useRef<AbortController | null>(null);

  const loadVerification = useCallback(async () => {
    controllerRef.current?.abort();
    const controller = new AbortController();
    controllerRef.current = controller;

    setLoading(true);
    setLoadError(null);
    try {
      const existing = await getRunVerification(apiClient, run.run_id, controller.signal);
      if (!controller.signal.aborted) {
        setVerification(existing);
      }
    } catch (err) {
      if (err instanceof DOMException && err.name === "AbortError") return;
      setLoadError(err instanceof ApiClientError ? err.message : "Failed to load verification record.");
    } finally {
      if (!controller.signal.aborted) {
        setLoading(false);
      }
    }
  }, [apiClient, run.run_id]);

  useEffect(() => {
    void loadVerification();
    return () => {
      controllerRef.current?.abort();
    };
  }, [loadVerification]);

  const handleVerify = async () => {
    if (verifyLockRef.current) return;
    verifyLockRef.current = true;
    setIsVerifying(true);
    setVerifyError(null);
    setUncertainOutcome(false);

    try {
      const res = await verifyRunOutcome(apiClient, run.run_id);
      setVerification(res.verification);
    } catch (err) {
      if (err instanceof ApiClientError && (err.status === 0 || err.status === 502 || err.status === 504)) {
        setUncertainOutcome(true);
        setVerifyError(
          "Verification request lost connection before receiving a response. Check existing verification state before trying again.",
        );
      } else {
        setVerifyError(err instanceof ApiClientError ? err.message : "Outcome verification failed.");
      }
    } finally {
      verifyLockRef.current = false;
      setIsVerifying(false);
    }
  };

  return (
    <Card>
      <CardHeader>
        <div className="flex flex-wrap items-center justify-between gap-2">
          <div>
            <CardTitle className="flex items-center gap-2 text-base">
              <ShieldCheck className="h-4 w-4 text-primary" aria-hidden="true" />
              Independent Outcome Verification
            </CardTitle>
            <CardDescription>
              Authoritative CSV business outcome validation decoupled from browser execution.
            </CardDescription>
          </div>
          {verification ? (
            <Badge variant={statusVariant(verification.status)}>{verification.status}</Badge>
          ) : (
            <Badge variant="neutral">Not verified yet</Badge>
          )}
        </div>
      </CardHeader>

      <CardContent className="space-y-4 text-xs">
        {loading ? <LoadingState label="Loading verification state" /> : null}
        {!loading && loadError ? <ErrorState message={loadError} onRetry={() => void loadVerification()} /> : null}

        {!loading && !loadError && !verification ? (
          <div className="space-y-3 rounded-md border border-border bg-background/60 p-4">
            <p className="text-muted-foreground">
              No independent verification record exists for this run yet. Execution status ({run.status}) does not
              imply outcome verification.
            </p>
            {verifyError ? (
              <Alert variant={uncertainOutcome ? "warning" : "destructive"} className="space-y-2">
                <p>{verifyError}</p>
                {uncertainOutcome ? (
                  <Button type="button" variant="outline" size="sm" onClick={() => void loadVerification()}>
                    Refresh verification state
                  </Button>
                ) : null}
              </Alert>
            ) : null}
            <div>
              <Button
                type="button"
                size="sm"
                disabled={isVerifying}
                onClick={() => void handleVerify()}
              >
                <CheckCircle2 className="h-3.5 w-3.5" aria-hidden="true" />
                {isVerifying ? "Verifying..." : "Verify outcome"}
              </Button>
            </div>
          </div>
        ) : null}

        {!loading && !loadError && verification ? (
          <div className="space-y-4">
            <dl className="grid gap-3 sm:grid-cols-2 lg:grid-cols-4">
              <div>
                <dt className="text-muted-foreground">Verification ID</dt>
                <dd className="mt-0.5 font-mono text-foreground">{verification.verification_id}</dd>
              </div>
              <div>
                <dt className="text-muted-foreground">Verified at</dt>
                <dd className="mt-0.5 font-mono text-foreground">{verification.verified_at}</dd>
              </div>
              <div>
                <dt className="text-muted-foreground">Rows (observed / expected)</dt>
                <dd className="mt-0.5 font-mono text-foreground">
                  {verification.observed_row_count ?? "N/A"} / {verification.expected_row_count}
                </dd>
              </div>
              <div>
                <dt className="text-muted-foreground">Total amount (obs / exp)</dt>
                <dd className="mt-0.5 font-mono text-foreground">
                  {verification.observed_total_amount ?? "N/A"} / {verification.expected_total_amount}
                </dd>
              </div>
              <div>
                <dt className="text-muted-foreground">Outcome spec</dt>
                <dd className="mt-0.5 font-mono text-foreground">
                  {verification.outcome_spec_id} ({verification.outcome_spec_version})
                </dd>
              </div>
              <div>
                <dt className="text-muted-foreground">Promotion eligible</dt>
                <dd className="mt-0.5 font-mono text-foreground">
                  {verification.promotion_eligible ? "Yes (requires explicit confirmation)" : "No"}
                </dd>
              </div>
              {verification.artifact_sha256 ? (
                <div className="sm:col-span-2">
                  <dt className="text-muted-foreground">Verified artifact SHA-256</dt>
                  <dd className="mt-0.5 break-all font-mono text-foreground">{verification.artifact_sha256}</dd>
                </div>
              ) : null}
            </dl>

            {verification.status !== "VERIFIED" ? (
              <Alert variant={verification.status === "NOT_VERIFIED" ? "destructive" : "warning"}>
                <div className="flex items-start gap-2">
                  <ShieldAlert className="mt-0.5 h-4 w-4 shrink-0" aria-hidden="true" />
                  <div>
                    <p className="font-semibold">{verification.failure_code ?? verification.status}</p>
                    {verification.failure_reason ? <p className="mt-0.5">{verification.failure_reason}</p> : null}
                  </div>
                </div>
              </Alert>
            ) : null}

            <VerificationChecks checks={verification.checks} />

            {verification.status === "VERIFIED" && verification.promotion_eligible ? (
              <div className="flex flex-wrap items-center justify-between gap-2 rounded-md border border-success/40 bg-success/10 p-3">
                <span className="text-foreground">
                  Candidate verified and eligible for promotion. Promotion requires explicit owner confirmation on the
                  workflow page.
                </span>
                <Link
                  to={`/workflows/${encodeURIComponent(verification.workflow_id)}`}
                  state={{ promoteVerificationId: verification.verification_id }}
                  className="inline-flex items-center gap-1 font-medium text-primary hover:underline"
                >
                  Review promotion
                  <ArrowRight className="h-3.5 w-3.5" aria-hidden="true" />
                </Link>
              </div>
            ) : null}
          </div>
        ) : null}
      </CardContent>
    </Card>
  );
}
