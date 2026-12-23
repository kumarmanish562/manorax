import { ApiClientError } from "@/lib/api-errors";
import type { ManoraxApiClient } from "@/lib/api-client";
import type { VerificationDetailResponse } from "@/features/verification/verification-types";

function assertVerificationDetail(data: VerificationDetailResponse): VerificationDetailResponse {
  if (
    !data ||
    typeof data !== "object" ||
    typeof data.verification_id !== "string" ||
    typeof data.run_id !== "string" ||
    typeof data.status !== "string" ||
    !Array.isArray(data.checks)
  ) {
    throw new ApiClientError({
      status: 500,
      errorCode: "INVALID_RESPONSE",
      message: "Unexpected verification response from backend.",
    });
  }
  return data;
}

export async function verifyRunOutcome(
  client: ManoraxApiClient,
  runId: string,
  signal?: AbortSignal,
): Promise<{ verification: VerificationDetailResponse; created: boolean }> {
  const res = await client.requestWithStatus<VerificationDetailResponse>(
    `/api/v1/runs/${encodeURIComponent(runId)}/verify`,
    {
      method: "POST",
      requireCsrf: true,
      signal,
    },
  );
  return {
    verification: assertVerificationDetail(res.data),
    created: res.status === 201,
  };
}

export async function getRunVerification(
  client: ManoraxApiClient,
  runId: string,
  signal?: AbortSignal,
): Promise<VerificationDetailResponse | null> {
  try {
    const data = await client.request<VerificationDetailResponse>(
      `/api/v1/runs/${encodeURIComponent(runId)}/verification`,
      { signal },
    );
    return assertVerificationDetail(data);
  } catch (err) {
    if (err instanceof ApiClientError && err.status === 404) {
      return null;
    }
    throw err;
  }
}
