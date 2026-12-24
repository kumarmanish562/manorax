import { CheckCircle2, XCircle } from "lucide-react";
import { Badge } from "@/components/ui/badge";
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from "@/components/ui/card";
import type { RepairProposalDetailResponse } from "@/features/repairs/repair-types";

export function RepairComparison({ proposal }: { proposal: RepairProposalDetailResponse }) {
  return (
    <div className="space-y-4">
      <Card>
        <CardHeader>
          <CardTitle>Original vs. Candidate Locator Change</CardTitle>
          <CardDescription>
            Read-only comparison of the bounded single-step locator replacement for {proposal.failed_step_id}.
          </CardDescription>
        </CardHeader>
        <CardContent className="grid gap-4 md:grid-cols-2">
          <div className="rounded-lg border border-destructive/40 bg-background/60 p-4 text-xs">
            <div className="flex items-center justify-between gap-2">
              <span className="font-semibold text-foreground">Original Revision</span>
              <Badge variant="neutral" className="font-mono">
                {proposal.original_revision_id}
              </Badge>
            </div>
            <dl className="mt-3 space-y-2">
              <div>
                <dt className="text-muted-foreground">Original locator ({proposal.failed_step_id})</dt>
                <dd className="mt-0.5 font-mono text-sm text-destructive">{proposal.original_locator}</dd>
              </div>
              <div>
                <dt className="text-muted-foreground">Original workflow hash</dt>
                <dd className="mt-0.5 break-all font-mono text-muted-foreground">{proposal.original_workflow_hash}</dd>
              </div>
            </dl>
          </div>

          <div className="rounded-lg border border-success/40 bg-background/60 p-4 text-xs">
            <div className="flex items-center justify-between gap-2">
              <span className="font-semibold text-foreground">Candidate Revision</span>
              <Badge variant="default" className="font-mono">
                {proposal.candidate_revision_id}
              </Badge>
            </div>
            <dl className="mt-3 space-y-2">
              <div>
                <dt className="text-muted-foreground">Proposed locator ({proposal.failed_step_id})</dt>
                <dd className="mt-0.5 font-mono text-sm text-success">{proposal.proposed_locator}</dd>
              </div>
              <div>
                <dt className="text-muted-foreground">Candidate workflow hash</dt>
                <dd className="mt-0.5 break-all font-mono text-muted-foreground">{proposal.candidate_workflow_hash}</dd>
              </div>
            </dl>
          </div>
        </CardContent>
      </Card>

      <div className="grid gap-4 lg:grid-cols-2">
        <Card>
          <CardHeader>
            <CardTitle>Deterministic Rubric Score</CardTitle>
            <CardDescription>
              Rule-based candidate scoring ({proposal.score}/100 points) — not an AI probability.
            </CardDescription>
          </CardHeader>
          <CardContent>
            <dl className="grid grid-cols-2 gap-2 text-xs">
              <div>
                <dt className="text-muted-foreground">Semantic role (0–20)</dt>
                <dd className="font-mono text-foreground">{proposal.score_breakdown.semantic_role_compatibility}</dd>
              </div>
              <div>
                <dt className="text-muted-foreground">Intended action (0–25)</dt>
                <dd className="font-mono text-foreground">{proposal.score_breakdown.intended_action_compatibility}</dd>
              </div>
              <div>
                <dt className="text-muted-foreground">Label similarity (0–20)</dt>
                <dd className="font-mono text-foreground">{proposal.score_breakdown.approved_label_similarity}</dd>
              </div>
              <div>
                <dt className="text-muted-foreground">Container context (0–15)</dt>
                <dd className="font-mono text-foreground">{proposal.score_breakdown.approved_container_context}</dd>
              </div>
              <div>
                <dt className="text-muted-foreground">Locator metadata (0–10)</dt>
                <dd className="font-mono text-foreground">{proposal.score_breakdown.locator_metadata_compatibility}</dd>
              </div>
              <div>
                <dt className="text-muted-foreground">Visibility &amp; enabled (0–10)</dt>
                <dd className="font-mono text-foreground">{proposal.score_breakdown.visibility_and_enabled_state}</dd>
              </div>
            </dl>
          </CardContent>
        </Card>

        <Card>
          <CardHeader>
            <CardTitle>Mandatory Safety Gates</CardTitle>
            <CardDescription>All hard gates must pass before a proposal is eligible for review.</CardDescription>
          </CardHeader>
          <CardContent>
            <ul className="space-y-2 text-xs">
              {proposal.hard_gates.map((gate) => (
                <li key={gate.gate_name} className="flex items-start justify-between gap-2 border-b border-border pb-1.5 last:border-0 last:pb-0">
                  <div className="flex items-center gap-2">
                    {gate.passed ? (
                      <CheckCircle2 className="h-3.5 w-3.5 shrink-0 text-success" aria-hidden="true" />
                    ) : (
                      <XCircle className="h-3.5 w-3.5 shrink-0 text-destructive" aria-hidden="true" />
                    )}
                    <span className="font-mono text-foreground">{gate.gate_name}</span>
                  </div>
                  <span className="text-muted-foreground">{gate.passed ? "PASS" : gate.reason ?? "FAIL"}</span>
                </li>
              ))}
            </ul>
          </CardContent>
        </Card>
      </div>
    </div>
  );
}
