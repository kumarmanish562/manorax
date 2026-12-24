export interface ExecuteWorkflowRequest {
  revision_id: string | null;
}

export interface ExecutionJobResponse {
  job_id: string;
  status: string;
  workflow_id: string;
  revision_id: string;
}

export interface JobStatusResponse {
  job_id: string;
  job_type: string;
  workflow_id: string;
  revision_id: string;
  run_id: string | null;
  status: string;
  error_code: string | null;
  created_at: string;
  updated_at: string;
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

export interface StepSummary {
  step_id: string;
  action: string;
  locator: string | null;
  status: string;
  dispatch_state: string;
  failure_code: string | null;
  reason: string | null;
}

export interface ArtifactSummary {
  artifact_id: string;
  relative_path: string;
  size_bytes: number;
  sha256: string;
}

export interface RunDetailResponse {
  run_id: string;
  workflow_id: string;
  revision_id: string;
  workflow_version: number;
  workflow_hash: string;
  policy_id: string;
  status: string;
  failed_step_id: string | null;
  failure_code: string | null;
  steps: StepSummary[];
  artifacts: ArtifactSummary[];
  repair_eligible: boolean;
  repair_ineligibility_reason: string | null;
  created_at: string;
}
