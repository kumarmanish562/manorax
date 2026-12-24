import { CheckCircle2, MinusCircle, XCircle } from "lucide-react";
import { Badge } from "@/components/ui/badge";
import type { VerificationCheck } from "@/features/verification/verification-types";

export function VerificationChecks({ checks }: { checks: VerificationCheck[] }) {
  if (checks.length === 0) {
    return (
      <p className="text-xs text-muted-foreground">
        No individual verification checks were returned by the backend.
      </p>
    );
  }

  return (
    <ul className="space-y-2 text-xs">
      {checks.map((chk) => (
        <li
          key={chk.check_id}
          className="flex flex-col gap-1 rounded-md border border-border bg-background/60 px-3 py-2 sm:flex-row sm:items-center sm:justify-between"
        >
          <div className="flex items-center gap-2">
            {chk.status === "PASSED" ? (
              <CheckCircle2 className="h-3.5 w-3.5 shrink-0 text-success" aria-hidden="true" />
            ) : chk.status === "FAILED" ? (
              <XCircle className="h-3.5 w-3.5 shrink-0 text-destructive" aria-hidden="true" />
            ) : (
              <MinusCircle className="h-3.5 w-3.5 shrink-0 text-muted-foreground" aria-hidden="true" />
            )}
            <span className="font-mono font-medium text-foreground">{chk.check_id}</span>
          </div>
          <div className="flex items-center gap-2">
            {chk.detail ? <span className="text-muted-foreground">{chk.detail}</span> : null}
            <Badge
              variant={
                chk.status === "PASSED" ? "success" : chk.status === "FAILED" ? "destructive" : "neutral"
              }
            >
              {chk.status}
            </Badge>
          </div>
        </li>
      ))}
    </ul>
  );
}
