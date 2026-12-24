import { Link } from "react-router-dom";
import { ArrowRight } from "lucide-react";
import { Badge } from "@/components/ui/badge";
import type { WorkflowSummary } from "@/features/workflows/workflow-types";

export function WorkflowTable({ workflows }: { workflows: WorkflowSummary[] }) {
  return (
    <div className="overflow-x-auto rounded-lg border border-border bg-card">
      <table className="w-full border-collapse text-left text-sm">
        <thead className="border-b border-border bg-background/60 text-xs uppercase tracking-wide text-muted-foreground">
          <tr>
            <th className="px-4 py-3 font-medium">Workflow</th>
            <th className="px-4 py-3 font-medium">Active Revision</th>
            <th className="px-4 py-3 font-medium">Lifecycle</th>
            <th className="px-4 py-3 font-medium">Created</th>
            <th className="px-4 py-3 text-right font-medium">Action</th>
          </tr>
        </thead>
        <tbody className="divide-y divide-border">
          {workflows.map((wf) => (
            <tr key={wf.workflow_id} className="hover:bg-background/40">
              <td className="px-4 py-3">
                <Link
                  to={`/workflows/${encodeURIComponent(wf.workflow_id)}`}
                  className="font-medium text-foreground hover:text-primary hover:underline"
                >
                  {wf.name}
                </Link>
                <div className="mt-0.5 font-mono text-xs text-muted-foreground">{wf.workflow_id}</div>
              </td>
              <td className="px-4 py-3 font-mono text-xs text-foreground">
                {wf.active_revision_id ? (
                  <span>
                    {wf.active_revision_id}
                    {wf.active_version !== null ? ` (v${wf.active_version})` : ""}
                  </span>
                ) : (
                  <span className="text-muted-foreground">None</span>
                )}
              </td>
              <td className="px-4 py-3">
                {wf.active_lifecycle_status ? (
                  <Badge variant="default">{wf.active_lifecycle_status}</Badge>
                ) : (
                  <Badge variant="neutral">UNKNOWN</Badge>
                )}
              </td>
              <td className="px-4 py-3 font-mono text-xs text-muted-foreground">
                {wf.created_at.slice(0, 19).replace("T", " ")}
              </td>
              <td className="px-4 py-3 text-right">
                <Link
                  to={`/workflows/${encodeURIComponent(wf.workflow_id)}`}
                  className="inline-flex items-center gap-1 text-xs font-medium text-primary hover:underline"
                >
                  View workflow
                  <ArrowRight className="h-3.5 w-3.5" aria-hidden="true" />
                </Link>
              </td>
            </tr>
          ))}
        </tbody>
      </table>
    </div>
  );
}
