import { useEffect, useRef, useState } from "react";
import { useAuth } from "@/features/auth/AuthProvider";
import { getJobStatus } from "@/features/executions/execution-api";
import type { JobStatusResponse } from "@/features/executions/execution-types";
import { ApiClientError } from "@/lib/api-errors";

const TERMINAL_JOB_STATUSES = new Set(["COMPLETED", "FAILED", "OUTCOME_UNKNOWN"]);

export interface JobPollingOptions {
  initialIntervalMs?: number;
  maxPolls?: number;
  maxConsecutiveErrors?: number;
  onTerminal?: (job: JobStatusResponse) => void;
}

export interface JobPollingState {
  job: JobStatusResponse | null;
  isPolling: boolean;
  monitoringUnavailable: boolean;
  errorMessage: string | null;
}

export function useJobPolling(jobId: string | null, options: JobPollingOptions = {}): JobPollingState {
  const { apiClient, status: authStatus } = useAuth();
  const initialIntervalMs = options.initialIntervalMs ?? 1000;
  const maxPolls = options.maxPolls ?? 60;
  const maxConsecutiveErrors = options.maxConsecutiveErrors ?? 3;

  const onTerminalRef = useRef(options.onTerminal);
  onTerminalRef.current = options.onTerminal;

  const [job, setJob] = useState<JobStatusResponse | null>(null);
  const [isPolling, setIsPolling] = useState(false);
  const [monitoringUnavailable, setMonitoringUnavailable] = useState(false);
  const [errorMessage, setErrorMessage] = useState<string | null>(null);

  useEffect(() => {
    if (!jobId || authStatus !== "authenticated") {
      setIsPolling(false);
      return;
    }

    let cancelled = false;
    let timerId: number | null = null;
    let activeController: AbortController | null = null;
    let pollCount = 0;
    let consecutiveErrors = 0;
    let inFlight = false;

    setJob(null);
    setMonitoringUnavailable(false);
    setErrorMessage(null);
    setIsPolling(true);

    const scheduleNext = (delayMs: number) => {
      if (cancelled) return;
      timerId = window.setTimeout(() => {
        void pollOnce();
      }, delayMs);
    };

    const pollOnce = async () => {
      if (cancelled || inFlight) {
        return;
      }
      if (pollCount >= maxPolls) {
        setIsPolling(false);
        setMonitoringUnavailable(true);
        setErrorMessage(
          "Job monitoring stopped after reaching the maximum poll limit. The backend job may still be running — check Execution Runs.",
        );
        return;
      }

      inFlight = true;
      pollCount += 1;
      activeController = new AbortController();

      try {
        const result = await getJobStatus(apiClient, jobId, activeController.signal);
        if (cancelled || activeController.signal.aborted) {
          return;
        }
        consecutiveErrors = 0;
        setErrorMessage(null);
        setJob(result);

        if (TERMINAL_JOB_STATUSES.has(result.status)) {
          setIsPolling(false);
          onTerminalRef.current?.(result);
          return;
        }
        scheduleNext(initialIntervalMs);
      } catch (err) {
        if (cancelled || (err instanceof DOMException && err.name === "AbortError")) {
          return;
        }
        consecutiveErrors += 1;
        if (err instanceof ApiClientError && err.status === 401) {
          setIsPolling(false);
          return;
        }
        if (consecutiveErrors >= maxConsecutiveErrors) {
          setIsPolling(false);
          setMonitoringUnavailable(true);
          setErrorMessage(
            "Unable to monitor job status due to repeated read failures. The backend job may still be running — check Execution Runs.",
          );
          return;
        }
        const backoffMs = Math.min(8000, initialIntervalMs * 2 ** consecutiveErrors);
        setErrorMessage(
          err instanceof ApiClientError ? err.message : "Transient error while polling job status.",
        );
        scheduleNext(backoffMs);
      } finally {
        inFlight = false;
      }
    };

    void pollOnce();

    return () => {
      cancelled = true;
      if (timerId !== null) {
        window.clearTimeout(timerId);
      }
      activeController?.abort();
    };
  }, [apiClient, authStatus, initialIntervalMs, jobId, maxConsecutiveErrors, maxPolls]);

  return { job, isPolling, monitoringUnavailable, errorMessage };
}
