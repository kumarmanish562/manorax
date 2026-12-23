import { ApiClientError } from "@/lib/api-errors";
import type { ManoraxApiClient } from "@/lib/api-client";
import type {
  AuditEventListResponse,
  ImportWorkflowResult,
  RepairProposalListResponse,
  RevisionDetailResponse,
  RevisionListResponse,
  RunListResponse,
  WorkflowDetailResponse,
  WorkflowListResponse,
} from "@/features/workflows/workflow-types";

function clampPagination(limit = 20, offset = 0): { limit: number; offset: number } {
  const safeLimit = Math.min(100, Math.max(1, Math.trunc(limit)));
  const safeOffset = Math.min(10000, Math.max(0, Math.trunc(offset)));
  return { limit: safeLimit, offset: safeOffset };
}

function assertPaginatedShape<T extends { items: unknown; total: unknown }>(data: T, label: string): T {
  if (!data || typeof data !== "object" || !Array.isArray(data.items) || typeof data.total !== "number" || !Number.isFinite(data.total)) {
    throw new ApiClientError({
      status: 500,
      errorCode: "INVALID_RESPONSE",
      message: `Unexpected ${label} response shape from backend.`,
    });
  }
  return data;
}

function assertWorkflowDetail(data: WorkflowDetailResponse): WorkflowDetailResponse {
  if (
    !data ||
    typeof data !== "object" ||
    typeof data.workflow_id !== "string" ||
    !data.workflow_id ||
    !Array.isArray(data.steps)
  ) {
    throw new ApiClientError({
      status: 500,
      errorCode: "INVALID_RESPONSE",
      message: "Unexpected workflow detail response from backend.",
    });
  }
  return data;
}

function assertRevisionDetail(data: RevisionDetailResponse): RevisionDetailResponse {
  if (
    !data ||
    typeof data !== "object" ||
    typeof data.revision_id !== "string" ||
    !data.revision_id ||
    typeof data.workflow_id !== "string" ||
    !Array.isArray(data.steps)
  ) {
    throw new ApiClientError({
      status: 500,
      errorCode: "INVALID_RESPONSE",
      message: "Unexpected revision detail response from backend.",
    });
  }
  return data;
}

export async function listWorkflows(
  client: ManoraxApiClient,
  options: { limit?: number; offset?: number; signal?: AbortSignal } = {},
): Promise<WorkflowListResponse> {
  const { limit, offset } = clampPagination(options.limit ?? 20, options.offset ?? 0);
  const data = await client.request<WorkflowListResponse>(
    `/api/v1/workflows?limit=${limit}&offset=${offset}`,
    { signal: options.signal },
  );
  return assertPaginatedShape(data, "workflow list");
}

export async function getWorkflowDetail(
  client: ManoraxApiClient,
  workflowId: string,
  signal?: AbortSignal,
): Promise<WorkflowDetailResponse> {
  const data = await client.request<WorkflowDetailResponse>(
    `/api/v1/workflows/${encodeURIComponent(workflowId)}`,
    { signal },
  );
  return assertWorkflowDetail(data);
}

export async function listWorkflowRevisions(
  client: ManoraxApiClient,
  workflowId: string,
  options: { limit?: number; offset?: number; signal?: AbortSignal } = {},
): Promise<RevisionListResponse> {
  const { limit, offset } = clampPagination(options.limit ?? 20, options.offset ?? 0);
  const data = await client.request<RevisionListResponse>(
    `/api/v1/workflows/${encodeURIComponent(workflowId)}/revisions?limit=${limit}&offset=${offset}`,
    { signal: options.signal },
  );
  return assertPaginatedShape(data, "revision list");
}

export async function getWorkflowRevisionDetail(
  client: ManoraxApiClient,
  workflowId: string,
  revisionId: string,
  signal?: AbortSignal,
): Promise<RevisionDetailResponse> {
  const data = await client.request<RevisionDetailResponse>(
    `/api/v1/workflows/${encodeURIComponent(workflowId)}/revisions/${encodeURIComponent(revisionId)}`,
    { signal },
  );
  return assertRevisionDetail(data);
}

export async function importWorkflowRecording(
  client: ManoraxApiClient,
  session: Record<string, unknown>,
  signal?: AbortSignal,
): Promise<ImportWorkflowResult> {
  const result = await client.requestWithStatus<WorkflowDetailResponse>("/api/v1/workflows/import", {
    method: "POST",
    body: { session },
    requireCsrf: true,
    signal,
  });
  return {
    workflow: assertWorkflowDetail(result.data),
    created: result.status === 201,
    status: result.status,
  };
}

export async function listRuns(
  client: ManoraxApiClient,
  options: { limit?: number; offset?: number; workflowId?: string; signal?: AbortSignal } = {},
): Promise<RunListResponse> {
  const { limit, offset } = clampPagination(options.limit ?? 20, options.offset ?? 0);
  const params = new URLSearchParams({ limit: String(limit), offset: String(offset) });
  if (options.workflowId) {
    params.set("workflow_id", options.workflowId);
  }
  const data = await client.request<RunListResponse>(`/api/v1/runs?${params.toString()}`, {
    signal: options.signal,
  });
  return assertPaginatedShape(data, "runs list");
}

export async function listRepairProposals(
  client: ManoraxApiClient,
  options: { limit?: number; offset?: number; workflowId?: string; signal?: AbortSignal } = {},
): Promise<RepairProposalListResponse> {
  const { limit, offset } = clampPagination(options.limit ?? 20, options.offset ?? 0);
  const params = new URLSearchParams({ limit: String(limit), offset: String(offset) });
  if (options.workflowId) {
    params.set("workflow_id", options.workflowId);
  }
  const data = await client.request<RepairProposalListResponse>(`/api/v1/repair-proposals?${params.toString()}`, {
    signal: options.signal,
  });
  return assertPaginatedShape(data, "repair proposals list");
}

export async function listAuditEvents(
  client: ManoraxApiClient,
  options: { limit?: number; offset?: number; workflowId?: string; signal?: AbortSignal } = {},
): Promise<AuditEventListResponse> {
  const { limit, offset } = clampPagination(options.limit ?? 20, options.offset ?? 0);
  const params = new URLSearchParams({ limit: String(limit), offset: String(offset) });
  if (options.workflowId) {
    params.set("workflow_id", options.workflowId);
  }
  const data = await client.request<AuditEventListResponse>(`/api/v1/audit?${params.toString()}`, {
    signal: options.signal,
  });
  return assertPaginatedShape(data, "audit events list");
}
