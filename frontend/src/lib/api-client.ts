import { ApiClientError, parseApiError } from "@/lib/api-errors";
import type {
  BootstrapRequest,
  HealthResponse,
  LogoutResponse,
  SessionBootstrapResponse,
  SessionStatusResponse,
} from "@/types/api";

export interface ApiClientConfig {
  getCsrfToken: () => string | null;
  onUnauthorized: () => void;
}

const MUTATING_METHODS = new Set(["POST", "PUT", "PATCH", "DELETE"]);
export const MAX_ARTIFACT_BYTES = 1_048_576;
const SAFE_CSV_FILENAME_RE = /^[a-zA-Z0-9._-]{1,64}\.csv$/;
const WINDOWS_RESERVED_STEMS = new Set([
  "CON",
  "PRN",
  "AUX",
  "NUL",
  "COM1",
  "COM2",
  "COM3",
  "COM4",
  "COM5",
  "COM6",
  "COM7",
  "COM8",
  "COM9",
  "LPT1",
  "LPT2",
  "LPT3",
  "LPT4",
  "LPT5",
  "LPT6",
  "LPT7",
  "LPT8",
  "LPT9",
]);

function validateArtifactFilename(rawName: string): string {
  const trimmed = rawName.trim();
  if (!SAFE_CSV_FILENAME_RE.test(trimmed) || trimmed.includes("..")) {
    throw new ApiClientError({
      status: 502,
      errorCode: "UNSAFE_ARTIFACT_FILENAME",
      message: "Artifact response contained an unsafe filename.",
    });
  }
  const stem = trimmed.slice(0, -4).toUpperCase();
  if (WINDOWS_RESERVED_STEMS.has(stem)) {
    throw new ApiClientError({
      status: 502,
      errorCode: "UNSAFE_ARTIFACT_FILENAME",
      message: "Artifact response contained a reserved filename.",
    });
  }
  return trimmed;
}

export class ManoraxApiClient {
  private readonly getCsrfToken: () => string | null;
  private readonly onUnauthorized: () => void;

  constructor(config: ApiClientConfig) {
    this.getCsrfToken = config.getCsrfToken;
    this.onUnauthorized = config.onUnauthorized;
  }

  async requestWithStatus<TResponse>(
    path: string,
    options: {
      method?: "GET" | "POST" | "PUT" | "PATCH" | "DELETE";
      body?: unknown;
      signal?: AbortSignal;
      skipUnauthorizedHandler?: boolean;
      requireCsrf?: boolean;
    } = {},
  ): Promise<{ data: TResponse; status: number }> {
    if (!path.startsWith("/api/v1/")) {
      throw new ApiClientError({
        status: 400,
        errorCode: "INVALID_API_PATH",
        message: "API client only permits relative /api/v1/ requests.",
      });
    }

    const method = options.method ?? "GET";
    const headers = new Headers();
    headers.set("Accept", "application/json");

    if (options.body !== undefined) {
      headers.set("Content-Type", "application/json");
    }

    const needsCsrf = options.requireCsrf ?? MUTATING_METHODS.has(method);
    if (needsCsrf) {
      const csrf = this.getCsrfToken();
      if (csrf) {
        headers.set("X-CSRF-Token", csrf);
      }
    }

    let response: Response;
    try {
      response = await fetch(path, {
        method,
        headers,
        credentials: "same-origin",
        body: options.body !== undefined ? JSON.stringify(options.body) : undefined,
        signal: options.signal,
      });
    } catch (err) {
      if (err instanceof DOMException && err.name === "AbortError") {
        throw err;
      }
      throw new ApiClientError({
        status: 0,
        errorCode: "BACKEND_UNAVAILABLE",
        message: "Unable to reach the local MANORAX backend.",
      });
    }

    if (!response.ok) {
      const apiErr = await parseApiError(response);
      if (response.status === 401 && !options.skipUnauthorizedHandler) {
        this.onUnauthorized();
      }
      throw apiErr;
    }

    return {
      data: (await response.json()) as TResponse,
      status: response.status,
    };
  }

  async request<TResponse>(
    path: string,
    options: {
      method?: "GET" | "POST" | "PUT" | "PATCH" | "DELETE";
      body?: unknown;
      signal?: AbortSignal;
      skipUnauthorizedHandler?: boolean;
      requireCsrf?: boolean;
    } = {},
  ): Promise<TResponse> {
    const result = await this.requestWithStatus<TResponse>(path, options);
    return result.data;
  }

