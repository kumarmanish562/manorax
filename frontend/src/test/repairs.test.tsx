import { render, screen, waitFor } from "@testing-library/react";
import userEvent from "@testing-library/user-event";
import { MemoryRouter } from "react-router-dom";
import { beforeEach, describe, expect, it, vi } from "vitest";
import { AppRoutes } from "@/app/router";
import { AuthProvider } from "@/features/auth/AuthProvider";
import type { RepairProposalDetailResponse } from "@/features/repairs/repair-types";

function jsonResponse(body: unknown, status = 200): Response {
  return new Response(JSON.stringify(body), {
    status,
    headers: { "Content-Type": "application/json" },
  });
}

const PROPOSAL_AWAITING: RepairProposalDetailResponse = {
  proposal_id: "prop-001",
  failed_run_id: "run-fail-1",
  workflow_id: "w01-report-download",
  original_revision_id: "w01-report-download:v1",
  candidate_revision_id: "w01-report-download:v2-cand",
  original_workflow_version: 1,
  original_workflow_hash: "orig-hash-64",
  candidate_workflow_hash: "cand-hash-64",
  policy_id: "w01-local-demo-v1",
  policy_hash: "pol-hash-64",
  failed_step_id: "step-4",
  original_locator: "#export-csv",
  proposed_locator: "#download-report",
  score: 100,
  score_breakdown: {
    semantic_role_compatibility: 20,
    intended_action_compatibility: 25,
    approved_label_similarity: 20,
    approved_container_context: 15,
    locator_metadata_compatibility: 10,
    visibility_and_enabled_state: 10,
    total_score: 100,
  },
  hard_gates: [{ gate_name: "single_candidate_only", passed: true, reason: null }],
  proposal_hash: "prop-hash-64",
  lifecycle_status: "AWAITING_APPROVAL",
  latest_approval_id: null,
  latest_decision: null,
  created_at: "2026-12-23T10:00:00Z",
  expires_at: "2026-12-23T11:00:00Z",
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

describe("MANORAX BUILD-010 Repair Proposals, Approval, Denial & Repaired Execution", () => {
  beforeEach(() => {
    vi.restoreAllMocks();
  });

  it("generates repair proposal from eligible failed run, approves explicitly without auto-executing, and executes repaired run", async () => {
    const user = userEvent.setup();
    let proposalState = { ...PROPOSAL_AWAITING };
    let repairedRunDispatches = 0;

    vi.spyOn(globalThis, "fetch").mockImplementation(async (input, init) => {
      const url = String(input);
      if (url === "/api/v1/auth/session") {
        return jsonResponse({ authenticated: true, csrf_token: "csrf-rep-1", expires_at: "2026-12-23T18:00:00Z" });
      }
      if (url === "/api/v1/health") {
        return jsonResponse({ status: "ok", schema_version: "0.2.0" });
      }
      if (url === "/api/v1/runs/run-fail-1") {
        return jsonResponse({
          run_id: "run-fail-1",
          workflow_id: "w01-report-download",
          revision_id: "w01-report-download:v1",
          workflow_version: 1,
          workflow_hash: "orig-hash-64",
          policy_id: "w01-local-demo-v1",
          status: "FAILED",
          failed_step_id: "step-4",
          failure_code: "LOCATOR_NOT_FOUND",
          steps: [
            { step_id: "step-4", action: "download", locator: "#export-csv", status: "FAILED", dispatch_state: "not_dispatched", failure_code: "LOCATOR_NOT_FOUND", reason: "0 matches" },
          ],
          artifacts: [],
          repair_eligible: true,
          repair_ineligibility_reason: null,
          created_at: "2026-12-23T10:00:00Z",
        });
      }
      if (url === "/api/v1/runs/run-fail-1/repair-proposals" && init?.method === "POST") {
        return jsonResponse(proposalState, 201);
      }
      if (url === "/api/v1/repair-proposals/prop-001") {
        return jsonResponse(proposalState);
      }
      if (url === "/api/v1/repair-proposals/prop-001/decision" && init?.method === "POST") {
        const body = JSON.parse(String(init.body));
        expect(body).toEqual({ decision: "APPROVE" });
        expect(new Headers(init.headers).get("X-CSRF-Token")).toBe("csrf-rep-1");
        proposalState = {
          ...proposalState,
          lifecycle_status: "APPROVED",
          latest_approval_id: "appr-999",
          latest_decision: "APPROVE",
        };
        return jsonResponse({
          approval_id: "appr-999",
          proposal_id: "prop-001",
          decision: "APPROVE",
          lifecycle_status: "APPROVED",
          decided_at: "2026-12-23T10:02:00Z",
          expires_at: "2026-12-23T11:00:00Z",
        });
      }
      if (url === "/api/v1/repair-proposals/prop-001/runs" && init?.method === "POST") {
        repairedRunDispatches += 1;
        const body = JSON.parse(String(init.body));
        expect(body).toEqual({ approval_id: "appr-999", confirm_execution: true });
        return jsonResponse(
          {
            job_id: "job-rep-1",
            status: "QUEUED",
            workflow_id: "w01-report-download",
            revision_id: "w01-report-download:v2-cand",
          },
          202,
        );
      }
      if (url === "/api/v1/jobs/job-rep-1") {
        return jsonResponse({
          job_id: "job-rep-1",
          job_type: "RUN_REPAIRED_WORKFLOW",
          workflow_id: "w01-report-download",
          revision_id: "w01-report-download:v2-cand",
          run_id: "run-rep-1",
          status: "COMPLETED",
          error_code: null,
          created_at: "2026-12-23T10:03:00Z",
          updated_at: "2026-12-23T10:03:02Z",
        });
      }
      return jsonResponse({}, 404);
    });

    renderAt("/runs/run-fail-1");
    await user.click(await screen.findByRole("button", { name: /Generate repair proposal/i }));

    expect(await screen.findByText(/Proposal prop-001/i)).toBeInTheDocument();
    expect(screen.getByText("#export-csv")).toBeInTheDocument();
    expect(screen.getByText("#download-report")).toBeInTheDocument();
    expect(screen.getByText(/not an AI probability/i)).toBeInTheDocument();

    // Explicit APPROVE does not auto-execute
    await user.click(screen.getByRole("button", { name: /Approve repair/i }));
    await user.click(await screen.findByRole("button", { name: /Confirm approval/i }));
    expect(await screen.findByText(/Repair approved \(approval appr-999\)/i)).toBeInTheDocument();
    expect(repairedRunDispatches).toBe(0);

    // Separate repaired execution confirmation
    await user.click(await screen.findByRole("button", { name: /Execute approved repair/i }));
    await user.click(await screen.findByRole("button", { name: /Confirm repaired execution/i }));
    expect(repairedRunDispatches).toBe(1);
    expect(await screen.findByText(/Inspect execution run \(run-rep-1\)/i)).toBeInTheDocument();
  });

  it("denies proposal explicitly, hides repaired execution, and handles consumed/expired approval rejection", async () => {
    const user = userEvent.setup();
    let proposalState = { ...PROPOSAL_AWAITING };

    vi.spyOn(globalThis, "fetch").mockImplementation(async (input, init) => {
      const url = String(input);
      if (url === "/api/v1/auth/session") {
        return jsonResponse({ authenticated: true, csrf_token: "csrf-deny", expires_at: "2026-12-23T18:00:00Z" });
      }
      if (url === "/api/v1/health") {
        return jsonResponse({ status: "ok", schema_version: "0.2.0" });
      }
      if (url === "/api/v1/repair-proposals?limit=20&offset=0") {
        return jsonResponse({
          items: [
            {
              proposal_id: "prop-001",
              failed_run_id: "run-fail-1",
              workflow_id: "w01-report-download",
              original_revision_id: "w01-report-download:v1",
              candidate_revision_id: "w01-report-download:v2-cand",
              original_locator: "#export-csv",
              proposed_locator: "#download-report",
              score: 100,
              lifecycle_status: proposalState.lifecycle_status,
              created_at: "2026-12-23T10:00:00Z",
              expires_at: "2026-12-23T11:00:00Z",
            },
          ],
          total: 1,
          limit: 20,
          offset: 0,
        });
      }
      if (url === "/api/v1/repair-proposals/prop-001") {
        return jsonResponse(proposalState);
      }
      if (url === "/api/v1/repair-proposals/prop-001/decision" && init?.method === "POST") {
        const body = JSON.parse(String(init.body));
        expect(body).toEqual({ decision: "DENY" });
        proposalState = {
          ...proposalState,
          lifecycle_status: "DENIED",
          latest_approval_id: "appr-deny-1",
          latest_decision: "DENY",
        };
        return jsonResponse({
          approval_id: "appr-deny-1",
          proposal_id: "prop-001",
          decision: "DENY",
          lifecycle_status: "DENIED",
          decided_at: "2026-12-23T10:02:00Z",
          expires_at: "2026-12-23T11:00:00Z",
        });
      }
      return jsonResponse({}, 404);
    });

    const { unmount } = renderAt("/repairs");
    expect(await screen.findByText("prop-001")).toBeInTheDocument();
    unmount();

    renderAt("/repairs/prop-001");
    await user.click(await screen.findByRole("button", { name: /Deny repair/i }));
    await user.click(await screen.findByRole("button", { name: /Confirm denial/i }));

    expect(await screen.findByText(/Repaired execution is blocked/i)).toBeInTheDocument();
    await waitFor(() => {
      expect(screen.queryByRole("button", { name: /Execute approved repair/i })).not.toBeInTheDocument();
    });
  });

  it("displays safe rejection without auto-retry or job polling when consumed, expired, or restart-invalidated approval is rejected (REP-UI-R01)", async () => {
    const user = userEvent.setup();
    let runPostCount = 0;
    let jobPollCount = 0;
    let rejectionResponse = {
      status: 409,
      body: {
        error_code: "CONFLICT",
        message: "Approval has already been consumed or expired.",
        request_id: "req-rep-1",
      },
    };

    const approvedProposal = {
      ...PROPOSAL_AWAITING,
      lifecycle_status: "APPROVED",
      latest_approval_id: "appr-001",
      latest_decision: "APPROVE",
    };

    vi.spyOn(globalThis, "fetch").mockImplementation(async (input, init) => {
      const url = String(input);
      if (url === "/api/v1/auth/session") {
        return jsonResponse({ authenticated: true, csrf_token: "csrf-rep-rej", expires_at: "2026-12-23T18:00:00Z" });
      }
      if (url === "/api/v1/health") {
        return jsonResponse({ status: "ok", schema_version: "0.2.0" });
      }
      if (url === "/api/v1/repair-proposals/prop-001") {
        return jsonResponse(approvedProposal);
      }
      if (url === "/api/v1/repair-proposals/prop-001/runs" && init?.method === "POST") {
        runPostCount += 1;
        return jsonResponse(rejectionResponse.body, rejectionResponse.status);
      }
      if (url.startsWith("/api/v1/jobs/")) {
        jobPollCount += 1;
      }
      return jsonResponse({}, 404);
    });

    renderAt("/repairs/prop-001");
    await user.click(await screen.findByRole("button", { name: /Execute approved repair/i }));
    await user.click(await screen.findByRole("button", { name: /Confirm repaired execution/i }));

    expect(await screen.findByText("Approval has already been consumed or expired.")).toBeInTheDocument();
    expect(runPostCount).toBe(1);
    expect(jobPollCount).toBe(0);

    rejectionResponse = {
      status: 403,
      body: {
        error_code: "AUTHORIZATION_FAILED",
        message: "Approval credential is unavailable after backend restart.",
        request_id: "req-rep-2",
      },
    };
    await user.click(await screen.findByRole("button", { name: /Confirm repaired execution/i }));
    expect(await screen.findByText("Approval credential is unavailable after backend restart.")).toBeInTheDocument();
    expect(runPostCount).toBe(2);
    expect(jobPollCount).toBe(0);
  });
});
