import { Link } from "react-router-dom";
import { EmptyState, PageHeader } from "@/components/common/StatePanels";
import { Button } from "@/components/ui/button";
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from "@/components/ui/card";
import { useAuth } from "@/features/auth/AuthProvider";
import { useBackendHealth } from "@/hooks/useBackendHealth";

export function SettingsPage() {
  const { expiresAt, logout } = useAuth();
  const { healthState, schemaVersion } = useBackendHealth();

  return (
    <div className="space-y-6">
      <PageHeader
        title="Local Settings"
        description="Read-only local application environment, connectivity, and scope summary."
      />
      <div className="grid gap-4 md:grid-cols-2">
        <Card>
          <CardHeader>
            <CardTitle>Transport &amp; Session</CardTitle>
            <CardDescription>Loopback-only Vite proxy and same-origin session controls.</CardDescription>
          </CardHeader>
          <CardContent className="space-y-2 text-xs text-muted-foreground">
            <p>
              Operating mode: <span className="font-medium text-foreground">Local-first loopback (127.0.0.1)</span>
            </p>
            <p>
              Backend connectivity: <span className="font-medium text-foreground">{healthState}</span>
            </p>
            <p>
              SQLite schema version: <span className="font-mono text-foreground">{schemaVersion ?? "unavailable"}</span>
            </p>
            <p>
              Session expiration: <span className="font-mono text-foreground">{expiresAt ?? "Not active"}</span>
            </p>
            <div className="pt-2">
              <Button type="button" variant="outline" size="sm" onClick={() => void logout()}>
                Invalidate session
              </Button>
            </div>
          </CardContent>
        </Card>
        <Card>
          <CardHeader>
            <CardTitle>Supported Scope &amp; Limitations</CardTitle>
            <CardDescription>Approved P0 deterministic self-healing boundaries.</CardDescription>
          </CardHeader>
          <CardContent className="space-y-2 text-xs text-muted-foreground">
            <p>
              Supported workflow: <span className="font-mono text-foreground">W-01 (http://127.0.0.1:8765/reports)</span>
            </p>
            <p>
              Allowed actions: <span className="font-mono text-foreground">navigate, select_option, download</span>
            </p>
            <p>
              Self-healing scope: <span className="text-foreground">V1-to-V2 locator repair (V2-to-V3 unsupported)</span>
            </p>
            <p>
              Known Windows limitations: <span className="font-mono text-foreground">NTV-064, ART-R01</span>
            </p>
          </CardContent>
        </Card>
      </div>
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