  async requestBinary(
    path: string,
    options: {
      signal?: AbortSignal;
      skipUnauthorizedHandler?: boolean;
      fallbackFilename?: string;
      maxBytes?: number;
    } = {},
  ): Promise<{ blob: Blob; filename: string; contentType: string }> {
    const maxBytes = options.maxBytes ?? MAX_ARTIFACT_BYTES;
    if (!path.startsWith("/api/v1/")) {
      throw new ApiClientError({
        status: 400,
        errorCode: "INVALID_API_PATH",
        message: "API client only permits relative /api/v1/ requests.",
      });
    }

    let response: Response;
    try {
      response = await fetch(path, {
        method: "GET",
        credentials: "same-origin",
        signal: options.signal,
      });
    } catch (err) {
      if (err instanceof DOMException && err.name === "AbortError") {
        throw err;
      }
      throw new ApiClientError({
        status: 0,
        errorCode: "BACKEND_UNAVAILABLE",
        message: "Unable to reach the local MANORAX backend.",
      });
    }

    if (!response.ok) {
      const apiErr = await parseApiError(response);
      if (response.status === 401 && !options.skipUnauthorizedHandler) {
        this.onUnauthorized();
      }
      throw apiErr;
    }

    const contentType = response.headers.get("Content-Type") ?? "";
    const mediaType = contentType.split(";")[0]?.trim().toLowerCase() ?? "";
    if (mediaType !== "text/csv") {
      await response.body?.cancel().catch(() => undefined);
      throw new ApiClientError({
        status: 415,
        errorCode: "UNSUPPORTED_ARTIFACT_TYPE",
        message: "Artifact response did not declare an authorized text/csv media type.",
      });
    }

    const contentLengthHeader = response.headers.get("Content-Length");
    if (contentLengthHeader !== null) {
      const trimmedLen = contentLengthHeader.trim();
      if (!/^\d+$/.test(trimmedLen)) {
        await response.body?.cancel().catch(() => undefined);
        throw new ApiClientError({
          status: 502,
          errorCode: "INVALID_CONTENT_LENGTH",
          message: "Artifact response declared an invalid Content-Length.",
        });
      }
      const parsedLength = Number(trimmedLen);
      if (!Number.isSafeInteger(parsedLength) || parsedLength > maxBytes) {
        await response.body?.cancel().catch(() => undefined);
        throw new ApiClientError({
          status: 413,
          errorCode: "ARTIFACT_TOO_LARGE",
          message: `Artifact exceeds the ${maxBytes} byte client download limit.`,
        });
      }
    }

    const disposition = response.headers.get("Content-Disposition") ?? "";
    const quotedMatch = /filename="([^"]+)"/i.exec(disposition);
    const bareMatch = quotedMatch ? null : /filename=([^;\s]+)/i.exec(disposition);
    const rawFilename = quotedMatch?.[1] ?? bareMatch?.[1] ?? options.fallbackFilename ?? "artifact.csv";
    const filename = validateArtifactFilename(rawFilename);

    if (!response.body || typeof response.body.getReader !== "function") {
      throw new ApiClientError({
        status: 502,
        errorCode: "UNSUPPORTED_STREAMING_RESPONSE",
        message: "Bounded binary streaming reader is unavailable for artifact download.",
      });
    }

    const reader = response.body.getReader();
    const chunks: Uint8Array<ArrayBuffer>[] = [];
    let receivedBytes = 0;

    const onAbort = () => {
      void reader.cancel().catch(() => undefined);
    };
    options.signal?.addEventListener("abort", onAbort, { once: true });

    try {
      while (true) {
        if (options.signal?.aborted) {
          await reader.cancel().catch(() => undefined);
          throw new DOMException("Aborted", "AbortError");
        }
        const { done, value } = await reader.read();
        if (done) {
          break;
        }
        if (!ArrayBuffer.isView(value)) {
          await reader.cancel().catch(() => undefined);
          throw new ApiClientError({
            status: 502,
            errorCode: "INVALID_BINARY_CHUNK",
            message: "Artifact stream produced an invalid binary chunk.",
          });
        }
        const chunkBytes = new Uint8Array(value.buffer, value.byteOffset, value.byteLength);
        if (receivedBytes + chunkBytes.byteLength > maxBytes) {
          await reader.cancel().catch(() => undefined);
          throw new ApiClientError({
            status: 413,
            errorCode: "ARTIFACT_TOO_LARGE",
            message: `Artifact stream exceeded the ${maxBytes} byte client download limit.`,
          });
        }
        const copy = new Uint8Array(new ArrayBuffer(chunkBytes.byteLength));
        copy.set(chunkBytes);
        chunks.push(copy);
        receivedBytes += copy.byteLength;
      }
    } catch (err) {
      await reader.cancel().catch(() => undefined);
      if (err instanceof DOMException && err.name === "AbortError") {
        throw err;
      }
      if (err instanceof ApiClientError) {
        throw err;
      }
      throw new ApiClientError({
        status: 502,
        errorCode: "ARTIFACT_STREAM_FAILED",
        message: "Failed while reading bounded artifact stream.",
      });
    } finally {
      options.signal?.removeEventListener("abort", onAbort);
      reader.releaseLock();
    }

    const blob = new Blob(chunks, { type: contentType });
    return { blob, filename, contentType };
  }

  getHealth(signal?: AbortSignal): Promise<HealthResponse> {
    return this.request<HealthResponse>("/api/v1/health", {
      method: "GET",
      signal,
      skipUnauthorizedHandler: true,
    });
  }

  bootstrapSession(payload: BootstrapRequest, signal?: AbortSignal): Promise<SessionBootstrapResponse> {
    return this.request<SessionBootstrapResponse>("/api/v1/auth/bootstrap", {
      method: "POST",
      body: payload,
      signal,
      skipUnauthorizedHandler: true,
      requireCsrf: false,
    });
  }

  getSession(signal?: AbortSignal): Promise<SessionStatusResponse> {
    return this.request<SessionStatusResponse>("/api/v1/auth/session", {
      method: "GET",
      signal,
      skipUnauthorizedHandler: true,
    });
  }

  logout(): Promise<LogoutResponse> {
    return this.request<LogoutResponse>("/api/v1/auth/logout", {
      method: "POST",
      requireCsrf: true,
    });
  }
}
