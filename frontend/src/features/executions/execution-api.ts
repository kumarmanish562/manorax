import { ApiClientError } from "@/lib/api-errors";
import type { ManoraxApiClient } from "@/lib/api-client";
import type {
  ExecutionJobResponse,
  JobStatusResponse,
  RunDetailResponse,
  RunListResponse,
} from "@/features/executions/execution-types";

function clampPagination(limit = 20, offset = 0): { limit: number; offset: number } {
  const safeLimit = Math.min(100, Math.max(1, Math.trunc(limit)));
  const safeOffset = Math.min(10000, Math.max(0, Math.trunc(offset)));
  return { limit: safeLimit, offset: safeOffset };
}

function assertExecutionJob(data: ExecutionJobResponse): ExecutionJobResponse {
  if (!data || typeof data !== "object" || typeof data.job_id !== "string" || !data.job_id) {
    throw new ApiClientError({
      status: 500,
      errorCode: "INVALID_RESPONSE",
      message: "Unexpected execution job response from backend.",
    });
  }
  return data;
}

function assertJobStatus(data: JobStatusResponse): JobStatusResponse {
  if (!data || typeof data !== "object" || typeof data.job_id !== "string" || typeof data.status !== "string") {
    throw new ApiClientError({
      status: 500,
      errorCode: "INVALID_RESPONSE",
      message: "Unexpected job status response from backend.",
    });
  }
  return data;
}

function assertRunDetail(data: RunDetailResponse): RunDetailResponse {
  if (
    !data ||
    typeof data !== "object" ||
    typeof data.run_id !== "string" ||
    !data.run_id ||
    !Array.isArray(data.steps) ||
    !Array.isArray(data.artifacts)
  ) {
    throw new ApiClientError({
      status: 500,
      errorCode: "INVALID_RESPONSE",
      message: "Unexpected run detail response from backend.",
    });
  }
  return data;
}

export async function requestWorkflowExecution(
  client: ManoraxApiClient,
  workflowId: string,
  revisionId: string | null,
  signal?: AbortSignal,
): Promise<ExecutionJobResponse> {
  const data = await client.request<ExecutionJobResponse>(
    `/api/v1/workflows/${encodeURIComponent(workflowId)}/runs`,
    {
      method: "POST",
      body: { revision_id: revisionId },
      requireCsrf: true,
      signal,
    },
  );
  return assertExecutionJob(data);
}

export async function getJobStatus(
  client: ManoraxApiClient,
  jobId: string,
  signal?: AbortSignal,
): Promise<JobStatusResponse> {
  const data = await client.request<JobStatusResponse>(
    `/api/v1/jobs/${encodeURIComponent(jobId)}`,
    { signal },
  );
  return assertJobStatus(data);
}

export async function listExecutionRuns(
  client: ManoraxApiClient,
  options: { limit?: number; offset?: number; workflowId?: string; signal?: AbortSignal } = {},
): Promise<RunListResponse> {
  const { limit, offset } = clampPagination(options.limit ?? 20, options.offset ?? 0);
  const params = new URLSearchParams({ limit: String(limit), offset: String(offset) });
  if (options.workflowId && options.workflowId.trim()) {
    params.set("workflow_id", options.workflowId.trim());
  }
  const data = await client.request<RunListResponse>(`/api/v1/runs?${params.toString()}`, {
    signal: options.signal,
  });
  if (!data || typeof data !== "object" || !Array.isArray(data.items) || typeof data.total !== "number") {
    throw new ApiClientError({
      status: 500,
      errorCode: "INVALID_RESPONSE",
      message: "Unexpected runs list response from backend.",
    });
  }
  return data;
}

export async function getRunDetail(
  client: ManoraxApiClient,
  runId: string,
  signal?: AbortSignal,
): Promise<RunDetailResponse> {
  const data = await client.request<RunDetailResponse>(
    `/api/v1/runs/${encodeURIComponent(runId)}`,
    { signal },
  );
  return assertRunDetail(data);
}
