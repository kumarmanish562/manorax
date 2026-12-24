import type { ApiErrorEnvelope } from "@/types/api";

export class ApiClientError extends Error {
  readonly status: number;
  readonly errorCode: string;
  readonly requestId?: string;
  readonly details?: string[];

  constructor(params: {
    status: number;
    errorCode: string;
    message: string;
    requestId?: string;
    details?: string[];
  }) {
    super(params.message);
    this.name = "ApiClientError";
    this.status = params.status;
    this.errorCode = params.errorCode;
    this.requestId = params.requestId;
    this.details = params.details;
  }
}

export function isApiClientError(err: unknown): err is ApiClientError {
  return err instanceof ApiClientError;
}

export async function parseApiError(response: Response): Promise<ApiClientError> {
  const fallbackMessage =
    response.status >= 500
      ? "The local MANORAX backend encountered an unexpected error."
      : `Request rejected with status ${response.status}.`;

  try {
    const parsed = (await response.json()) as Partial<ApiErrorEnvelope>;
    return new ApiClientError({
      status: response.status,
      errorCode: typeof parsed.error_code === "string" ? parsed.error_code : "HTTP_ERROR",
      message: typeof parsed.message === "string" ? parsed.message : fallbackMessage,
      requestId: typeof parsed.request_id === "string" ? parsed.request_id : undefined,
      details: Array.isArray(parsed.details)
        ? parsed.details.filter((d): d is string => typeof d === "string")
        : undefined,
    });
  } catch {
    return new ApiClientError({
      status: response.status,
      errorCode: "HTTP_ERROR",
      message: fallbackMessage,
    });
  }
}
