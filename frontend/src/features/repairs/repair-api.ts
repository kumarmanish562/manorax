import { ApiClientError } from "@/lib/api-errors";
import type { ManoraxApiClient } from "@/lib/api-client";
import type { ExecutionJobResponse } from "@/features/executions/execution-types";
import type {
  ApprovalDecision,
  ApprovalSummaryResponse,
  RepairProposalDetailResponse,
  RepairProposalListResponse,
} from "@/features/repairs/repair-types";

function clampPagination(limit = 20, offset = 0): { limit: number; offset: number } {
  const safeLimit = Math.min(100, Math.max(1, Math.trunc(limit)));
  const safeOffset = Math.min(10000, Math.max(0, Math.trunc(offset)));
  return { limit: safeLimit, offset: safeOffset };
}

function assertProposalDetail(data: RepairProposalDetailResponse): RepairProposalDetailResponse {
  if (
    !data ||
    typeof data !== "object" ||
    typeof data.proposal_id !== "string" ||
    !data.proposal_id ||
    !Array.isArray(data.hard_gates)
  ) {
    throw new ApiClientError({
      status: 500,
      errorCode: "INVALID_RESPONSE",
      message: "Unexpected repair proposal response from backend.",
    });
  }
  return data;
}

export async function requestRepairProposal(
  client: ManoraxApiClient,
  runId: string,
  signal?: AbortSignal,
): Promise<{ proposal: RepairProposalDetailResponse; created: boolean }> {
  const result = await client.requestWithStatus<RepairProposalDetailResponse>(
    `/api/v1/runs/${encodeURIComponent(runId)}/repair-proposals`,
    {
      method: "POST",
      requireCsrf: true,
      signal,
    },
  );
  return {
    proposal: assertProposalDetail(result.data),
    created: result.status === 201,
  };
}

export async function listRepairProposals(
  client: ManoraxApiClient,
  options: { limit?: number; offset?: number; workflowId?: string; signal?: AbortSignal } = {},
): Promise<RepairProposalListResponse> {
  const { limit, offset } = clampPagination(options.limit ?? 20, options.offset ?? 0);
  const params = new URLSearchParams({ limit: String(limit), offset: String(offset) });
  if (options.workflowId && options.workflowId.trim()) {
    params.set("workflow_id", options.workflowId.trim());
  }
  const data = await client.request<RepairProposalListResponse>(
    `/api/v1/repair-proposals?${params.toString()}`,
    { signal: options.signal },
  );
  if (!data || typeof data !== "object" || !Array.isArray(data.items) || typeof data.total !== "number") {
    throw new ApiClientError({
      status: 500,
      errorCode: "INVALID_RESPONSE",
      message: "Unexpected repair proposal list response from backend.",
    });
  }
  return data;
}

export async function getRepairProposalDetail(
  client: ManoraxApiClient,
  proposalId: string,
  signal?: AbortSignal,
): Promise<RepairProposalDetailResponse> {
  const data = await client.request<RepairProposalDetailResponse>(
    `/api/v1/repair-proposals/${encodeURIComponent(proposalId)}`,
    { signal },
  );
  return assertProposalDetail(data);
}

export async function submitRepairDecision(
  client: ManoraxApiClient,
  proposalId: string,
  decision: ApprovalDecision,
  signal?: AbortSignal,
): Promise<ApprovalSummaryResponse> {
  const data = await client.request<ApprovalSummaryResponse>(
    `/api/v1/repair-proposals/${encodeURIComponent(proposalId)}/decision`,
    {
      method: "POST",
      body: { decision },
      requireCsrf: true,
      signal,
    },
  );
  if (!data || typeof data !== "object" || typeof data.approval_id !== "string") {
    throw new ApiClientError({
      status: 500,
      errorCode: "INVALID_RESPONSE",
      message: "Unexpected approval decision response from backend.",
    });
  }
  return data;
}

export async function requestRepairedExecution(
  client: ManoraxApiClient,
  proposalId: string,
  approvalId: string,
  signal?: AbortSignal,
): Promise<ExecutionJobResponse> {
  const data = await client.request<ExecutionJobResponse>(
    `/api/v1/repair-proposals/${encodeURIComponent(proposalId)}/runs`,
    {
      method: "POST",
      body: { approval_id: approvalId, confirm_execution: true },
      requireCsrf: true,
      signal,
    },
  );
  if (!data || typeof data !== "object" || typeof data.job_id !== "string") {
    throw new ApiClientError({
      status: 500,
      errorCode: "INVALID_RESPONSE",
      message: "Unexpected repaired execution job response from backend.",
    });
  }
  return data;
}
