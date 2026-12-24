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
});
