import { Link, useParams } from "react-router-dom";
import { EmptyState, PageHeader } from "@/components/common/StatePanels";
import { Badge } from "@/components/ui/badge";
import { Button } from "@/components/ui/button";
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from "@/components/ui/card";
import { useAuth } from "@/features/auth/AuthProvider";
import { useBackendHealth } from "@/hooks/useBackendHealth";

function PlaceholderView({
  title,
  description,
  milestone,
  detail,
}: {
  title: string;
  description: string;
  milestone: string;
  detail: string;
}) {
  return (
    <div className="space-y-6">
      <PageHeader
        title={title}
        description={description}
        actions={<Badge variant="default">Planned in {milestone}</Badge>}
      />
      <EmptyState title={`${title} Interface Scheduled`} description={detail} />
    </div>
  );
}

export function DashboardPage() {
  const { healthState, schemaVersion } = useBackendHealth();
  const { expiresAt } = useAuth();

  return (
    <div className="space-y-6">
      <PageHeader
        title="Control Center"
        description="Local-first MANORAX application foundation (BUILD-008)."
        actions={<Badge variant="default">Foundation Active</Badge>}
      />
      <div className="grid gap-4 md:grid-cols-2">
        <Card>
          <CardHeader>
            <CardTitle>Backend Connectivity</CardTitle>
            <CardDescription>Live readiness from GET /api/v1/health via same-origin proxy.</CardDescription>
          </CardHeader>
          <CardContent className="space-y-1 text-sm">
            <p>
              Status: <span className="font-medium text-foreground">{healthState}</span>
            </p>
            <p>
              Database schema: <span className="font-medium text-foreground">{schemaVersion ?? "unavailable"}</span>
            </p>
          </CardContent>
        </Card>
        <Card>
          <CardHeader>
            <CardTitle>Owner Session</CardTitle>
            <CardDescription>HttpOnly cookie session with in-memory CSRF binding.</CardDescription>
          </CardHeader>
          <CardContent className="space-y-1 text-sm">
            <p>
              Session expires: <span className="font-medium text-foreground">{expiresAt ?? "unknown"}</span>
            </p>
            <p className="text-muted-foreground">
              Dashboard metrics and workflow import will be connected in BUILD-009.
            </p>
          </CardContent>
        </Card>
      </div>
    </div>
  );
}

export function WorkflowsPage() {
  return (
    <PlaceholderView
      title="Workflows"
      description="Import MV3 recordings and inspect deterministic workflows."
      milestone="BUILD-009"
      detail="Workflow import, listing, and revision inspection will be integrated in BUILD-009."
    />
  );
}

export function WorkflowDetailPage() {
  const { workflowId } = useParams();
  return (
    <PlaceholderView
      title={`Workflow: ${workflowId ?? "Unknown"}`}
      description="Deterministic steps, revisions, and execution trigger."
      milestone="BUILD-009"
      detail="Workflow detail and revision views will be integrated in BUILD-009."
    />
  );
}

export function RunsPage() {
  return (
    <PlaceholderView
      title="Execution Runs"
      description="Monitor bounded Playwright execution jobs and run outcomes."
      milestone="BUILD-010"
      detail="Execution run history and live job polling will be integrated in BUILD-010."
    />
  );
}

export function RunDetailPage() {
  const { runId } = useParams();
  return (
    <PlaceholderView
      title={`Run: ${runId ?? "Unknown"}`}
      description="Per-step deterministic execution trace and failure classification."
      milestone="BUILD-010"
      detail="Run detail inspection will be integrated in BUILD-010."
    />
  );
}

export function RepairsPage() {
  return (
    <PlaceholderView
      title="Repair Center"
      description="Deterministic candidate scoring and explicit human approval."
      milestone="BUILD-010"
      detail="Repair proposal review and APPROVE/DENY controls will be integrated in BUILD-010."
    />
  );
}

export function RepairDetailPage() {
  const { proposalId } = useParams();
  return (
    <PlaceholderView
      title={`Repair Proposal: ${proposalId ?? "Unknown"}`}
      description="Hard safety gates, locator diff, and authorization controls."
      milestone="BUILD-010"
      detail="Repair proposal detail and execution controls will be integrated in BUILD-010."
    />
  );
}

export function VerificationPage() {
  return (
    <PlaceholderView
      title="Verification & Promotion"
      description="Independent CSV business outcome verification and revision promotion."
      milestone="BUILD-011"
      detail="Outcome verification, artifact downloads, promotion, and rollback will be integrated in BUILD-011."
    />
  );
}

export function AuditPage() {
  return (
    <PlaceholderView
      title="Audit History"
      description="Append-only lifecycle audit trail."
      milestone="BUILD-011"
      detail="Paginated and filtered audit event views will be integrated in BUILD-011."
    />
  );
}

export function SettingsPage() {
  const { expiresAt } = useAuth();
  return (
    <div className="space-y-6">
      <PageHeader
        title="Local Settings"
        description="Read-only local application environment summary."
      />
      <Card>
        <CardHeader>
          <CardTitle>Transport & Security</CardTitle>
          <CardDescription>Loopback-only Vite proxy and same-origin session controls.</CardDescription>
        </CardHeader>
        <CardContent className="space-y-2 text-sm text-muted-foreground">
          <p>API target: http://127.0.0.1:8000 (via /api/v1 proxy)</p>
          <p>Session expiration: {expiresAt ?? "Not active"}</p>
        </CardContent>
      </Card>
    </div>
  );
}

export function NotFoundPage() {
  return (
    <div className="space-y-6">
      <PageHeader title="Page Not Found" description="The requested route does not exist." />
      <EmptyState
        title="Unknown Route"
        description="Select a section from the sidebar or return to the Control Center."
        action={
          <Link to="/">
            <Button>Return to Dashboard</Button>
          </Link>
        }
      />
    </div>
  );
}
