import { ApiClientError } from "@/lib/api-errors";
import type { ManoraxApiClient } from "@/lib/api-client";
import type { AuditEventListResponse } from "@/features/workflows/workflow-types";

function clampPagination(limit = 20, offset = 0): { limit: number; offset: number } {
  const safeLimit = Math.min(100, Math.max(1, Math.trunc(limit)));
  const safeOffset = Math.min(10000, Math.max(0, Math.trunc(offset)));
  return { limit: safeLimit, offset: safeOffset };
}

export async function listAuditHistory(
  client: ManoraxApiClient,
  options: {
    workflowId?: string;
    runId?: string;
    eventType?: string;
    limit?: number;
    offset?: number;
    signal?: AbortSignal;
  } = {},
): Promise<AuditEventListResponse> {
  const { limit, offset } = clampPagination(options.limit ?? 20, options.offset ?? 0);
  const params = new URLSearchParams({ limit: String(limit), offset: String(offset) });
  if (options.workflowId?.trim()) params.set("workflow_id", options.workflowId.trim());
  if (options.runId?.trim()) params.set("run_id", options.runId.trim());
  if (options.eventType?.trim()) params.set("event_type", options.eventType.trim());

  const data = await client.request<AuditEventListResponse>(`/api/v1/audit?${params.toString()}`, {
    signal: options.signal,
  });
  if (!data || typeof data !== "object" || !Array.isArray(data.items) || typeof data.total !== "number") {
    throw new ApiClientError({
      status: 500,
      errorCode: "INVALID_RESPONSE",
      message: "Unexpected audit history response from backend.",
    });
  }
  return data;
}
