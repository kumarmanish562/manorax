export type ApprovalDecision = "APPROVE" | "DENY";

export interface HardGateResult {
  gate_name: string;
  passed: boolean;
  reason: string | null;
}

export interface ScoreBreakdown {
  semantic_role_compatibility: number;
  intended_action_compatibility: number;
  approved_label_similarity: number;
  approved_container_context: number;
  locator_metadata_compatibility: number;
  visibility_and_enabled_state: number;
  total_score: number;
}

export interface RepairProposalSummary {
  proposal_id: string;
  failed_run_id: string;
  workflow_id: string;
  original_revision_id: string;
  candidate_revision_id: string;
  original_locator: string;
  proposed_locator: string;
  score: number;
  lifecycle_status: string;
  created_at: string;
  expires_at: string;
}

export interface RepairProposalListResponse {
  items: RepairProposalSummary[];
  total: number;
  limit: number;
  offset: number;
}

export interface RepairProposalDetailResponse {
  proposal_id: string;
  failed_run_id: string;
  workflow_id: string;
  original_revision_id: string;
  candidate_revision_id: string;
  original_workflow_version: number;
  original_workflow_hash: string;
  candidate_workflow_hash: string;
  policy_id: string;
  policy_hash: string;
  failed_step_id: string;
  original_locator: string;
  proposed_locator: string;
  score: number;
  score_breakdown: ScoreBreakdown;
  hard_gates: HardGateResult[];
  proposal_hash: string;
  lifecycle_status: string;
  latest_approval_id: string | null;
  latest_decision: string | null;
  created_at: string;
  expires_at: string;
}

export interface ApprovalSummaryResponse {
  approval_id: string;
  proposal_id: string;
  decision: ApprovalDecision;
  lifecycle_status: string;
  decided_at: string;
  expires_at: string;
}

export interface ExecuteRepairedRunRequest {
  approval_id: string;
  confirm_execution: true;
}
