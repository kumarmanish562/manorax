export type VerificationStatus = "VERIFIED" | "NOT_VERIFIED" | "BLOCKED";
export type CheckStatus = "PASSED" | "FAILED" | "SKIPPED";

export interface VerificationCheck {
  check_id: string;
  status: CheckStatus;
  detail: string | null;
}

export interface VerificationDetailResponse {
  verification_id: string;
  run_id: string;
  workflow_id: string;
  workflow_version: number;
  workflow_hash: string;
  policy_id: string;
  policy_hash: string;
  outcome_spec_id: string;
  outcome_spec_version: string;
  outcome_spec_hash: string;
  artifact_id: string | null;
  artifact_relative_path: string | null;
  artifact_size_bytes: number | null;
  artifact_sha256: string | null;
  repair_proposal_id: string | null;
  approval_id: string | null;
  promotion_eligible: boolean;
  status: VerificationStatus;
  failure_code: string | null;
  failure_reason: string | null;
  expected_row_count: number;
  observed_row_count: number | null;
  expected_total_amount: string;
  observed_total_amount: string | null;
  checks: VerificationCheck[];
  verified_at: string;
}
