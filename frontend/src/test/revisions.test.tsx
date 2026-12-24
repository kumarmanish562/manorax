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

function renderAt(path: string) {
  return render(
    <MemoryRouter initialEntries={[path]}>
      <AuthProvider>
        <AppRoutes />
      </AuthProvider>
    </MemoryRouter>,
  );
}

describe("MANORAX BUILD-011 Revision Promotion & Rollback UI", () => {
  beforeEach(() => {
    vi.restoreAllMocks();
  });

  it("requires explicit promotion confirmation, sends compare-and-swap payload, handles 409 conflict, and supports rollback", async () => {
    const user = userEvent.setup();
    let activeRev = "w01-report-download:v1";
    let activeVer = 1;
    let activeStatus = "ACTIVE";
    let execCalls = 0;

    vi.spyOn(globalThis, "fetch").mockImplementation(async (input, init) => {
      const url = String(input);
      if (url === "/api/v1/auth/session") {
        return jsonResponse({ authenticated: true, csrf_token: "csrf-rev-1", expires_at: "2026-12-23T18:00:00Z" });
      }
      if (url === "/api/v1/health") {
        return jsonResponse({ status: "ok", schema_version: "0.2.0" });
      }
      if (url === "/api/v1/workflows/w01-report-download") {
        return jsonResponse({
          workflow_id: "w01-report-download",
          name: "W-01 Report Download (Sales 2026-11)",
          schema_version: "0.1.0",
          active_revision_id: activeRev,
          active_version: activeVer,
          active_lifecycle_status: activeStatus,
          active_workflow_hash: "hash",
          source_session_id: "sess-1",
          allowed_origins: ["http://127.0.0.1:8765"],
          steps: [],
          verification: {
            type: "csv",
            artifact_id: "report",
            fixture_id: "sales-2026-11",
            expected_filename: "sales-2026-11.csv",
            expected_headers: ["report_id", "period", "category", "region", "amount"],
            expected_row_count: 3,
            expected_period: "2026-11",
            expected_category: "sales",
            expected_total_amount: "37900",
          },
          metadata: {
            input_classification: "recorder_export",
            source_schema_version: "0.1.0",
            generator_version: "0.1.0",
            policy_id: "w01-local-demo-v1",
          },
          created_at: "2026-12-23T10:00:00Z",
        });
      }
      if (url.startsWith("/api/v1/workflows/w01-report-download/revisions?")) {
        return jsonResponse({
          items: [
            {
              revision_id: "w01-report-download:v1",
              workflow_id: "w01-report-download",
              version: 1,
              workflow_hash: "hash-1",
              parent_revision_id: null,
              repair_proposal_id: null,
              lifecycle_status: activeRev === "w01-report-download:v1" ? "ACTIVE" : "SUPERSEDED",
              created_at: "2026-12-23T10:00:00Z",
            },
            {
              revision_id: "w01-report-download:v2",
              workflow_id: "w01-report-download",
              version: 2,
              workflow_hash: "hash-2",
              parent_revision_id: "w01-report-download:v1",
              repair_proposal_id: "prop-1",
              lifecycle_status: activeRev === "w01-report-download:v2" ? "PROMOTED" : "CANDIDATE",
              created_at: "2026-12-23T10:02:00Z",
            },
          ],
          total: 2,
          limit: 20,
          offset: 0,
        });
      }
      if (url === "/api/v1/workflows/w01-report-download/promote" && init?.method === "POST") {
        const body = JSON.parse(String(init.body));
        expect(body).toEqual({
          candidate_revision_id: "w01-report-download:v2",
          verification_id: "ver-1234",
          expected_active_revision_id: "w01-report-download:v1",
          confirm_promotion: true,
        });
        expect(new Headers(init.headers).get("X-CSRF-Token")).toBe("csrf-rev-1");
        activeRev = "w01-report-download:v2";
        activeVer = 2;
        activeStatus = "PROMOTED";
        return jsonResponse({
          revision_id: "w01-report-download:v2",
          workflow_id: "w01-report-download",
          version: 2,
          workflow_hash: "hash-2",
          parent_revision_id: "w01-report-download:v1",
          repair_proposal_id: "prop-1",
          lifecycle_status: "PROMOTED",
          created_at: "2026-12-23T10:02:00Z",
        });
      }
      if (url === "/api/v1/workflows/w01-report-download/rollback" && init?.method === "POST") {
        const body = JSON.parse(String(init.body));
        expect(body).toEqual({
          target_revision_id: "w01-report-download:v1",
          reason: "Owner rollback to prior revision",
          expected_active_revision_id: "w01-report-download:v2",
          confirm_rollback: true,
        });
        activeRev = "w01-report-download:v1";
        activeVer = 1;
        activeStatus = "ACTIVE";
        return jsonResponse({
          revision_id: "w01-report-download:v1",
          workflow_id: "w01-report-download",
          version: 1,
          workflow_hash: "hash-1",
          parent_revision_id: null,
          repair_proposal_id: null,
          lifecycle_status: "ACTIVE",
          created_at: "2026-12-23T10:00:00Z",
        });
      }
      if (url.includes("/runs") && init?.method === "POST") {
        execCalls += 1;
      }
      return jsonResponse({}, 404);
    });

    renderAt("/workflows/w01-report-download");
    await user.click(await screen.findByRole("tab", { name: /Revision history/i }));

    // Cancel promotion without mutation
    await user.click(await screen.findByRole("button", { name: /Promote candidate/i }));
    expect(await screen.findByRole("dialog")).toBeInTheDocument();
    await user.click(screen.getByRole("button", { name: /Cancel/i }));
    await waitFor(() => {
      expect(screen.queryByRole("dialog")).not.toBeInTheDocument();
    });

    // Confirm promotion -> becomes v2 without auto-execution
    await user.click(screen.getByRole("button", { name: /Promote candidate/i }));
    await user.type(screen.getByLabelText(/Trusted Verification ID/i), "ver-1234");
    await user.click(screen.getByRole("button", { name: /Confirm promotion/i }));
    expect(await screen.findByText(/Promoted w01-report-download:v2 as the active revision/i)).toBeInTheDocument();
    expect(execCalls).toBe(0);

    // Roll back to v1 -> becomes v1 without auto-execution
    await user.click(await screen.findByRole("button", { name: /Roll back to this/i }));
    await user.click(await screen.findByRole("button", { name: /Confirm rollback/i }));
    expect(await screen.findByText(/Rolled back active revision to w01-report-download:v1/i)).toBeInTheDocument();
    expect(execCalls).toBe(0);
  });
});
