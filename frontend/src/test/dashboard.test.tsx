import { render, screen, waitFor } from "@testing-library/react";
import userEvent from "@testing-library/user-event";
import { MemoryRouter } from "react-router-dom";
import { beforeEach, describe, expect, it, vi } from "vitest";
import { AppRoutes } from "@/app/router";
import { AuthProvider } from "@/features/auth/AuthProvider";

function jsonResponse(body: unknown, status = 200): Response {
  return new Response(JSON.stringify(body), {
    status,
    headers: { "Content-Type": "application/json" },
  });
}

function renderDashboard() {
  return render(
    <MemoryRouter initialEntries={["/"]}>
      <AuthProvider>
        <AppRoutes />
      </AuthProvider>
    </MemoryRouter>,
  );
}

describe("MANORAX BUILD-009 Dashboard", () => {
  beforeEach(() => {
    vi.restoreAllMocks();
  });

  it("shows loading state, then renders authoritative metrics, recent workflows, and honest unavailable verified count", async () => {
    let resolveWorkflows!: (resp: Response) => void;

    vi.spyOn(globalThis, "fetch").mockImplementation((input) => {
      const url = String(input);
      if (url === "/api/v1/auth/session") {
        return Promise.resolve(
          jsonResponse({ authenticated: true, csrf_token: "csrf-1", expires_at: "2026-12-23T18:00:00Z" }),
        );
      }
      if (url === "/api/v1/health") {
        return Promise.resolve(jsonResponse({ status: "ok", schema_version: "0.2.0" }));
      }
      if (url.startsWith("/api/v1/workflows?")) {
        return new Promise<Response>((resolve) => {
          resolveWorkflows = resolve;
        });
      }
      if (url.startsWith("/api/v1/runs?")) {
        return Promise.resolve(jsonResponse({ items: [], total: 4, limit: 1, offset: 0 }));
      }
      if (url.startsWith("/api/v1/repair-proposals?")) {
        return Promise.resolve(jsonResponse({ items: [], total: 2, limit: 1, offset: 0 }));
      }
      if (url.startsWith("/api/v1/audit?")) {
        return Promise.resolve(
          jsonResponse({
            items: [
              {
                event_id: 1,
                event_type: "WORKFLOW_IMPORTED",
                workflow_id: "w01-report-download",
                revision_id: "w01-report-download:v1",
                run_id: null,
                proposal_id: null,
                approval_id: null,
                verification_id: null,
                detail: {},
                created_at: "2026-12-23T10:00:00Z",
              },
            ],
            total: 1,
            limit: 5,
            offset: 0,
          }),
        );
      }
      return Promise.resolve(jsonResponse({}, 404));
    });

    renderDashboard();
    expect(await screen.findByLabelText("Loading recent workflows")).toBeInTheDocument();

    resolveWorkflows(
      jsonResponse({
        items: [
          {
            workflow_id: "w01-report-download",
            name: "W-01 Report Download (Sales 2026-11)",
            active_revision_id: "w01-report-download:v1",
            active_version: 1,
            active_lifecycle_status: "ACTIVE",
            created_at: "2026-12-23T10:00:00Z",
          },
        ],
        total: 3,
        limit: 5,
        offset: 0,
      }),
    );

    expect(await screen.findByText("W-01 Report Download (Sales 2026-11)")).toBeInTheDocument();
    expect(screen.getByText("3")).toBeInTheDocument();
    expect(screen.getByText("4")).toBeInTheDocument();
    expect(screen.getByText("2")).toBeInTheDocument();
    expect(screen.getByText("Unavailable")).toBeInTheDocument();
    expect(screen.getByText(/Global verification total is not exposed/i)).toBeInTheDocument();
    expect(screen.getByText("WORKFLOW_IMPORTED")).toBeInTheDocument();
  });

  it("distinguishes failed metric endpoints from zero and renders empty state when zero workflows exist", async () => {
    const user = userEvent.setup();
    let failWorkflows = true;

    vi.spyOn(globalThis, "fetch").mockImplementation(async (input) => {
      const url = String(input);
      if (url === "/api/v1/auth/session") {
        return jsonResponse({ authenticated: true, csrf_token: "csrf-1", expires_at: "2026-12-23T18:00:00Z" });
      }
      if (url === "/api/v1/health") {
        return jsonResponse({ status: "ok", schema_version: "0.2.0" });
      }
      if (url.startsWith("/api/v1/workflows?")) {
        if (failWorkflows) {
          return jsonResponse({ error_code: "INTERNAL_ERROR", message: "Store temporarily unavailable.", request_id: "r1" }, 500);
        }
        return jsonResponse({ items: [], total: 0, limit: 5, offset: 0 });
      }
      if (url.startsWith("/api/v1/runs?")) {
        return jsonResponse({ error_code: "INTERNAL_ERROR", message: "Runs unavailable.", request_id: "r2" }, 500);
      }
      if (url.startsWith("/api/v1/repair-proposals?")) {
        return jsonResponse({ items: [], total: 0, limit: 1, offset: 0 });
      }
      if (url.startsWith("/api/v1/audit?")) {
        return jsonResponse({ items: [], total: 0, limit: 5, offset: 0 });
      }
      return jsonResponse({}, 404);
    });

    renderDashboard();

    expect(await screen.findByText("Store temporarily unavailable.")).toBeInTheDocument();
    expect(screen.getByText(/Failed to load execution run total/i)).toBeInTheDocument();

    failWorkflows = false;
    await user.click(screen.getAllByRole("button", { name: /Retry/i })[0]);

    expect(await screen.findByText(/No workflows imported yet/i)).toBeInTheDocument();
  });

  it("handles 401 session expiry during dashboard fetch and clears sensitive state on logout", async () => {
    const user = userEvent.setup();
    let return401OnWorkflows = false;

    vi.spyOn(globalThis, "fetch").mockImplementation(async (input) => {
      const url = String(input);
      if (url === "/api/v1/auth/session") {
        return jsonResponse({ authenticated: true, csrf_token: "csrf-1", expires_at: "2026-12-23T18:00:00Z" });
      }
      if (url === "/api/v1/health") {
        return jsonResponse({ status: "ok", schema_version: "0.2.0" });
      }
      if (url.startsWith("/api/v1/workflows?")) {
        if (return401OnWorkflows) {
          return jsonResponse({ error_code: "AUTHORIZATION_FAILED", message: "Session expired.", request_id: "r3" }, 401);
        }
        return jsonResponse({
          items: [
            {
              workflow_id: "w01-report-download",
              name: "W-01 Report Download (Sales 2026-11)",
              active_revision_id: "w01-report-download:v1",
              active_version: 1,
              active_lifecycle_status: "ACTIVE",
              created_at: "2026-12-23T10:00:00Z",
            },
          ],
          total: 1,
          limit: 5,
          offset: 0,
        });
      }
      if (url.startsWith("/api/v1/runs?") || url.startsWith("/api/v1/repair-proposals?") || url.startsWith("/api/v1/audit?")) {
        return jsonResponse({ items: [], total: 0, limit: 5, offset: 0 });
      }
      if (url === "/api/v1/auth/logout") {
        return jsonResponse({ status: "invalidated" });
      }
      return jsonResponse({}, 404);
    });

    renderDashboard();
    expect(await screen.findByText("W-01 Report Download (Sales 2026-11)")).toBeInTheDocument();

    return401OnWorkflows = true;
    await user.click(screen.getByRole("button", { name: /^Refresh$/i }));

    await waitFor(() => {
      expect(screen.getByText(/Local Owner Authentication/i)).toBeInTheDocument();
    });
    expect(screen.queryByText("W-01 Report Download (Sales 2026-11)")).not.toBeInTheDocument();
  });
});
