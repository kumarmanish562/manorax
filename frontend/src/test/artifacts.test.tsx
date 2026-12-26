import { render, screen, waitFor } from "@testing-library/react";
import userEvent from "@testing-library/user-event";
import { MemoryRouter } from "react-router-dom";
import { beforeEach, describe, expect, it, vi } from "vitest";
import { AppRoutes } from "@/app/router";
import { AuthProvider } from "@/features/auth/AuthProvider";
import { MAX_ARTIFACT_BYTES, ManoraxApiClient } from "@/lib/api-client";
import { ApiClientError } from "@/lib/api-errors";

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

  it("enforces ART-R03 bounded streaming limits, media type, Content-Length, filename safety, and abort cleanup", async () => {
    expect(MAX_ARTIFACT_BYTES).toBe(1_048_576);
    const client = new ManoraxApiClient({ getCsrfToken: () => "csrf", onUnauthorized: vi.fn() });

    const makeStreamResponse = (
      chunks: Uint8Array[],
      headers: Record<string, string>,
      status = 200,
      onCancel?: () => void,
    ) => {
      let idx = 0;
      const body = new ReadableStream<Uint8Array>(
        {
          pull(controller) {
            if (idx < chunks.length) {
              controller.enqueue(chunks[idx++]);
            } else {
              controller.close();
            }
          },
          cancel() {
            onCancel?.();
          },
        },
        new CountQueuingStrategy({ highWaterMark: 0 }),
      );
      return new Response(body, { status, headers });
    };

    // 1. Valid CSV without Content-Length
    vi.spyOn(globalThis, "fetch").mockResolvedValueOnce(
      makeStreamResponse([new TextEncoder().encode("a,b\n1,2\n")], {
        "Content-Type": "text/csv; charset=utf-8",
        "Content-Disposition": 'attachment; filename="valid.csv"',
      }),
    );
    const valid = await client.requestBinary("/api/v1/runs/r1/artifacts/report", { maxBytes: 32 });
    expect(valid.filename).toBe("valid.csv");
    expect(valid.blob.size).toBe(8);

    // 2. Oversized declared Content-Length rejected before reading body
    let cancelledDeclared = false;
    vi.spyOn(globalThis, "fetch").mockResolvedValueOnce(
      makeStreamResponse(
        [new TextEncoder().encode("should-not-read")],
        { "Content-Type": "text/csv", "Content-Length": "64" },
        200,
        () => {
          cancelledDeclared = true;
        },
      ),
    );
    await expect(client.requestBinary("/api/v1/runs/r1/artifacts/report", { maxBytes: 32 })).rejects.toMatchObject({
      errorCode: "ARTIFACT_TOO_LARGE",
      status: 413,
    });
    expect(cancelledDeclared).toBe(true);

    // 3. Missing Content-Length with oversized streamed body cancels reader at limit
    let cancelledStream = false;
    vi.spyOn(globalThis, "fetch").mockResolvedValueOnce(
      makeStreamResponse(
        [new Uint8Array(20), new Uint8Array(20)],
        { "Content-Type": "text/csv" },
        200,
        () => {
          cancelledStream = true;
        },
      ),
    );
    await expect(client.requestBinary("/api/v1/runs/r1/artifacts/report", { maxBytes: 32 })).rejects.toMatchObject({
      errorCode: "ARTIFACT_TOO_LARGE",
      status: 413,
    });
    expect(cancelledStream).toBe(true);

    // 4. Misleading small Content-Length with oversized streamed body cancels reader
    let cancelledMisleading = false;
    vi.spyOn(globalThis, "fetch").mockResolvedValueOnce(
      makeStreamResponse(
        [new Uint8Array(10), new Uint8Array(30)],
        { "Content-Type": "text/csv", "Content-Length": "10" },
        200,
        () => {
          cancelledMisleading = true;
        },
      ),
    );
    await expect(client.requestBinary("/api/v1/runs/r1/artifacts/report", { maxBytes: 32 })).rejects.toMatchObject({
      errorCode: "ARTIFACT_TOO_LARGE",
      status: 413,
    });
    expect(cancelledMisleading).toBe(true);

    // 5. Invalid Content-Length
    vi.spyOn(globalThis, "fetch").mockResolvedValueOnce(
      makeStreamResponse([new Uint8Array(4)], { "Content-Type": "text/csv", "Content-Length": "-5" }),
    );
    await expect(client.requestBinary("/api/v1/runs/r1/artifacts/report", { maxBytes: 32 })).rejects.toMatchObject({
      errorCode: "INVALID_CONTENT_LENGTH",
    });

    // 6. Unexpected Content-Type
    vi.spyOn(globalThis, "fetch").mockResolvedValueOnce(
      makeStreamResponse([new Uint8Array(4)], { "Content-Type": "text/html" }),
    );
    await expect(client.requestBinary("/api/v1/runs/r1/artifacts/report", { maxBytes: 32 })).rejects.toMatchObject({
      errorCode: "UNSUPPORTED_ARTIFACT_TYPE",
      status: 415,
    });

    // 7. Unsafe filename
    vi.spyOn(globalThis, "fetch").mockResolvedValueOnce(
      makeStreamResponse([new Uint8Array(4)], {
        "Content-Type": "text/csv",
        "Content-Disposition": 'attachment; filename="../../evil.csv"',
      }),
    );
    await expect(client.requestBinary("/api/v1/runs/r1/artifacts/report", { maxBytes: 32 })).rejects.toMatchObject({
      errorCode: "UNSAFE_ARTIFACT_FILENAME",
    });

    // 8. Reserved Windows filename
    vi.spyOn(globalThis, "fetch").mockResolvedValueOnce(
      makeStreamResponse([new Uint8Array(4)], {
        "Content-Type": "text/csv",
        "Content-Disposition": 'attachment; filename="CON.csv"',
      }),
    );
    await expect(client.requestBinary("/api/v1/runs/r1/artifacts/report", { maxBytes: 32 })).rejects.toMatchObject({
      errorCode: "UNSAFE_ARTIFACT_FILENAME",
    });

    // 9. Aborted download
    const abortController = new AbortController();
    let cancelledAbort = false;
    const hangingBody = new ReadableStream<Uint8Array>({
      pull() {
        return new Promise(() => undefined);
      },
      cancel() {
        cancelledAbort = true;
      },
    });
    vi.spyOn(globalThis, "fetch").mockResolvedValueOnce(
      new Response(hangingBody, { status: 200, headers: { "Content-Type": "text/csv" } }),
    );
    const pendingAbort = client.requestBinary("/api/v1/runs/r1/artifacts/report", { signal: abortController.signal });
    abortController.abort();
    await expect(pendingAbort).rejects.toMatchObject({ name: "AbortError" });
    expect(cancelledAbort).toBe(true);

    // 10. Stream read failure
    const failingBody = new ReadableStream<Uint8Array>({
      pull(controller) {
        controller.error(new Error("boom"));
      },
    });
    vi.spyOn(globalThis, "fetch").mockResolvedValueOnce(
      new Response(failingBody, { status: 200, headers: { "Content-Type": "text/csv" } }),
    );
    await expect(client.requestBinary("/api/v1/runs/r1/artifacts/report")).rejects.toBeInstanceOf(ApiClientError);
  });
});
