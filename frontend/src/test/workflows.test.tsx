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

describe("MANORAX BUILD-009 Workflows & Revisions", () => {
  beforeEach(() => {
    vi.restoreAllMocks();
  });

  it("renders workflow list, honest current-page filter, and bounded pagination", async () => {
    const user = userEvent.setup();
    const requestedUrls: string[] = [];

    vi.spyOn(globalThis, "fetch").mockImplementation(async (input) => {
      const url = String(input);
      requestedUrls.push(url);
      if (url === "/api/v1/auth/session") {
        return jsonResponse({ authenticated: true, csrf_token: "csrf-1", expires_at: "2026-12-23T18:00:00Z" });
      }
      if (url === "/api/v1/health") {
        return jsonResponse({ status: "ok", schema_version: "0.2.0" });
      }
      if (url === "/api/v1/workflows?limit=20&offset=0") {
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
            {
              workflow_id: "w02-other",
              name: "Other Workflow",
              active_revision_id: "w02-other:v1",
              active_version: 1,
              active_lifecycle_status: "ACTIVE",
              created_at: "2026-12-23T10:05:00Z",
            },
          ],
          total: 25,
          limit: 20,
          offset: 0,
        });
      }
      if (url === "/api/v1/workflows?limit=20&offset=20") {
        return jsonResponse({
          items: [
            {
              workflow_id: "w21-page-two",
              name: "Page Two Workflow",
              active_revision_id: "w21-page-two:v1",
              active_version: 1,
              active_lifecycle_status: "ACTIVE",
              created_at: "2026-12-23T10:10:00Z",
            },
          ],
          total: 25,
          limit: 20,
          offset: 20,
        });
      }
      return jsonResponse({}, 404);
    });

    renderAt("/workflows");

    expect(await screen.findByText("W-01 Report Download (Sales 2026-11)")).toBeInTheDocument();
    expect(screen.getByText(/applies to the current page only/i)).toBeInTheDocument();

    const filterInput = screen.getByLabelText(/Filter current page/i);
    await user.type(filterInput, "w01");
    expect(screen.queryByText("Other Workflow")).not.toBeInTheDocument();
    expect(screen.getByText(/Showing 1 matching of 2 on this page/i)).toBeInTheDocument();

    await user.clear(filterInput);
    await user.click(screen.getByRole("button", { name: /Next/i }));

    expect(await screen.findByText("Page Two Workflow")).toBeInTheDocument();
    expect(requestedUrls).toContain("/api/v1/workflows?limit=20&offset=20");
  });

  it("renders workflow detail, ordered steps, untrusted text safely, revision history, revision detail, and 404 handling", async () => {
    const user = userEvent.setup();

    vi.spyOn(globalThis, "fetch").mockImplementation(async (input) => {
      const url = String(input);
      if (url === "/api/v1/auth/session") {
        return jsonResponse({ authenticated: true, csrf_token: "csrf-1", expires_at: "2026-12-23T18:00:00Z" });
      }
      if (url === "/api/v1/health") {
        return jsonResponse({ status: "ok", schema_version: "0.2.0" });
      }
      if (url === "/api/v1/workflows/missing-wf") {
        return jsonResponse({ error_code: "NOT_FOUND", message: "Workflow not found.", request_id: "r404" }, 404);
      }
      if (url === "/api/v1/workflows/w01-report-download") {
        return jsonResponse({
          workflow_id: "w01-report-download",
          name: "W-01 <script>alert(1)</script> Report",
          schema_version: "0.1.0",
          active_revision_id: "w01-report-download:v1",
          active_version: 1,
          active_lifecycle_status: "ACTIVE",
          active_workflow_hash: "9b7dd2884954985b0bc82c84f13fc8fdc4225ce5c7457221b46f969a235da9a4",
          source_session_id: "w01-demo-session-001",
          allowed_origins: ["http://127.0.0.1:8765"],
          steps: [
            { id: "step-1", action: "navigate", url: "http://127.0.0.1:8765/reports?variant=v1", locator: null, value: null, artifact_id: null, source_event_ids: ["evt-0001"] },
            { id: "step-2", action: "select_option", url: null, locator: "#report-period", value: "2026-11", artifact_id: null, source_event_ids: ["evt-0002"] },
            { id: "step-3", action: "select_option", url: null, locator: "#report-type", value: "sales", artifact_id: null, source_event_ids: ["evt-0003"] },
            { id: "step-4", action: "download", url: null, locator: "#export-csv", value: null, artifact_id: "report", source_event_ids: ["evt-0004"] },
          ],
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
      if (url === "/api/v1/workflows/w01-report-download/revisions?limit=20&offset=0") {
        return jsonResponse({
          items: [
            {
              revision_id: "w01-report-download:v1",
              workflow_id: "w01-report-download",
              version: 1,
              workflow_hash: "9b7dd2884954985b0bc82c84f13fc8fdc4225ce5c7457221b46f969a235da9a4",
              parent_revision_id: null,
              repair_proposal_id: null,
              lifecycle_status: "ACTIVE",
              created_at: "2026-12-23T10:00:00Z",
            },
          ],
          total: 1,
          limit: 20,
          offset: 0,
        });
      }
      if (url === "/api/v1/workflows/w01-report-download/revisions/w01-report-download%3Av1") {
        return jsonResponse({
          revision_id: "w01-report-download:v1",
          workflow_id: "w01-report-download",
          version: 1,
          workflow_hash: "9b7dd2884954985b0bc82c84f13fc8fdc4225ce5c7457221b46f969a235da9a4",
          parent_revision_id: null,
          repair_proposal_id: null,
          lifecycle_status: "ACTIVE",
          source_session_id: "w01-demo-session-001",
          allowed_origins: ["http://127.0.0.1:8765"],
          steps: [
            { id: "step-1", action: "navigate", url: "http://127.0.0.1:8765/reports?variant=v1", locator: null, value: null, artifact_id: null, source_event_ids: ["evt-0001"] },
            { id: "step-2", action: "select_option", url: null, locator: "#report-period", value: "2026-11", artifact_id: null, source_event_ids: ["evt-0002"] },
            { id: "step-3", action: "select_option", url: null, locator: "#report-type", value: "sales", artifact_id: null, source_event_ids: ["evt-0003"] },
            { id: "step-4", action: "download", url: null, locator: "#export-csv", value: null, artifact_id: "report", source_event_ids: ["evt-0004"] },
          ],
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
      return jsonResponse({}, 404);
    });

    // 404 missing workflow
    const { unmount } = renderAt("/workflows/missing-wf");
    expect(await screen.findByRole("heading", { name: /Workflow Not Found/i })).toBeInTheDocument();
    unmount();

    // Detail, steps order, safe untrusted text, revisions, outcome spec
    renderAt("/workflows/w01-report-download");
    const heading = await screen.findByRole("heading", { name: /W-01 <script>alert\(1\)<\/script> Report/i });
    expect(heading).toBeInTheDocument();
    expect(document.querySelector("script")).toBeNull();

    const stepItems = screen.getAllByText(/^step-\d+$/);
    expect(stepItems.map((el) => el.textContent)).toEqual(["step-1", "step-2", "step-3", "step-4"]);

    await user.click(screen.getByRole("tab", { name: /Revision history/i }));
    expect(await screen.findByText(/ACTIVE indicates the current pointer and does not imply VERIFIED/i)).toBeInTheDocument();
    await user.click(screen.getByRole("button", { name: /Inspect revision/i }));
    expect(await screen.findByText(/Immutable revision v1/i)).toBeInTheDocument();

    await user.click(screen.getByRole("tab", { name: /Outcome specification/i }));
    expect(await screen.findByText("sales-2026-11.csv")).toBeInTheDocument();
    expect(screen.getByText("37900")).toBeInTheDocument();
  });
});
