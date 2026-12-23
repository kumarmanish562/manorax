import { CheckCircle2, GitBranch, Play, Wrench } from "lucide-react";
import { Card, CardContent, CardHeader, CardTitle } from "@/components/ui/card";

export interface MetricCardData {
  value: number | null;
  unavailableReason?: string;
}

function MetricCard({
  title,
  metric,
  subtitle,
  icon: Icon,
}: {
  title: string;
  metric: MetricCardData;
  subtitle: string;
  icon: React.ComponentType<{ className?: string }>;
}) {
  return (
    <Card>
      <CardHeader className="flex flex-row items-center justify-between space-y-0 pb-2">
        <CardTitle className="text-sm font-medium text-muted-foreground">{title}</CardTitle>
        <Icon className="h-4 w-4 text-primary" aria-hidden="true" />
      </CardHeader>
      <CardContent>
        {metric.value !== null ? (
          <div className="text-2xl font-bold text-foreground">{metric.value}</div>
        ) : (
          <div className="text-base font-semibold text-warning">Unavailable</div>
        )}
        <p className="mt-1 text-xs text-muted-foreground">
          {metric.value !== null ? subtitle : metric.unavailableReason ?? subtitle}
        </p>
      </CardContent>
    </Card>
  );
}

export function DashboardMetrics({
  workflows,
  runs,
  repairs,
}: {
  workflows: MetricCardData;
  runs: MetricCardData;
  repairs: MetricCardData;
}) {
  const verifiedOutcomes: MetricCardData = {
    value: null,
    unavailableReason: "Global verification total is not exposed by the current API.",
  };

  return (
    <div className="grid gap-4 sm:grid-cols-2 xl:grid-cols-4">
      <MetricCard
        title="Persisted Workflows"
        metric={workflows}
        subtitle="Authoritative total from /api/v1/workflows"
        icon={GitBranch}
      />
      <MetricCard
        title="Execution Runs"
        metric={runs}
        subtitle="Authoritative total from /api/v1/runs"
        icon={Play}
      />
      <MetricCard
        title="Repair Proposals"
        metric={repairs}
        subtitle="Authoritative total from /api/v1/repair-proposals"
        icon={Wrench}
      />
      <MetricCard
        title="Verified Outcomes"
        metric={verifiedOutcomes}
        subtitle="Per-run verification available in BUILD-011"
        icon={CheckCircle2}
      />
    </div>
  );
}
