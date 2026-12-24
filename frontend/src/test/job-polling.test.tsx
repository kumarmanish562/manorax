import { act, renderHook } from "@testing-library/react";
import { beforeEach, describe, expect, it, vi } from "vitest";
import { useJobPolling } from "@/features/executions/useJobPolling";

let mockAuthState = {
  apiClient: {
    request: vi.fn(),
  },
  status: "authenticated" as "authenticated" | "unauthenticated",
};

vi.mock("@/features/auth/AuthProvider", () => ({
  useAuth: () => mockAuthState,
}));

describe("MANORAX BUILD-010 useJobPolling", () => {
  beforeEach(() => {
    vi.useFakeTimers();
    vi.clearAllMocks();
    mockAuthState = {
      apiClient: { request: vi.fn() },
      status: "authenticated",
    };
  });

  it("polls sequentially through QUEUED -> RUNNING -> COMPLETED and stops on terminal state", async () => {
    const onTerminal = vi.fn();
    mockAuthState.apiClient.request
      .mockResolvedValueOnce({
        job_id: "job-1",
        job_type: "RUN_WORKFLOW",
        workflow_id: "w01-report-download",
        revision_id: "w01-report-download:v1",
        run_id: null,
        status: "QUEUED",
        error_code: null,
        created_at: "t0",
        updated_at: "t0",
      })
      .mockResolvedValueOnce({
        job_id: "job-1",
        job_type: "RUN_WORKFLOW",
        workflow_id: "w01-report-download",
        revision_id: "w01-report-download:v1",
        run_id: null,
        status: "RUNNING",
        error_code: null,
        created_at: "t0",
        updated_at: "t1",
      })
      .mockResolvedValueOnce({
        job_id: "job-1",
        job_type: "RUN_WORKFLOW",
        workflow_id: "w01-report-download",
        revision_id: "w01-report-download:v1",
        run_id: "run-1",
        status: "COMPLETED",
        error_code: null,
        created_at: "t0",
        updated_at: "t2",
      });

    const { result } = renderHook(() => useJobPolling("job-1", { initialIntervalMs: 500, onTerminal }));

    await act(async () => {
      await Promise.resolve();
    });
    expect(result.current.job?.status).toBe("QUEUED");
    expect(result.current.isPolling).toBe(true);

    await act(async () => {
      await vi.advanceTimersByTimeAsync(500);
    });
    expect(result.current.job?.status).toBe("RUNNING");

    await act(async () => {
      await vi.advanceTimersByTimeAsync(500);
    });
    expect(result.current.job?.status).toBe("COMPLETED");
    expect(result.current.isPolling).toBe(false);
    expect(onTerminal).toHaveBeenCalledTimes(1);

    await act(async () => {
      await vi.advanceTimersByTimeAsync(2000);
    });
    expect(mockAuthState.apiClient.request).toHaveBeenCalledTimes(3);
  });

  it("stops polling on OUTCOME_UNKNOWN, transient failure limit, unmount, and logout", async () => {
    mockAuthState.apiClient.request.mockResolvedValueOnce({
      job_id: "job-unknown",
      job_type: "RUN_WORKFLOW",
      workflow_id: "w01-report-download",
      revision_id: "w01-report-download:v1",
      run_id: null,
      status: "OUTCOME_UNKNOWN",
      error_code: "TIMEOUT",
      created_at: "t0",
      updated_at: "t1",
    });

    const { result, unmount } = renderHook(() => useJobPolling("job-unknown", { initialIntervalMs: 500 }));
    await act(async () => {
      await Promise.resolve();
    });
    expect(result.current.job?.status).toBe("OUTCOME_UNKNOWN");
    expect(result.current.isPolling).toBe(false);
    unmount();

    // Transient failures hit monitoringUnavailable without infinite polling
    mockAuthState.apiClient.request.mockRejectedValue(new Error("Read error"));
    const hook2 = renderHook(() =>
      useJobPolling("job-fail", { initialIntervalMs: 200, maxConsecutiveErrors: 2 }),
    );
    await act(async () => {
      await Promise.resolve();
    });
    await act(async () => {
      await vi.advanceTimersByTimeAsync(400);
    });
    expect(hook2.result.current.monitoringUnavailable).toBe(true);
    expect(hook2.result.current.isPolling).toBe(false);
    hook2.unmount();

    // Unmount aborts in-flight poll
    let aborted = false;
    mockAuthState.apiClient.request.mockImplementation((_url: string, opts?: { signal?: AbortSignal }) => {
      return new Promise((_resolve, reject) => {
        opts?.signal?.addEventListener("abort", () => {
          aborted = true;
          reject(new DOMException("Aborted", "AbortError"));
        });
      });
    });
    const hook3 = renderHook(() => useJobPolling("job-abort"));
    hook3.unmount();
    expect(aborted).toBe(true);
  });

  it("aborts in-flight poll on logout, ignores late responses on job switch, and stops on 401 (EXEC-UI-R03)", async () => {
    let abortedOnLogout = false;
    let resolveLateLogout: ((value: unknown) => void) | null = null;
    mockAuthState.apiClient.request.mockImplementation((_url: string, opts?: { signal?: AbortSignal }) => {
      return new Promise((resolve) => {
        opts?.signal?.addEventListener("abort", () => {
          abortedOnLogout = true;
        });
        resolveLateLogout = resolve;
      });
    });

    const hook = renderHook(
      ({ jobId }: { jobId: string | null }) => useJobPolling(jobId, { initialIntervalMs: 500 }),
      { initialProps: { jobId: "job-logout" as string | null } },
    );
    expect(hook.result.current.isPolling).toBe(true);

    // Simulate logout
    mockAuthState.status = "unauthenticated";
    hook.rerender({ jobId: "job-logout" });
    expect(abortedOnLogout).toBe(true);
    expect(hook.result.current.isPolling).toBe(false);

    // Late response after logout must not populate job state
    await act(async () => {
      resolveLateLogout?.({
        job_id: "job-logout",
        job_type: "RUN_WORKFLOW",
        workflow_id: "w01-report-download",
        revision_id: "w01-report-download:v1",
        run_id: "run-late",
        status: "COMPLETED",
        error_code: null,
        created_at: "t0",
        updated_at: "t1",
      });
      await Promise.resolve();
    });
    expect(hook.result.current.job).toBeNull();
    hook.unmount();

    // Job switch: late response for job-old cannot overwrite job-new
    mockAuthState.status = "authenticated";
    let resolveOld: ((v: unknown) => void) | null = null;
    let abortedOld = false;
    mockAuthState.apiClient.request.mockImplementation((url: string, opts?: { signal?: AbortSignal }) => {
      if (url.includes("job-old")) {
        return new Promise((resolve) => {
          opts?.signal?.addEventListener("abort", () => {
            abortedOld = true;
          });
          resolveOld = resolve;
        });
      }
      return Promise.resolve({
        job_id: "job-new",
        job_type: "RUN_WORKFLOW",
        workflow_id: "w01-report-download",
        revision_id: "w01-report-download:v1",
        run_id: "run-new",
        status: "RUNNING",
        error_code: null,
        created_at: "t0",
        updated_at: "t1",
      });
    });

    const switchHook = renderHook(
      ({ jobId }: { jobId: string | null }) => useJobPolling(jobId, { initialIntervalMs: 500 }),
      { initialProps: { jobId: "job-old" as string | null } },
    );
    switchHook.rerender({ jobId: "job-new" });
    await act(async () => {
      await Promise.resolve();
    });
    expect(abortedOld).toBe(true);
    expect(switchHook.result.current.job?.job_id).toBe("job-new");

    await act(async () => {
      resolveOld?.({
        job_id: "job-old",
        job_type: "RUN_WORKFLOW",
        workflow_id: "w01-report-download",
        revision_id: "w01-report-download:v1",
        run_id: "run-old",
        status: "COMPLETED",
        error_code: null,
        created_at: "t0",
        updated_at: "t1",
      });
      await Promise.resolve();
    });
    expect(switchHook.result.current.job?.job_id).toBe("job-new");
    switchHook.unmount();

    // 401 stops polling immediately
    const { ApiClientError } = await import("@/lib/api-errors");
    mockAuthState.apiClient.request.mockRejectedValueOnce(
      new ApiClientError({ status: 401, errorCode: "AUTHORIZATION_FAILED", message: "Unauthorized" }),
    );
    const unauthHook = renderHook(() => useJobPolling("job-401", { initialIntervalMs: 500 }));
    await act(async () => {
      await Promise.resolve();
    });
    expect(unauthHook.result.current.isPolling).toBe(false);
    unauthHook.unmount();
  });
});
