import { useCallback, useEffect, useRef, useState } from "react";
import { Download, FileText } from "lucide-react";
import { ErrorState, LoadingState } from "@/components/common/StatePanels";
import { Alert } from "@/components/ui/alert";
import { Badge } from "@/components/ui/badge";
import { Button } from "@/components/ui/button";
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from "@/components/ui/card";
import { useAuth } from "@/features/auth/AuthProvider";
import { downloadRunArtifact, listRunArtifacts } from "@/features/artifacts/artifact-api";
import type { ArtifactMetadataItem } from "@/features/artifacts/artifact-types";
import { ApiClientError } from "@/lib/api-errors";

export function ArtifactPanel({ runId }: { runId: string }) {
  const { apiClient } = useAuth();
  const [artifacts, setArtifacts] = useState<ArtifactMetadataItem[]>([]);
  const [loading, setLoading] = useState(true);
  const [loadError, setLoadError] = useState<string | null>(null);
  const [downloadingId, setDownloadingId] = useState<string | null>(null);
  const [downloadError, setDownloadError] = useState<string | null>(null);

  const controllerRef = useRef<AbortController | null>(null);
  const activeObjectUrlsRef = useRef<Set<string>>(new Set());

  const loadArtifacts = useCallback(async () => {
    controllerRef.current?.abort();
    const controller = new AbortController();
    controllerRef.current = controller;

    setLoading(true);
    setLoadError(null);
    try {
      const res = await listRunArtifacts(apiClient, runId, controller.signal);
      if (!controller.signal.aborted) {
        setArtifacts(res.items);
      }
    } catch (err) {
      if (err instanceof DOMException && err.name === "AbortError") return;
      setLoadError(err instanceof ApiClientError ? err.message : "Failed to load run artifacts.");
    } finally {
      if (!controller.signal.aborted) {
        setLoading(false);
      }
    }
  }, [apiClient, runId]);

  useEffect(() => {
    void loadArtifacts();
    const urls = activeObjectUrlsRef.current;
    return () => {
      controllerRef.current?.abort();
      for (const url of urls) {
        URL.revokeObjectURL(url);
      }
      urls.clear();
    };
  }, [loadArtifacts]);

  const handleDownload = async (artifact: ArtifactMetadataItem) => {
    if (downloadingId) return;
    setDownloadingId(artifact.artifact_id);
    setDownloadError(null);

    let objectUrl: string | null = null;
    try {
      const res = await downloadRunArtifact(
        apiClient,
        runId,
        artifact.artifact_id,
        artifact.display_filename,
      );
      objectUrl = URL.createObjectURL(res.blob);
      activeObjectUrlsRef.current.add(objectUrl);

      const anchor = document.createElement("a");
      anchor.href = objectUrl;
      anchor.download = res.filename;
      document.body.appendChild(anchor);
      anchor.click();
      document.body.removeChild(anchor);
    } catch (err) {
      setDownloadError(err instanceof ApiClientError ? err.message : "Artifact download failed.");
    } finally {
      if (objectUrl) {
        URL.revokeObjectURL(objectUrl);
        activeObjectUrlsRef.current.delete(objectUrl);
      }
      setDownloadingId(null);
    }
  };

  return (
    <Card>
      <CardHeader>
        <CardTitle>Execution Artifacts</CardTitle>
        <CardDescription>
          Authenticated same-origin artifact retrieval with backend path, size, and SHA-256 integrity validation.
          Artifact existence alone does not imply independent verification.
        </CardDescription>
      </CardHeader>
      <CardContent className="space-y-3 text-xs">
        {loading ? <LoadingState label="Loading run artifacts" /> : null}
        {!loading && loadError ? <ErrorState message={loadError} onRetry={() => void loadArtifacts()} /> : null}
        {downloadError ? <Alert variant="destructive">{downloadError}</Alert> : null}

        {!loading && !loadError && artifacts.length === 0 ? (
          <p className="text-sm text-muted-foreground">No artifacts were recorded for this run.</p>
        ) : null}

        {!loading && !loadError && artifacts.length > 0 ? (
          <ul className="divide-y divide-border">
            {artifacts.map((art) => (
              <li
                key={art.artifact_id}
                className="flex flex-col gap-3 py-3 first:pt-0 last:pb-0 sm:flex-row sm:items-center sm:justify-between"
              >
                <div className="min-w-0 space-y-1">
                  <div className="flex flex-wrap items-center gap-2">
                    <FileText className="h-4 w-4 shrink-0 text-primary" aria-hidden="true" />
                    <span className="font-mono text-sm font-medium text-foreground">{art.display_filename}</span>
                    <Badge variant="neutral">{art.artifact_id}</Badge>
                    <Badge variant="default">{art.content_type}</Badge>
                  </div>
                  <p className="font-mono text-muted-foreground">
                    {art.size_bytes} B · sha256: {art.sha256}
                  </p>
                </div>
                <Button
                  type="button"
                  variant="outline"
                  size="sm"
                  disabled={downloadingId === art.artifact_id}
                  onClick={() => void handleDownload(art)}
                >
                  <Download className="h-3.5 w-3.5" aria-hidden="true" />
                  {downloadingId === art.artifact_id ? "Downloading..." : "Download artifact"}
                </Button>
              </li>
            ))}
          </ul>
        ) : null}
      </CardContent>
    </Card>
  );
}
