import { useState, type FormEvent } from "react";
import { Navigate, useNavigate } from "react-router-dom";
import { KeyRound, ShieldCheck } from "lucide-react";
import { Alert } from "@/components/ui/alert";
import { Button } from "@/components/ui/button";
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from "@/components/ui/card";
import { Input } from "@/components/ui/input";
import { Label } from "@/components/ui/label";
import { StatusBadge } from "@/components/common/StatusBadge";
import { LoadingState } from "@/components/common/StatePanels";
import { useAuth } from "@/features/auth/AuthProvider";
import { useBackendHealth } from "@/hooks/useBackendHealth";
import { isApiClientError } from "@/lib/api-errors";

export function LoginPage() {
  const { status, bootstrap } = useAuth();
  const { healthState, schemaVersion } = useBackendHealth();
  const navigate = useNavigate();

  const [code, setCode] = useState("");
  const [submitting, setSubmitting] = useState(false);
  const [errorMessage, setErrorMessage] = useState<string | null>(null);

  if (status === "loading") {
    return (
      <div className="flex min-h-screen items-center justify-center bg-background p-4">
        <div className="w-full max-w-md">
          <LoadingState label="Checking existing owner session" />
        </div>
      </div>
    );
  }

  if (status === "authenticated") {
    return <Navigate to="/" replace />;
  }

  async function handleSubmit(event: FormEvent<HTMLFormElement>) {
    event.preventDefault();
    if (submitting) {
      return;
    }
    const trimmed = code.trim();
    if (!trimmed) {
      setErrorMessage("Enter the one-time bootstrap code from your local MANORAX terminal.");
      return;
    }

    setSubmitting(true);
    setErrorMessage(null);
    try {
      await bootstrap(trimmed);
      setCode("");
      navigate("/", { replace: true });
    } catch (err: unknown) {
      setCode("");
      if (isApiClientError(err)) {
        setErrorMessage(err.message);
      } else {
        setErrorMessage("Authentication failed. Verify your local bootstrap code and try again.");
      }
    } finally {
      setSubmitting(false);
    }
  }

  return (
    <main className="flex min-h-screen flex-col items-center justify-center bg-background p-4">
      <div className="w-full max-w-md space-y-4">
        <div className="flex items-center justify-between">
          <div>
            <p className="text-lg font-bold tracking-wider text-primary">MANORAX</p>
            <p className="text-xs text-muted-foreground">Automate once. Evolve forever.</p>
          </div>
          <StatusBadge state={healthState} schemaVersion={schemaVersion} />
        </div>

        <Card>
          <CardHeader>
            <CardTitle className="flex items-center gap-2 text-lg">
              <ShieldCheck className="h-5 w-5 text-primary" aria-hidden="true" />
              Local Owner Authentication
            </CardTitle>
            <CardDescription>
              Enter the single-use bootstrap code printed in the local MANORAX FastAPI startup terminal.
            </CardDescription>
          </CardHeader>
          <CardContent>
            <form onSubmit={handleSubmit} className="space-y-4" noValidate>
              {errorMessage ? (
                <Alert variant="destructive" role="alert">
                  {errorMessage}
                </Alert>
              ) : null}

              <div className="space-y-2">
                <Label htmlFor="bootstrap-code">Owner Bootstrap Code</Label>
                <div className="relative">
                  <Input
                    id="bootstrap-code"
                    name="bootstrap_code"
                    type="password"
                    autoComplete="one-time-code"
                    placeholder="Paste one-time terminal code"
                    value={code}
                    onChange={(e) => setCode(e.target.value)}
                    disabled={submitting}
                    required
                    aria-describedby="bootstrap-help"
                  />
                </div>
                <p id="bootstrap-help" className="text-xs text-muted-foreground">
                  Bootstrap codes are single-use, short-lived, and never stored in browser storage.
                </p>
              </div>

              <Button type="submit" className="w-full" disabled={submitting}>
                <KeyRound className="h-4 w-4" aria-hidden="true" />
                {submitting ? "Authenticating..." : "Authenticate Local Session"}
              </Button>
            </form>
          </CardContent>
        </Card>
      </div>
    </main>
  );
}
