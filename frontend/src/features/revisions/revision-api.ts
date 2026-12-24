import { ApiClientError } from "@/lib/api-errors";
import type { ManoraxApiClient } from "@/lib/api-client";
import type { RevisionSummary } from "@/features/workflows/workflow-types";
import type { PromoteRevisionRequest, RollbackRevisionRequest } from "@/features/revisions/revision-types";

function assertRevisionSummary(data: RevisionSummary): RevisionSummary {
  if (!data || typeof data !== "object" || typeof data.revision_id !== "string" || !data.revision_id) {
    throw new ApiClientError({
      status: 500,
      errorCode: "INVALID_RESPONSE",
      message: "Unexpected revision response from backend.",
    });
  }
  return data;
}

export async function promoteWorkflowRevision(
  client: ManoraxApiClient,
  workflowId: string,
  payload: PromoteRevisionRequest,
  signal?: AbortSignal,
): Promise<RevisionSummary> {
  const data = await client.request<RevisionSummary>(
    `/api/v1/workflows/${encodeURIComponent(workflowId)}/promote`,
    {
      method: "POST",
      body: payload,
      requireCsrf: true,
      signal,
    },
  );
  return assertRevisionSummary(data);
}

export async function rollbackWorkflowRevision(
  client: ManoraxApiClient,
  workflowId: string,
  payload: RollbackRevisionRequest,
  signal?: AbortSignal,
): Promise<RevisionSummary> {
  const data = await client.request<RevisionSummary>(
    `/api/v1/workflows/${encodeURIComponent(workflowId)}/rollback`,
    {
      method: "POST",
      body: payload,
      requireCsrf: true,
      signal,
    },
  );
  return assertRevisionSummary(data);
}
