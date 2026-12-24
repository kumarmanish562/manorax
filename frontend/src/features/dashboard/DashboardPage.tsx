import { useCallback, useEffect, useRef, useState } from "react";
import { useNavigate } from "react-router-dom";
import { RefreshCw, Upload } from "lucide-react";
import { PageHeader } from "@/components/common/StatePanels";
import { StatusBadge } from "@/components/common/StatusBadge";
import { Button } from "@/components/ui/button";
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from "@/components/ui/card";
import { useAuth } from "@/features/auth/AuthProvider";
import { DashboardMetrics, type MetricCardData } from "@/features/dashboard/DashboardMetrics";
import { QuickStartPanel } from "@/features/dashboard/QuickStartPanel";
import { RecentWorkflows } from "@/features/dashboard/RecentWorkflows";
import { WorkflowImportDialog } from "@/features/workflows/WorkflowImportDialog";
import {
  listAuditEvents,
  listRepairProposals,
  listRuns,
  listWorkflows,
} from "@/features/workflows/workflow-api";
import type { AuditEventItem, ImportWorkflowResult, WorkflowSummary } from "@/features/workflows/workflow-types";
import { useBackendHealth } from "@/hooks/useBackendHealth";
import { ApiClientError } from "@/lib/api-errors";

function toErrorMessage(err: unknown, fallback: string): string {
  return err instanceof ApiClientError ? err.message : fallback;
}

export function DashboardPage() {
  const { apiClient, expiresAt } = useAuth();
  const { healthState, schemaVersion, refresh } = useBackendHealth();
  const navigate = useNavigate();

  const [importOpen, setImportOpen] = useState(false);

  const [workflows, setWorkflows] = useState<WorkflowSummary[]>([]);
  const [workflowMetric, setWorkflowMetric] = useState<MetricCardData>({ value: null });
  const [workflowsLoading, setWorkflowsLoading] = useState(true);
  const [workflowsError, setWorkflowsError] = useState<string | null>(null);

  const [runsMetric, setRunsMetric] = useState<MetricCardData>({ value: null });
  const [repairsMetric, setRepairsMetric] = useState<MetricCardData>({ value: null });

  const [auditEvents, setAuditEvents] = useState<AuditEventItem[]>([]);
  const [auditLoading, setAuditLoading] = useState(true);
  const [auditError, setAuditError] = useState<string | null>(null);

  const requestSeqRef = useRef(0);
  const activeControllerRef = useRef<AbortController | null>(null);

  const loadDashboard = useCallback(async () => {
    activeControllerRef.current?.abort();
    const controller = new AbortController();
    activeControllerRef.current = controller;
    const seq = ++requestSeqRef.current;

    setWorkflowsLoading(true);
    setWorkflowsError(null);
    setAuditLoading(true);
    setAuditError(null);

    const [wfRes, runRes, repRes, audRes] = await Promise.allSettled([
      listWorkflows(apiClient, { limit: 5, offset: 0, signal: controller.signal }),
      listRuns(apiClient, { limit: 1, offset: 0, signal: controller.signal }),
      listRepairProposals(apiClient, { limit: 1, offset: 0, signal: controller.signal }),
      listAuditEvents(apiClient, { limit: 5, offset: 0, signal: controller.signal }),
    ]);

    if (controller.signal.aborted || seq !== requestSeqRef.current) {
      return;
    }

    if (wfRes.status === "fulfilled") {
      setWorkflows(wfRes.value.items);
      setWorkflowMetric({ value: wfRes.value.total });
      setWorkflowsError(null);
    } else {
      setWorkflows([]);
      setWorkflowMetric({ value: null, unavailableReason: "Failed to load workflow total." });
      setWorkflowsError(toErrorMessage(wfRes.reason, "Failed to load workflows."));
    }
    setWorkflowsLoading(false);

    if (runRes.status === "fulfilled") {
      setRunsMetric({ value: runRes.value.total });
    } else {
      setRunsMetric({ value: null, unavailableReason: "Failed to load execution run total." });
    }

    if (repRes.status === "fulfilled") {
      setRepairsMetric({ value: repRes.value.total });
    } else {
      setRepairsMetric({ value: null, unavailableReason: "Failed to load repair proposal total." });
    }

    if (audRes.status === "fulfilled") {
      setAuditEvents(audRes.value.items);
      setAuditError(null);
    } else {
      setAuditEvents([]);
      setAuditError(toErrorMessage(audRes.reason, "Failed to load recent audit activity."));
    }
    setAuditLoading(false);
  }, [apiClient]);

  useEffect(() => {
    void loadDashboard();
    return () => {
      activeControllerRef.current?.abort();
    };
  }, [loadDashboard]);

  const handleImported = (result: ImportWorkflowResult) => {
    setImportOpen(false);
    void loadDashboard();
    navigate(`/workflows/${encodeURIComponent(result.workflow.workflow_id)}`, {
      state: {
        importNotice: result.created
          ? "Workflow imported and initial revision persisted."
          : "Identical recording already imported — opened existing workflow.",
      },
    });
  };

  return (
    <div className="space-y-6">
      <PageHeader
        title="Control Center"
        description="Local-first MANORAX automation workspace overview."
        actions={
          <>
            <Button
              type="button"
              variant="outline"
              size="sm"
              onClick={() => {
                refresh();
                void loadDashboard();
              }}
            >
              <RefreshCw className="h-3.5 w-3.5" aria-hidden="true" />
              Refresh
            </Button>
            <Button type="button" size="sm" onClick={() => setImportOpen(true)}>
              <Upload className="h-3.5 w-3.5" aria-hidden="true" />
              Import recording
            </Button>
          </>
        }
      />

      <DashboardMetrics workflows={workflowMetric} runs={runsMetric} repairs={repairsMetric} />

      <div className="grid gap-6 lg:grid-cols-3">
        <div className="space-y-6 lg:col-span-2">
          <RecentWorkflows
            workflows={workflows}
            loading={workflowsLoading}
            error={workflowsError}
            onRetry={() => void loadDashboard()}
            onOpenImport={() => setImportOpen(true)}
          />

          <Card>
            <CardHeader>
              <CardTitle>Runtime &amp; Session Status</CardTitle>
              <CardDescription>Verified local connectivity and active owner session</CardDescription>
            </CardHeader>
            <CardContent className="flex flex-wrap items-center justify-between gap-4 text-xs">
              <div className="flex items-center gap-2">
                <span className="text-muted-foreground">Backend:</span>
                <StatusBadge state={healthState} schemaVersion={schemaVersion} />
              </div>
              <div>
                <span className="text-muted-foreground">Session expires: </span>
                <span className="font-mono text-foreground">{expiresAt ?? "unknown"}</span>
              </div>
            </CardContent>
          </Card>
        </div>

        <QuickStartPanel
          auditEvents={auditEvents}
          auditLoading={auditLoading}
          auditError={auditError}
          onRetryAudit={() => void loadDashboard()}
        />
      </div>

      <WorkflowImportDialog
        open={importOpen}
        onClose={() => setImportOpen(false)}
        onImported={handleImported}
        onRefreshWorkflows={() => void loadDashboard()}
      />
    </div>
  );
}
