import { Badge } from "@/components/ui/badge";

export type HealthConnectionState = "checking" | "connected" | "disconnected" | "unexpected";

export function StatusBadge({
  state,
  schemaVersion,
}: {
  state: HealthConnectionState;
  schemaVersion?: string;
}) {
  if (state === "connected") {
    return (
      <Badge variant="success" aria-label="Backend health: Connected">
        <span className="h-2 w-2 rounded-full bg-success" aria-hidden="true" />
        Connected{schemaVersion ? ` · v${schemaVersion}` : ""}
      </Badge>
    );
  }
  if (state === "checking") {
    return (
      <Badge variant="neutral" aria-label="Backend health: Checking connection">
        <span className="h-2 w-2 rounded-full bg-muted-foreground" aria-hidden="true" />
        Checking connection
      </Badge>
    );
  }
  if (state === "unexpected") {
    return (
      <Badge variant="warning" aria-label="Backend health: Unexpected response">
        <span className="h-2 w-2 rounded-full bg-warning" aria-hidden="true" />
        Unexpected response
      </Badge>
    );
  }
  return (
    <Badge variant="destructive" aria-label="Backend health: Disconnected">
      <span className="h-2 w-2 rounded-full bg-destructive" aria-hidden="true" />
      Disconnected
    </Badge>
  );
}
