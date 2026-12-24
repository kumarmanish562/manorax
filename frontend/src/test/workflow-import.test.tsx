import { fireEvent, render, screen, waitFor } from "@testing-library/react";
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

const VALID_RECORDING = {
  schema_version: "0.1.0",
  session_id: "w01-demo-session-001",
  status: "stopped",
  allowed_origin: "http://127.0.0.1:8765",
  event_count: 4,
  events: [
    {
      event_id: "evt-0001",
      sequence: 1,
      event_type: "navigate",
      timestamp: "2026-12-22T12:00:00.000Z",
      page: { path: "/reports", variant: "v1" },
      element: null,
      data: {},
    },
    {
      event_id: "evt-0002",
      sequence: 2,
      event_type: "change",
      timestamp: "2026-12-22T12:00:01.000Z",
      page: { path: "/reports", variant: "v1" },
      element: { tag: "select", id: "report-period", role: "combobox" },
      data: { value: "2026-11" },
    },
    {
      event_id: "evt-0003",
      sequence: 3,
      event_type: "change",
      timestamp: "2026-12-22T12:00:02.000Z",
      page: { path: "/reports", variant: "v1" },
      element: { tag: "select", id: "report-type", role: "combobox" },
      data: { value: "sales" },
    },
    {
      event_id: "evt-0004",
      sequence: 4,
      event_type: "click",
      timestamp: "2026-12-22T12:00:03.000Z",
      page: { path: "/reports", variant: "v1" },
      element: { tag: "button", id: "export-csv", role: "button" },
      data: {},
    },
  ],
};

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
};

function makeJsonFile(content: string, name = "recorder-session-v1.json"): File {
  const file = new File([content], name, { type: "application/json" });
  Object.defineProperty(file, "text", {
    value: () => Promise.resolve(content),
  });
  return file;
}

function renderWorkflowsApp() {
  return render(
    <MemoryRouter initialEntries={["/workflows"]}>
      <AuthProvider>
        <AppRoutes />
      </AuthProvider>
    </MemoryRouter>,
  );
}

