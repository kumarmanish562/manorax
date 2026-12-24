export interface ApiErrorEnvelope {
  error_code: string;
  message: string;
  request_id: string;
  details?: string[] | null;
}

export interface HealthResponse {
  status: "ok";
  schema_version: string;
}

export interface BootstrapRequest {
  bootstrap_code: string;
}

export interface SessionBootstrapResponse {
  session_token: string;
  csrf_token: string;
  expires_at: string;
}

export interface SessionStatusResponse {
  authenticated: true;
  csrf_token: string;
  expires_at: string;
}

export interface LogoutResponse {
  status: "invalidated";
}
