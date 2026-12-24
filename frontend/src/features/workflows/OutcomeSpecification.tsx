import { Card, CardContent, CardDescription, CardHeader, CardTitle } from "@/components/ui/card";
import type { CsvVerificationConfig } from "@/features/workflows/workflow-types";

export function OutcomeSpecification({
  verification,
}: {
  verification: CsvVerificationConfig | null | undefined;
}) {
  if (!verification) {
    return (
      <Card>
        <CardHeader>
          <CardTitle>Outcome Specification</CardTitle>
          <CardDescription>Read-only business outcome verification contract</CardDescription>
        </CardHeader>
        <CardContent className="text-sm text-muted-foreground">
          Outcome specification details are unavailable for this workflow response.
        </CardContent>
      </Card>
    );
  }

  return (
    <Card>
      <CardHeader>
        <CardTitle>Outcome Specification</CardTitle>
        <CardDescription>
          Read-only deterministic verification contract enforced independently after execution.
        </CardDescription>
      </CardHeader>
      <CardContent>
        <dl className="grid gap-4 text-xs sm:grid-cols-2 lg:grid-cols-3">
          <div>
            <dt className="text-muted-foreground">Verification type</dt>
            <dd className="mt-0.5 font-mono text-foreground">{verification.type}</dd>
          </div>
          <div>
            <dt className="text-muted-foreground">Artifact ID</dt>
            <dd className="mt-0.5 font-mono text-foreground">{verification.artifact_id}</dd>
          </div>
          <div>
            <dt className="text-muted-foreground">Fixture ID</dt>
            <dd className="mt-0.5 font-mono text-foreground">{verification.fixture_id}</dd>
          </div>
          <div>
            <dt className="text-muted-foreground">Expected filename</dt>
            <dd className="mt-0.5 font-mono text-foreground">{verification.expected_filename}</dd>
          </div>
          <div>
            <dt className="text-muted-foreground">Expected period</dt>
            <dd className="mt-0.5 font-mono text-foreground">{verification.expected_period}</dd>
          </div>
          <div>
            <dt className="text-muted-foreground">Expected category</dt>
            <dd className="mt-0.5 font-mono text-foreground">{verification.expected_category}</dd>
          </div>
          <div>
            <dt className="text-muted-foreground">Expected row count</dt>
            <dd className="mt-0.5 font-mono text-foreground">{verification.expected_row_count}</dd>
          </div>
          <div>
            <dt className="text-muted-foreground">Expected total amount</dt>
            <dd className="mt-0.5 font-mono text-foreground">{verification.expected_total_amount}</dd>
          </div>
          <div className="sm:col-span-2 lg:col-span-3">
            <dt className="text-muted-foreground">Expected CSV headers (ordered)</dt>
            <dd className="mt-1 flex flex-wrap gap-1.5">
              {verification.expected_headers.map((header) => (
                <span
                  key={header}
                  className="rounded border border-border bg-background/70 px-2 py-0.5 font-mono text-foreground"
                >
                  {header}
                </span>
              ))}
            </dd>
          </div>
        </dl>
      </CardContent>
    </Card>
  );
}
