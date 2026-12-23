import { useState } from "react";
import { useNavigate } from "react-router-dom";
import { LogOut, Menu, RefreshCw } from "lucide-react";
import { StatusBadge } from "@/components/common/StatusBadge";
import { Alert } from "@/components/ui/alert";
import { Button } from "@/components/ui/button";
import { useAuth } from "@/features/auth/AuthProvider";
import { useBackendHealth } from "@/hooks/useBackendHealth";
import { isApiClientError } from "@/lib/api-errors";

export function Header({ onOpenMobileNav }: { onOpenMobileNav: () => void }) {
  const { logout, expiresAt } = useAuth();
  const { healthState, schemaVersion, refresh } = useBackendHealth();
  const navigate = useNavigate();

  const [loggingOut, setLoggingOut] = useState(false);
  const [logoutError, setLogoutError] = useState<string | null>(null);

  async function handleLogout() {
    if (loggingOut) {
      return;
    }
    setLoggingOut(true);
    setLogoutError(null);
    try {
      await logout();
      navigate("/login", { replace: true });
    } catch (err: unknown) {
      setLogoutError(
        isApiClientError(err) ? err.message : "Failed to invalidate session on local backend.",
      );
    } finally {
      setLoggingOut(false);
    }
  }

  return (
    <header className="border-b border-border bg-card px-4 py-3 sm:px-6">
      <div className="flex flex-wrap items-center justify-between gap-3">
        <div className="flex items-center gap-3">
          <Button
            variant="outline"
            size="icon"
            className="lg:hidden"
            onClick={onOpenMobileNav}
            aria-label="Open navigation menu"
          >
            <Menu className="h-4 w-4" aria-hidden="true" />
          </Button>
          <StatusBadge state={healthState} schemaVersion={schemaVersion} />
          <Button
            variant="ghost"
            size="icon"
            onClick={refresh}
            aria-label="Refresh backend health"
            title="Refresh backend health"
          >
            <RefreshCw className="h-3.5 w-3.5" aria-hidden="true" />
          </Button>
        </div>

        <div className="flex items-center gap-3">
          {expiresAt ? (
            <span className="hidden text-xs text-muted-foreground sm:inline">
              Owner session active
            </span>
          ) : null}
          <Button
            variant="outline"
            size="sm"
            onClick={handleLogout}
            disabled={loggingOut}
          >
            <LogOut className="h-3.5 w-3.5" aria-hidden="true" />
            {loggingOut ? "Signing out..." : "Logout"}
          </Button>
        </div>
      </div>

      {logoutError ? (
        <Alert variant="destructive" className="mt-3">
          {logoutError}
        </Alert>
      ) : null}
    </header>
  );
}
