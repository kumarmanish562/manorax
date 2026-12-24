export interface ArtifactMetadataItem {
  artifact_id: string;
  run_id: string;
  display_filename: string;
  content_type: string;
  size_bytes: number;
  sha256: string;
  created_at: string;
}

export interface ArtifactListResponse {
  items: ArtifactMetadataItem[];
  total: number;
}
