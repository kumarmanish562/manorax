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
    } = {},
  ): Promise<{ blob: Blob; filename: string; contentType: string }> {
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

    const contentLengthHeader = response.headers.get("Content-Length");
    if (contentLengthHeader) {
      const parsedLength = Number(contentLengthHeader);
      if (Number.isFinite(parsedLength) && parsedLength > 10 * 1024 * 1024) {
        throw new ApiClientError({
          status: 413,
          errorCode: "ARTIFACT_TOO_LARGE",
          message: "Artifact exceeds the 10 MB client download limit.",
        });
      }
    }

    const disposition = response.headers.get("Content-Disposition") ?? "";
    const match = /filename="([^"]+)"/.exec(disposition);
    const filename = match?.[1] ?? options.fallbackFilename ?? "artifact.bin";
    const contentType = response.headers.get("Content-Type") ?? "application/octet-stream";
    const blob = await response.blob();
    if (blob.size > 10 * 1024 * 1024) {
      throw new ApiClientError({
        status: 413,
        errorCode: "ARTIFACT_TOO_LARGE",
        message: "Artifact exceeds the 10 MB client download limit.",
      });
    }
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
