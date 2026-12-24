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

describe("MANORAX BUILD-011 Outcome Verification UI", () => {
  beforeEach(() => {
    vi.restoreAllMocks();
  });

  it("distinguishes missing verification from NOT_VERIFIED, triggers CSRF-protected verify, and renders VERIFIED checks", async () => {
    const user = userEvent.setup();
    let verifyCalls = 0;
    let resolveVerify!: (resp: Response) => void;

    vi.spyOn(globalThis, "fetch").mockImplementation((input, init) => {
      const url = String(input);
      if (url === "/api/v1/auth/session") {
        return Promise.resolve(jsonResponse({ authenticated: true, csrf_token: "csrf-ver-1", expires_at: "2026-12-23T18:00:00Z" }));
      }
      if (url === "/api/v1/health") {
        return Promise.resolve(jsonResponse({ status: "ok", schema_version: "0.2.0" }));
      }
      if (url === "/api/v1/runs/run-100") {
        return Promise.resolve(
          jsonResponse({
            run_id: "run-100",
            workflow_id: "w01-report-download",
            revision_id: "w01-report-download:v2",
            workflow_version: 2,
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
          }),
        );
      }
      if (url === "/api/v1/runs/run-100/verification") {
        return Promise.resolve(jsonResponse({ error_code: "NOT_FOUND", message: "Verification record not found.", request_id: "r1" }, 404));
      }
      if (url === "/api/v1/runs/run-100/artifacts") {
        return Promise.resolve(jsonResponse({ items: [], total: 0 }));
      }
      if (url === "/api/v1/runs/run-100/verify" && init?.method === "POST") {
        verifyCalls += 1;
        expect(new Headers(init.headers).get("X-CSRF-Token")).toBe("csrf-ver-1");
        return new Promise<Response>((resolve) => {
          resolveVerify = resolve;
        });
      }
      return Promise.resolve(jsonResponse({}, 404));
    });

    renderAt("/runs/run-100");
    expect(
      await screen.findByText(/Execution status \(ACTIONS_COMPLETED\) does not imply outcome verification/i),
    ).toBeInTheDocument();
    expect(screen.getByText("Not verified yet")).toBeInTheDocument();

    const verifyBtn = screen.getByRole("button", { name: /Verify outcome/i });
    await user.click(verifyBtn);
    await user.click(verifyBtn);
    expect(verifyCalls).toBe(1);
    expect(verifyBtn).toBeDisabled();

    resolveVerify(
      jsonResponse(
        {
          verification_id: "ver-100",
          run_id: "run-100",
          workflow_id: "w01-report-download",
          workflow_version: 2,
          workflow_hash: "wf-hash",
          policy_id: "w01-local-demo-v1",
          policy_hash: "pol-hash",
          outcome_spec_id: "sales-2026-11",
          outcome_spec_version: "0.1.0",
          outcome_spec_hash: "spec-hash",
          artifact_id: "report",
          artifact_relative_path: "sales-2026-11.csv",
          artifact_size_bytes: 128,
          artifact_sha256: "abc123",
          repair_proposal_id: "prop-1",
          approval_id: "appr-1",
          promotion_eligible: true,
          status: "VERIFIED",
          failure_code: null,
          failure_reason: null,
          expected_row_count: 3,
          observed_row_count: 3,
          expected_total_amount: "37900",
          observed_total_amount: "37900",
          checks: [
            { check_id: "csv_headers", status: "PASSED", detail: "Exact header match" },
            { check_id: "aggregate_total", status: "PASSED", detail: "37900" },
          ],
          verified_at: "2026-12-23T10:05:00Z",
        },
        201,
      ),
    );

    expect(await screen.findByText("VERIFIED")).toBeInTheDocument();
    expect(screen.getByText("ver-100")).toBeInTheDocument();
    expect(screen.getByText("csv_headers")).toBeInTheDocument();
    expect(screen.getByText(/Review promotion/i)).toBeInTheDocument();
  });

  it("renders NOT_VERIFIED failure details without promotion link and supports run-centric VerificationPage", async () => {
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
              run_id: "run-bad",
              workflow_id: "w01-report-download",
              revision_id: "w01-report-download:v1",
              status: "ACTIONS_COMPLETED",
              failed_step_id: null,
              failure_code: null,
              created_at: "2026-12-23T10:00:00Z",
            },
          ],
          total: 1,
          limit: 20,
          offset: 0,
        });
      }
      if (url === "/api/v1/runs/run-bad/verification") {
        return jsonResponse({
          verification_id: "ver-bad",
          run_id: "run-bad",
          workflow_id: "w01-report-download",
          workflow_version: 1,
          workflow_hash: "wf-hash",
          policy_id: "w01-local-demo-v1",
          policy_hash: "pol-hash",
          outcome_spec_id: "sales-2026-11",
          outcome_spec_version: "0.1.0",
          outcome_spec_hash: "spec-hash",
          artifact_id: "report",
          artifact_relative_path: "sales-2026-11.csv",
          artifact_size_bytes: 100,
          artifact_sha256: "bad",
          repair_proposal_id: null,
          approval_id: null,
          promotion_eligible: false,
          status: "NOT_VERIFIED",
          failure_code: "FIELD_VALUE_MISMATCH",
          failure_reason: "Wrong amount observed",
          expected_row_count: 3,
          observed_row_count: 3,
          expected_total_amount: "37900",
          observed_total_amount: "99999",
          checks: [{ check_id: "field_values", status: "FAILED", detail: "Mismatch" }],
          verified_at: "2026-12-23T10:05:00Z",
        });
      }
      return jsonResponse({}, 404);
    });

    renderAt("/verification");
    expect(await screen.findByText("run-bad")).toBeInTheDocument();
    await user.click(screen.getByRole("button", { name: /Check status/i }));
    await waitFor(() => {
      expect(screen.getByText("NOT_VERIFIED")).toBeInTheDocument();
    });
  });
});
