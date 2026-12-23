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

const WORKFLOW_DETAIL = {
  workflow_id: "w01-report-download",
  name: "W-01 Report Download (Sales 2026-11)",
  schema_version: "0.1.0",
  active_revision_id: "w01-report-download:v1",
  active_version: 1,
  active_lifecycle_status: "ACTIVE",
  active_workflow_hash: "9b7dd2884954985b0bc82c84f13fc8fdc4225ce5c7457221b46f969a235da9a4",
  source_session_id: "w01-demo-session-001",
  allowed_origins: ["http://127.0.0.1:8765"],
  steps: [
    { id: "step-1", action: "navigate", url: "http://127.0.0.1:8765/reports?variant=v1", locator: null, value: null, artifact_id: null, source_event_ids: ["evt-0001"] },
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
};

function renderAt(path: string) {
  return render(
    <MemoryRouter initialEntries={[path]}>
      <AuthProvider>
        <AppRoutes />
      </AuthProvider>
    </MemoryRouter>,
  );
}

describe("MANORAX BUILD-010 Execution Controls, Runs & Run Detail", () => {
  beforeEach(() => {
    vi.restoreAllMocks();
  });

  it("requires explicit confirmation, cancels without dispatching, prevents duplicate submit, and sends CSRF + revision_id", async () => {
    const user = userEvent.setup();
    let resolveDispatch!: (resp: Response) => void;
    let dispatchCalls = 0;
    let capturedBody: unknown = null;
    let capturedCsrf: string | null = null;

    vi.spyOn(globalThis, "fetch").mockImplementation((input, init) => {
      const url = String(input);
      if (url === "/api/v1/auth/session") {
        return Promise.resolve(jsonResponse({ authenticated: true, csrf_token: "csrf-exec-1", expires_at: "2026-12-23T18:00:00Z" }));
      }
      if (url === "/api/v1/health") {
        return Promise.resolve(jsonResponse({ status: "ok", schema_version: "0.2.0" }));
      }
      if (url === "/api/v1/workflows/w01-report-download") {
        return Promise.resolve(jsonResponse(WORKFLOW_DETAIL));
      }
      if (url.startsWith("/api/v1/workflows/w01-report-download/revisions?")) {
        return Promise.resolve(jsonResponse({ items: [], total: 0, limit: 20, offset: 0 }));
      }
      if (url === "/api/v1/workflows/w01-report-download/runs" && init?.method === "POST") {
        dispatchCalls += 1;
        capturedBody = JSON.parse(String(init.body));
        capturedCsrf = new Headers(init.headers).get("X-CSRF-Token");
        return new Promise<Response>((resolve) => {
          resolveDispatch = resolve;
        });
      }
      if (url === "/api/v1/jobs/job-123") {
        return Promise.resolve(
          jsonResponse({
            job_id: "job-123",
            job_type: "RUN_WORKFLOW",
            workflow_id: "w01-report-download",
            revision_id: "w01-report-download:v1",
            run_id: "run-456",
            status: "COMPLETED",
            error_code: null,
            created_at: "2026-12-23T10:00:00Z",
            updated_at: "2026-12-23T10:00:02Z",
          }),
        );
      }
      return Promise.resolve(jsonResponse({}, 404));
    });

    renderAt("/workflows/w01-report-download");
    const execBtn = await screen.findByRole("button", { name: /Execute active revision/i });

    // Cancel before submission causes no request
    await user.click(execBtn);
    expect(await screen.findByRole("dialog")).toBeInTheDocument();
    await user.click(screen.getByRole("button", { name: /Cancel/i }));
    expect(dispatchCalls).toBe(0);

    // Confirm dispatches once with CSRF & revision_id
    await user.click(execBtn);
    const confirmBtn = await screen.findByRole("button", { name: /Confirm execution/i });
    await user.click(confirmBtn);
    await user.click(confirmBtn);

    expect(dispatchCalls).toBe(1);
    expect(confirmBtn).toBeDisabled();
    expect(capturedCsrf).toBe("csrf-exec-1");
    expect(capturedBody).toEqual({ revision_id: "w01-report-download:v1" });

    resolveDispatch(
      jsonResponse(
        {
          job_id: "job-123",
          status: "QUEUED",
          workflow_id: "w01-report-download",
          revision_id: "w01-report-download:v1",
        },
        202,
      ),
    );

    expect(await screen.findByText(/Execution Job job-123/i)).toBeInTheDocument();
    expect(await screen.findByText(/Inspect execution run \(run-456\)/i)).toBeInTheDocument();
  });

  it("handles EXECUTION_BUSY, APPROVAL_REQUIRED, and uncertain dispatch without automatic retry", async () => {
    const user = userEvent.setup();
    let mode: "busy" | "approval" | "network" = "busy";
    let calls = 0;

    vi.spyOn(globalThis, "fetch").mockImplementation(async (input, init) => {
      const url = String(input);
      if (url === "/api/v1/auth/session") {
        return jsonResponse({ authenticated: true, csrf_token: "csrf-exec-1", expires_at: "2026-12-23T18:00:00Z" });
      }
      if (url === "/api/v1/health") {
        return jsonResponse({ status: "ok", schema_version: "0.2.0" });
      }
      if (url === "/api/v1/workflows/w01-report-download") {
        return jsonResponse(WORKFLOW_DETAIL);
      }
      if (url.startsWith("/api/v1/workflows/w01-report-download/revisions?")) {
        return jsonResponse({ items: [], total: 0, limit: 20, offset: 0 });
      }
      if (url === "/api/v1/workflows/w01-report-download/runs" && init?.method === "POST") {
        calls += 1;
        if (mode === "busy") {
          return jsonResponse({ error_code: "EXECUTION_BUSY", message: "Another execution is already in progress.", request_id: "r1" }, 409);
        }
        if (mode === "approval") {
          return jsonResponse({ error_code: "AUTHORIZATION_FAILED", message: "APPROVAL_REQUIRED", request_id: "r2" }, 403);
        }
        throw new TypeError("Connection reset");
      }
      if (url === "/api/v1/runs/run-v1-ok/artifacts") {
        return jsonResponse({
          items: [
            {
              artifact_id: "report",
              run_id: "run-v1-ok",
              display_filename: "sales-2026-11.csv",
              content_type: "text/csv",
              size_bytes: 128,
              sha256: "abcdef1234567890",
              created_at: "2026-12-23T10:00:00Z",
            },
          ],
          total: 1,
        });
      }
      return jsonResponse({}, 404);
    });

    renderAt("/workflows/w01-report-download");
    await user.click(await screen.findByRole("button", { name: /Execute active revision/i }));
    await user.click(await screen.findByRole("button", { name: /Confirm execution/i }));
    expect(await screen.findByText(/Another execution is already in progress/i)).toBeInTheDocument();

    mode = "approval";
    await user.click(screen.getByRole("button", { name: /Confirm execution/i }));
    expect(await screen.findByText(/APPROVAL_REQUIRED/i)).toBeInTheDocument();

    mode = "network";
    calls = 0;
    await user.click(screen.getByRole("button", { name: /Confirm execution/i }));
    expect(await screen.findByText(/Inspect Execution Runs before retrying/i)).toBeInTheDocument();
    expect(calls).toBe(1);
  });

  it("renders runs pagination, run detail timeline, ACTIONS_COMPLETED != VERIFIED, and repair eligibility", async () => {
    const user = userEvent.setup();
    vi.spyOn(globalThis, "fetch").mockImplementation(async (input) => {
      const url = String(input);
      if (url === "/api/v1/auth/session") {
        return jsonResponse({ authenticated: true, csrf_token: "csrf-1", expires_at: "2026-12-23T18:00:00Z" });
      }
      if (url === "/api/v1/health") {
        return jsonResponse({ status: "ok", schema_version: "0.2.0" });
      }
      if (url === "/api/v1/runs?limit=20&offset=0") {
        return jsonResponse({
          items: [
            {
              run_id: "run-v1-ok",
              workflow_id: "w01-report-download",
              revision_id: "w01-report-download:v1",
              status: "ACTIONS_COMPLETED",
              failed_step_id: null,
              failure_code: null,
              created_at: "2026-12-23T10:00:00Z",
            },
          ],
          total: 25,
          limit: 20,
          offset: 0,
        });
      }
      if (url === "/api/v1/runs?limit=20&offset=20") {
        return jsonResponse({
          items: [
            {
              run_id: "run-v2-fail",
              workflow_id: "w01-report-download",
              revision_id: "w01-report-download:v1",
              status: "FAILED",
              failed_step_id: "step-4",
              failure_code: "LOCATOR_NOT_FOUND",
              created_at: "2026-12-23T10:05:00Z",
            },
          ],
          total: 25,
          limit: 20,
          offset: 20,
        });
      }
      if (url === "/api/v1/runs/run-v1-ok") {
        return jsonResponse({
          run_id: "run-v1-ok",
          workflow_id: "w01-report-download",
          revision_id: "w01-report-download:v1",
          workflow_version: 1,
          workflow_hash: "hash-1",
          policy_id: "w01-local-demo-v1",
          status: "ACTIONS_COMPLETED",
          failed_step_id: null,
          failure_code: null,
          steps: [
            { step_id: "step-1", action: "navigate", locator: null, status: "COMPLETED", dispatch_state: "dispatched", failure_code: null, reason: null },
            { step_id: "step-4", action: "download", locator: "#export-csv", status: "COMPLETED", dispatch_state: "dispatched", failure_code: null, reason: null },
          ],
          artifacts: [
            { artifact_id: "report", relative_path: "sales-2026-11.csv", size_bytes: 128, sha256: "abcdef1234567890" },
          ],
          repair_eligible: false,
          repair_ineligibility_reason: null,
          created_at: "2026-12-23T10:00:00Z",
        });
      }
      if (url === "/api/v1/runs/run-v1-ok/artifacts") {
        return jsonResponse({
          items: [
            {
              artifact_id: "report",
              run_id: "run-v1-ok",
              display_filename: "sales-2026-11.csv",
              content_type: "text/csv",
              size_bytes: 128,
              sha256: "abcdef1234567890",
              created_at: "2026-12-23T10:00:00Z",
            },
          ],
          total: 1,
        });
      }
      return jsonResponse({}, 404);
    });

    const { unmount } = renderAt("/runs");
    expect(await screen.findByText("run-v1-ok")).toBeInTheDocument();
    await user.click(screen.getByRole("button", { name: /Next/i }));
    expect(await screen.findByText("run-v2-fail")).toBeInTheDocument();
    unmount();

    renderAt("/runs/run-v1-ok");
    expect(await screen.findByText(/Browser actions completed \(not yet VERIFIED\)/i)).toBeInTheDocument();
    expect(await screen.findByText("sales-2026-11.csv")).toBeInTheDocument();
    const stepLabels = screen.getAllByText(/^step-\d+$/).map((el) => el.textContent);
    expect(stepLabels).toEqual(["step-1", "step-4"]);
    await waitFor(() => {
      expect(screen.queryByRole("button", { name: /Generate repair proposal/i })).not.toBeInTheDocument();
    });
  });
});
