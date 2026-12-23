export interface PromoteRevisionRequest {
  candidate_revision_id: string;
  verification_id: string;
  expected_active_revision_id: string | null;
  confirm_promotion: true;
}

export interface RollbackRevisionRequest {
  target_revision_id: string;
  reason: string;
  expected_active_revision_id: string | null;
  confirm_rollback: true;
}
