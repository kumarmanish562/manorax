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

describe("MANORAX BUILD-011 Secure Artifact Download UI", () => {
  beforeEach(() => {
    vi.restoreAllMocks();
  });

  it("downloads authenticated artifact bytes, revokes blob URL, and does not download 403 errors as CSV", async () => {
    const user = userEvent.setup();
    let failDownload = false;
    const createUrlSpy = vi.fn().mockReturnValue("blob:http://127.0.0.1:5173/test-blob");
    const revokeUrlSpy = vi.fn();
    Object.defineProperty(URL, "createObjectURL", { writable: true, configurable: true, value: createUrlSpy });
    Object.defineProperty(URL, "revokeObjectURL", { writable: true, configurable: true, value: revokeUrlSpy });

    vi.spyOn(globalThis, "fetch").mockImplementation(async (input) => {
      const url = String(input);
      if (url === "/api/v1/auth/session") {
        return jsonResponse({ authenticated: true, csrf_token: "csrf-art", expires_at: "2026-12-23T18:00:00Z" });
      }
      if (url === "/api/v1/health") {
        return jsonResponse({ status: "ok", schema_version: "0.2.0" });
      }
      if (url === "/api/v1/runs/run-art-1") {
        return jsonResponse({
          run_id: "run-art-1",
          workflow_id: "w01-report-download",
          revision_id: "w01-report-download:v1",
          workflow_version: 1,
          workflow_hash: "wf-hash",
          policy_id: "w01-local-demo-v1",
          status: "ACTIONS_COMPLETED",
          failed_step_id: null,
          failure_code: null,
          steps: [],
          artifacts: [],
          repair_eligible: false,
          repair_ineligibility_reason: null,
          created_at: "2026-12-23T10:00:00Z",
        });
      }
      if (url === "/api/v1/runs/run-art-1/verification") {
        return jsonResponse({ error_code: "NOT_FOUND", message: "Not found", request_id: "r1" }, 404);
      }
      if (url === "/api/v1/runs/run-art-1/artifacts") {
        return jsonResponse({
          items: [
            {
              artifact_id: "report",
              run_id: "run-art-1",
              display_filename: "sales-2026-11.csv",
              content_type: "text/csv",
              size_bytes: 42,
              sha256: "deadbeef",
              created_at: "2026-12-23T10:00:00Z",
            },
          ],
          total: 1,
        });
      }
      if (url === "/api/v1/runs/run-art-1/artifacts/report") {
        if (failDownload) {
          return jsonResponse({ error_code: "ARTIFACT_TAMPERED", message: "Artifact validation failed.", request_id: "r2" }, 403);
        }
        return new Response("report_id,period\nRPT-001,2026-11\n", {
          status: 200,
          headers: {
            "Content-Type": "text/csv; charset=utf-8",
            "Content-Disposition": 'attachment; filename="sales-2026-11.csv"',
          },
        });
      }
      return jsonResponse({}, 404);
    });

    renderAt("/runs/run-art-1");
    const dlBtn = await screen.findByRole("button", { name: /Download artifact/i });
    await user.click(dlBtn);

    await waitFor(() => {
      expect(createUrlSpy).toHaveBeenCalledTimes(1);
      expect(revokeUrlSpy).toHaveBeenCalledWith("blob:http://127.0.0.1:5173/test-blob");
    });

    failDownload = true;
    await user.click(dlBtn);
    expect(await screen.findByText("Artifact validation failed.")).toBeInTheDocument();
    expect(createUrlSpy).toHaveBeenCalledTimes(1);
  });
});
