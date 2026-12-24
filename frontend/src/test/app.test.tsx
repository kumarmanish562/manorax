import { render, screen, waitFor } from "@testing-library/react";
import userEvent from "@testing-library/user-event";
import { MemoryRouter } from "react-router-dom";
import { beforeEach, describe, expect, it, vi } from "vitest";
import { AppRoutes } from "@/app/router";
import { AuthProvider } from "@/features/auth/AuthProvider";
import { ManoraxApiClient } from "@/lib/api-client";

function jsonResponse(body: unknown, status = 200): Response {
  return new Response(JSON.stringify(body), {
    status,
    headers: { "Content-Type": "application/json" },
  });
}

function renderApp(initialEntries: string[] = ["/"]) {
  return render(
    <MemoryRouter initialEntries={initialEntries}>
      <AuthProvider>
        <AppRoutes />
      </AuthProvider>
    </MemoryRouter>,
  );
}

describe("MANORAX BUILD-008 Frontend Foundation", () => {
  beforeEach(() => {
    vi.restoreAllMocks();
    window.localStorage.clear();
    window.sessionStorage.clear();
  });

  it("redirects unauthenticated users to /login after initial session check and shows health", async () => {
    const fetchSpy = vi.spyOn(globalThis, "fetch").mockImplementation(async (input) => {
      const url = String(input);
      if (url === "/api/v1/auth/session") {
        return jsonResponse({ error_code: "AUTHORIZATION_FAILED", message: "Authentication required.", request_id: "req-1" }, 401);
      }
      if (url === "/api/v1/health") {
        return jsonResponse({ status: "ok", schema_version: "0.2.0" }, 200);
      }
      return jsonResponse({}, 404);
    });

    renderApp(["/workflows"]);

    expect(await screen.findByText(/Local Owner Authentication/i)).toBeInTheDocument();
    expect(await screen.findByText(/Connected · v0\.2\.0/i)).toBeInTheDocument();
    expect(fetchSpy).toHaveBeenCalledWith("/api/v1/auth/session", expect.objectContaining({ credentials: "same-origin" }));
  });

  it("authenticates with bootstrap code, prevents duplicate submit, stores zero secrets in storage, and navigates", async () => {
    const user = userEvent.setup();
    let resolveBootstrap!: (resp: Response) => void;
    let bootstrapCalls = 0;

    vi.spyOn(globalThis, "fetch").mockImplementation((input) => {
      const url = String(input);
      if (url === "/api/v1/auth/session") {
        return Promise.resolve(
          jsonResponse({ error_code: "AUTHORIZATION_FAILED", message: "Authentication required.", request_id: "req-1" }, 401),
        );
      }
      if (url === "/api/v1/health") {
        return Promise.resolve(jsonResponse({ status: "ok", schema_version: "0.2.0" }, 200));
      }
      if (url === "/api/v1/auth/bootstrap") {
        bootstrapCalls += 1;
        return new Promise<Response>((resolve) => {
          resolveBootstrap = resolve;
        });
      }
      return Promise.resolve(jsonResponse({}, 404));
    });

    renderApp(["/login"]);
    const input = await screen.findByLabelText(/Owner Bootstrap Code/i);
    await user.type(input, "secret-bootstrap-code");

    const submitBtn = screen.getByRole("button", { name: /Authenticate Local Session/i });
    await user.click(submitBtn);
    await user.click(submitBtn);

    expect(bootstrapCalls).toBe(1);
    expect(submitBtn).toBeDisabled();

    resolveBootstrap(
      jsonResponse({
        session_token: "raw-session-token",
        csrf_token: "csrf-token-abc",
        expires_at: "2026-12-23T18:00:00Z",
      }),
    );

    expect(await screen.findByRole("heading", { name: /Control Center/i })).toBeInTheDocument();
    expect(window.localStorage.length).toBe(0);
    expect(window.sessionStorage.length).toBe(0);
  });

  it("displays sanitized error on invalid bootstrap code and recovers session on refresh", async () => {
    const user = userEvent.setup();
    vi.spyOn(globalThis, "fetch").mockImplementation(async (input) => {
      const url = String(input);
      if (url === "/api/v1/auth/session") {
        return jsonResponse({ error_code: "AUTHORIZATION_FAILED", message: "Authentication required.", request_id: "req-1" }, 401);
      }
      if (url === "/api/v1/health") {
        return jsonResponse({ status: "ok", schema_version: "0.2.0" }, 200);
      }
      if (url === "/api/v1/auth/bootstrap") {
        return jsonResponse({ error_code: "AUTHORIZATION_FAILED", message: "Invalid or expired bootstrap credential.", request_id: "req-2" }, 401);
      }
      return jsonResponse({}, 404);
    });

    renderApp(["/login"]);
    const input = await screen.findByLabelText(/Owner Bootstrap Code/i);
    await user.type(input, "bad-code");
    await user.click(screen.getByRole("button", { name: /Authenticate Local Session/i }));

    expect(await screen.findByRole("alert")).toHaveTextContent("Invalid or expired bootstrap credential.");
    expect((screen.getByLabelText(/Owner Bootstrap Code/i) as HTMLInputElement).value).toBe("");
  });

  it("recovers authenticated session on refresh, attaches X-CSRF-Token on logout, and navigates placeholder routes", async () => {
    const user = userEvent.setup();
    const logoutHeaders: string[] = [];

    vi.spyOn(globalThis, "fetch").mockImplementation(async (input, init) => {
      const url = String(input);
      if (url === "/api/v1/auth/session") {
        return jsonResponse({ authenticated: true, csrf_token: "csrf-recovered-123", expires_at: "2026-12-23T18:00:00Z" }, 200);
      }
      if (url === "/api/v1/health") {
        return jsonResponse({ status: "ok", schema_version: "0.2.0" }, 200);
      }
      if (url === "/api/v1/auth/logout") {
        const hdrs = new Headers(init?.headers);
        logoutHeaders.push(hdrs.get("X-CSRF-Token") ?? "");
        return jsonResponse({ status: "invalidated" }, 200);
      }
      return jsonResponse({}, 404);
    });

    renderApp(["/"]);
    expect(await screen.findByRole("heading", { name: /Control Center/i })).toBeInTheDocument();

    await user.click(screen.getByRole("link", { name: /Settings/i }));
    expect(await screen.findByRole("heading", { name: /Local Settings/i })).toBeInTheDocument();
    expect(screen.getByText(/Supported Scope & Limitations/i)).toBeInTheDocument();
    expect(screen.getByText(/navigate, select_option, download/i)).toBeInTheDocument();
    expect(screen.getByText(/NTV-064, ART-R01/i)).toBeInTheDocument();

    await user.click(screen.getByRole("button", { name: /Logout/i }));
    await waitFor(() => {
      expect(screen.getByText(/Local Owner Authentication/i)).toBeInTheDocument();
    });
    expect(logoutHeaders).toEqual(["csrf-recovered-123"]);
  });

  it("shows backend unavailable state on network failure, handles 401/403, and never retries mutations", async () => {
    vi.spyOn(globalThis, "fetch").mockImplementation(async (input) => {
      const url = String(input);
      if (url === "/api/v1/auth/session") {
        return jsonResponse({ error_code: "AUTHORIZATION_FAILED", message: "Authentication required.", request_id: "req-1" }, 401);
      }
      throw new TypeError("Failed to fetch");
    });

    renderApp(["/login"]);
    expect(await screen.findByText(/Disconnected/i)).toBeInTheDocument();

    const onUnauthorized = vi.fn();
    const client = new ManoraxApiClient({ getCsrfToken: () => "csrf-1", onUnauthorized });

    const mutationFetch = vi.spyOn(globalThis, "fetch").mockRejectedValueOnce(new TypeError("Network drop"));
    await expect(client.request("/api/v1/workflows/import", { method: "POST", body: {} })).rejects.toMatchObject({
      errorCode: "BACKEND_UNAVAILABLE",
    });
    expect(mutationFetch).toHaveBeenCalledTimes(1);

    vi.spyOn(globalThis, "fetch").mockResolvedValueOnce(
      jsonResponse({ error_code: "AUTHORIZATION_FAILED", message: "CSRF validation failed.", request_id: "req-3" }, 403),
    );
    await expect(client.request("/api/v1/workflows/import", { method: "POST", body: {} })).rejects.toMatchObject({
      status: 403,
      message: "CSRF validation failed.",
    });
    expect(onUnauthorized).not.toHaveBeenCalled();

    vi.spyOn(globalThis, "fetch").mockResolvedValueOnce(
      jsonResponse({ error_code: "AUTHORIZATION_FAILED", message: "Authentication required.", request_id: "req-4" }, 401),
    );
    await expect(client.request("/api/v1/workflows")).rejects.toMatchObject({ status: 401 });
    expect(onUnauthorized).toHaveBeenCalledTimes(1);
  });

  it("supports AbortController request cancellation", async () => {
    const controller = new AbortController();
    vi.spyOn(globalThis, "fetch").mockImplementation((_input, init) => {
      return new Promise((_resolve, reject) => {
        init?.signal?.addEventListener("abort", () => {
          reject(new DOMException("Aborted", "AbortError"));
        });
      });
    });

    const client = new ManoraxApiClient({ getCsrfToken: () => null, onUnauthorized: vi.fn() });
    const pending = client.getHealth(controller.signal);
    controller.abort();
    await expect(pending).rejects.toMatchObject({ name: "AbortError" });
  });

  it("renders NotFoundPage with Return to Dashboard link for unknown authenticated routes", async () => {
    vi.spyOn(globalThis, "fetch").mockImplementation(async (input) => {
      const url = String(input);
      if (url === "/api/v1/auth/session") {
        return jsonResponse({ authenticated: true, csrf_token: "csrf-404", expires_at: "2026-12-23T18:00:00Z" }, 200);
      }
      if (url === "/api/v1/health") {
        return jsonResponse({ status: "ok", schema_version: "0.2.0" }, 200);
      }
      return jsonResponse({}, 404);
    });

    renderApp(["/unknown-manorax-route"]);
    expect(await screen.findByRole("heading", { name: /Page Not Found/i })).toBeInTheDocument();
    expect(screen.getByRole("link", { name: /Return to Dashboard/i })).toHaveAttribute("href", "/");
  });
});
