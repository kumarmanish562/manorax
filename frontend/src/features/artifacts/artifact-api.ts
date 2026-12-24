import { ApiClientError } from "@/lib/api-errors";
import type { ManoraxApiClient } from "@/lib/api-client";
import type { ArtifactListResponse } from "@/features/artifacts/artifact-types";

export async function listRunArtifacts(
  client: ManoraxApiClient,
  runId: string,
  signal?: AbortSignal,
): Promise<ArtifactListResponse> {
  const data = await client.request<ArtifactListResponse>(
    `/api/v1/runs/${encodeURIComponent(runId)}/artifacts`,
    { signal },
  );
  if (!data || typeof data !== "object" || !Array.isArray(data.items) || typeof data.total !== "number") {
    throw new ApiClientError({
      status: 500,
      errorCode: "INVALID_RESPONSE",
      message: "Unexpected artifact list response from backend.",
    });
  }
  return data;
}

export async function downloadRunArtifact(
  client: ManoraxApiClient,
  runId: string,
  artifactId: string,
  fallbackFilename: string,
  signal?: AbortSignal,
): Promise<{ blob: Blob; filename: string; contentType: string }> {
  return client.requestBinary(
    `/api/v1/runs/${encodeURIComponent(runId)}/artifacts/${encodeURIComponent(artifactId)}`,
    { signal, fallbackFilename },
  );
}
