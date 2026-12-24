export interface WorkflowSummary {
  workflow_id: string;
  name: string;
  active_revision_id: string | null;
  active_version: number | null;
  active_lifecycle_status: string | null;
  created_at: string;
}

export interface WorkflowListResponse {
  items: WorkflowSummary[];
  total: number;
  limit: number;
  offset: number;
}

export interface WorkflowStepSummary {
  id: string;
  action: string;
  url: string | null;
  locator: string | null;
  value: string | null;
  artifact_id: string | null;
  source_event_ids: string[];
}

export interface CsvVerificationConfig {
  type: string;
  artifact_id: string;
  fixture_id: string;
  expected_filename: string;
  expected_headers: string[];
  expected_row_count: number;
  expected_period: string;
  expected_category: string;
  expected_total_amount: string;
}

export interface WorkflowMetadata {
  input_classification: string;
  source_schema_version: string;
  generator_version: string;
  policy_id: string;
}

export interface WorkflowDetailResponse {
  workflow_id: string;
  name: string;
  schema_version: string;
  active_revision_id: string | null;
  active_version: number | null;
  active_lifecycle_status: string | null;
  active_workflow_hash: string | null;
  source_session_id: string;
  allowed_origins: string[];
  steps: WorkflowStepSummary[];
  verification: CsvVerificationConfig;
  metadata: WorkflowMetadata;
  created_at: string;
}

export interface RevisionSummary {
  revision_id: string;
  workflow_id: string;
  version: number;
  workflow_hash: string;
  parent_revision_id: string | null;
  repair_proposal_id: string | null;
  lifecycle_status: string;
  created_at: string;
}

export interface RevisionListResponse {
  items: RevisionSummary[];
  total: number;
  limit: number;
  offset: number;
}

export interface RevisionDetailResponse {
  revision_id: string;
  workflow_id: string;
  version: number;
  workflow_hash: string;
  parent_revision_id: string | null;
  repair_proposal_id: string | null;
  lifecycle_status: string;
  source_session_id: string;
  allowed_origins: string[];
  steps: WorkflowStepSummary[];
  verification: CsvVerificationConfig;
  metadata: WorkflowMetadata;
  created_at: string;
}

export interface RunSummary {
  run_id: string;
  workflow_id: string;
  revision_id: string;
  status: string;
  failed_step_id: string | null;
  failure_code: string | null;
  created_at: string;
}

export interface RunListResponse {
  items: RunSummary[];
  total: number;
  limit: number;
  offset: number;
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

export interface AuditEventItem {
  event_id: number;
  event_type: string;
  workflow_id: string | null;
  revision_id: string | null;
  run_id: string | null;
  proposal_id: string | null;
  approval_id: string | null;
  verification_id: string | null;
  detail: Record<string, unknown>;
  created_at: string;
}

export interface AuditEventListResponse {
  items: AuditEventItem[];
  total: number;
  limit: number;
  offset: number;
}

export interface ImportWorkflowResult {
  workflow: WorkflowDetailResponse;
  created: boolean;
  status: number;
}

export interface RecorderSessionPreview {
  schemaVersion: string;
  sessionId: string;
  status: string;
  allowedOrigin: string;
  eventCount: number;
  actionTypes: string[];
  durationSeconds: number | null;
}