describe("MANORAX BUILD-009 Recorder Import", () => {
  beforeEach(() => {
    vi.restoreAllMocks();
  });

  it("validates invalid JSON, oversized files, and unsupported recordings before enabling import", async () => {
    const user = userEvent.setup();
    vi.spyOn(globalThis, "fetch").mockImplementation(async (input) => {
      const url = String(input);
      if (url === "/api/v1/auth/session") {
        return jsonResponse({ authenticated: true, csrf_token: "csrf-1", expires_at: "2026-12-23T18:00:00Z" });
      }
      if (url === "/api/v1/health") {
        return jsonResponse({ status: "ok", schema_version: "0.2.0" });
      }
      return jsonResponse({ items: [], total: 0, limit: 20, offset: 0 });
    });

    renderWorkflowsApp();
    const importBtn = await screen.findByRole("button", { name: /Import recording/i });
    await user.click(importBtn);

    const dialog = await screen.findByRole("dialog");
    expect(dialog).toBeInTheDocument();
    const fileInput = screen.getByLabelText(/Choose recording JSON file/i) as HTMLInputElement;

    // Invalid JSON
    fireEvent.change(fileInput, { target: { files: [makeJsonFile("{bad-json")] } });
    expect(await screen.findByText(/Selected file is not valid JSON/i)).toBeInTheDocument();
    expect(screen.getByRole("button", { name: /Import workflow/i })).toBeDisabled();

    // Oversized file (> 220 KB)
    const bigFile = makeJsonFile("{}", "huge.json");
    Object.defineProperty(bigFile, "size", { value: 230 * 1024 });
    fireEvent.change(fileInput, { target: { files: [bigFile] } });
    expect(await screen.findByText(/exceeds the 220 KB client-side limit/i)).toBeInTheDocument();

    // Unsupported recording schema version
    fireEvent.change(fileInput, {
      target: { files: [makeJsonFile(JSON.stringify({ ...VALID_RECORDING, schema_version: "9.9.9" }))] },
    });
    expect(await screen.findByText(/Unsupported recorder schema_version/i)).toBeInTheDocument();
  });

  it("shows untrusted preview, prevents duplicate submit, sends {session} with CSRF, navigates on 201, and never triggers execution", async () => {
    const user = userEvent.setup();
    let resolveImport!: (resp: Response) => void;
    let importCalls = 0;
    let runCalls = 0;
    let capturedBody: unknown = null;
    let capturedCsrf: string | null = null;

    vi.spyOn(globalThis, "fetch").mockImplementation((input, init) => {
      const url = String(input);
      if (url === "/api/v1/auth/session") {
        return Promise.resolve(jsonResponse({ authenticated: true, csrf_token: "csrf-import-99", expires_at: "2026-12-23T18:00:00Z" }));
      }
      if (url === "/api/v1/health") {
        return Promise.resolve(jsonResponse({ status: "ok", schema_version: "0.2.0" }));
      }
      if (url === "/api/v1/workflows/import") {
        importCalls += 1;
        capturedBody = JSON.parse(String(init?.body));
        capturedCsrf = new Headers(init?.headers).get("X-CSRF-Token");
        return new Promise<Response>((resolve) => {
          resolveImport = resolve;
        });
      }
      if (url.includes("/runs") && init?.method === "POST") {
        runCalls += 1;
      }
      if (url === "/api/v1/workflows/w01-report-download") {
        return Promise.resolve(jsonResponse(WORKFLOW_DETAIL));
      }
      if (url.startsWith("/api/v1/workflows/w01-report-download/revisions?")) {
        return Promise.resolve(jsonResponse({ items: [], total: 0, limit: 20, offset: 0 }));
      }
      return Promise.resolve(jsonResponse({ items: [], total: 0, limit: 20, offset: 0 }));
    });

    renderWorkflowsApp();
    await user.click(await screen.findByRole("button", { name: /Import recording/i }));

    const fileInput = screen.getByLabelText(/Choose recording JSON file/i) as HTMLInputElement;
    fireEvent.change(fileInput, { target: { files: [makeJsonFile(JSON.stringify(VALID_RECORDING))] } });

    expect(await screen.findByText(/Untrusted Client Preview/i)).toBeInTheDocument();
    expect(screen.getByText(/Pending backend validation/i)).toBeInTheDocument();
    expect(screen.getByText("w01-demo-session-001")).toBeInTheDocument();

    const submitBtn = screen.getByRole("button", { name: /Import workflow/i });
    await user.click(submitBtn);
    await user.click(submitBtn);

    expect(importCalls).toBe(1);
    expect(submitBtn).toBeDisabled();
    expect(capturedCsrf).toBe("csrf-import-99");
    expect(capturedBody).toEqual({ session: VALID_RECORDING });

    resolveImport(jsonResponse(WORKFLOW_DETAIL, 201));

    expect(await screen.findByText(/Workflow imported and initial revision persisted/i)).toBeInTheDocument();
    expect(screen.getByRole("heading", { name: /W-01 Report Download/i })).toBeInTheDocument();
    expect(runCalls).toBe(0);
  });

  it("handles 200 duplicate import, 409 conflict, and uncertain network failure without retrying", async () => {
    const user = userEvent.setup();
    let mode: "duplicate" | "conflict" | "network" = "duplicate";
    let importCalls = 0;

    vi.spyOn(globalThis, "fetch").mockImplementation(async (input) => {
      const url = String(input);
      if (url === "/api/v1/auth/session") {
        return jsonResponse({ authenticated: true, csrf_token: "csrf-1", expires_at: "2026-12-23T18:00:00Z" });
      }
      if (url === "/api/v1/health") {
        return jsonResponse({ status: "ok", schema_version: "0.2.0" });
      }
      if (url === "/api/v1/workflows/import") {
        importCalls += 1;
        if (mode === "duplicate") {
          return jsonResponse(WORKFLOW_DETAIL, 200);
        }
        if (mode === "conflict") {
          return jsonResponse({ error_code: "CONFLICT", message: "Workflow conflict detected.", request_id: "r-c" }, 409);
        }
        throw new TypeError("Network drop");
      }
      if (url === "/api/v1/workflows/w01-report-download") {
        return jsonResponse(WORKFLOW_DETAIL);
      }
      if (url.startsWith("/api/v1/workflows/w01-report-download/revisions?")) {
        return jsonResponse({ items: [], total: 0, limit: 20, offset: 0 });
      }
      return jsonResponse({ items: [], total: 0, limit: 20, offset: 0 });
    });

    // 1. Duplicate 200 OK
    const { unmount } = renderWorkflowsApp();
    await user.click(await screen.findByRole("button", { name: /Import recording/i }));
    fireEvent.change(screen.getByLabelText(/Choose recording JSON file/i), {
      target: { files: [makeJsonFile(JSON.stringify(VALID_RECORDING))] },
    });
    await user.click(await screen.findByRole("button", { name: /Import workflow/i }));
    expect(await screen.findByText(/Identical recording already imported/i)).toBeInTheDocument();
    unmount();

    // 2. 409 Conflict
    mode = "conflict";
    renderWorkflowsApp();
    await user.click(await screen.findByRole("button", { name: /Import recording/i }));
    fireEvent.change(screen.getByLabelText(/Choose recording JSON file/i), {
      target: { files: [makeJsonFile(JSON.stringify(VALID_RECORDING))] },
    });
    await user.click(await screen.findByRole("button", { name: /Import workflow/i }));
    expect(await screen.findByText("Workflow conflict detected.")).toBeInTheDocument();

    // 3. Uncertain network failure without automatic retry
    mode = "network";
    importCalls = 0;
    await user.click(screen.getByRole("button", { name: /Import workflow/i }));
    await waitFor(() => {
      expect(screen.getByText(/may have completed on the backend/i)).toBeInTheDocument();
    });
    expect(importCalls).toBe(1);
    expect(screen.getByRole("button", { name: /Refresh workflow list/i })).toBeInTheDocument();
  });
});
