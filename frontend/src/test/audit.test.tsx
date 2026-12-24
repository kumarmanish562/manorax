import { render, screen } from "@testing-library/react";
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

function renderAt(path: string) {
  return render(
    <MemoryRouter initialEntries={[path]}>
      <AuthProvider>
        <AppRoutes />
      </AuthProvider>
    </MemoryRouter>,
  );
}

describe("MANORAX BUILD-011 Audit History UI", () => {
  beforeEach(() => {
    vi.restoreAllMocks();
  });

  it("renders audit events, supports server-side filters, pagination, and safe detail inspection", async () => {
    const user = userEvent.setup();
    const requestedUrls: string[] = [];

    vi.spyOn(globalThis, "fetch").mockImplementation(async (input) => {
      const url = String(input);
      requestedUrls.push(url);
      if (url === "/api/v1/auth/session") {
        return jsonResponse({ authenticated: true, csrf_token: "csrf-aud", expires_at: "2026-12-23T18:00:00Z" });
      }
      if (url === "/api/v1/health") {
        return jsonResponse({ status: "ok", schema_version: "0.2.0" });
      }
      if (url.startsWith("/api/v1/audit?")) {
        return jsonResponse({
          items: [
            {
              event_id: 10,
              event_type: "REVISION_PROMOTED",
              workflow_id: "w01-report-download",
              revision_id: "w01-report-download:v2",
              run_id: null,
              proposal_id: null,
              approval_id: null,
              verification_id: "ver-1",
              detail: { note: "<script>alert(1)</script>" },
              created_at: "2026-12-23T10:10:00Z",
            },
          ],
          total: 1,
          limit: 20,
          offset: 0,
        });
      }
      return jsonResponse({}, 404);
    });

    renderAt("/audit");
    expect(await screen.findByText("REVISION_PROMOTED")).toBeInTheDocument();

    await user.click(screen.getByRole("button", { name: /Inspect detail/i }));
    expect(await screen.findByText(/<script>alert\(1\)<\/script>/i)).toBeInTheDocument();
    expect(document.querySelector("script")).toBeNull();

    await user.type(screen.getByLabelText(/Event Type/i), "revision_promoted");
    await user.click(screen.getByRole("button", { name: /Apply filters/i }));
    expect(requestedUrls).toContain("/api/v1/audit?limit=20&offset=0&event_type=REVISION_PROMOTED");
  });
});
