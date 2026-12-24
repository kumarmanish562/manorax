import { useEffect, useId, useRef, useState } from "react";
import { AlertTriangle, CheckCircle2, ShieldAlert, X } from "lucide-react";
import { FileDropzone } from "@/components/common/FileDropzone";
import { Alert } from "@/components/ui/alert";
import { Badge } from "@/components/ui/badge";
import { Button } from "@/components/ui/button";
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from "@/components/ui/card";
import { useAuth } from "@/features/auth/AuthProvider";
import {
  MAX_RECORDING_FILE_BYTES,
  parseAndPreviewRecording,
  validateRecordingMetadata,
} from "@/features/workflows/recorder-validation";
import { importWorkflowRecording } from "@/features/workflows/workflow-api";
import type { ImportWorkflowResult, RecorderSessionPreview } from "@/features/workflows/workflow-types";
import { ApiClientError } from "@/lib/api-errors";

export function WorkflowImportDialog({
  open,
  onClose,
  onImported,
  onRefreshWorkflows,
}: {
  open: boolean;
  onClose: () => void;
  onImported: (result: ImportWorkflowResult) => void;
  onRefreshWorkflows?: () => void;
}) {
  const { apiClient } = useAuth();
  const titleId = useId();
  const closeButtonRef = useRef<HTMLButtonElement | null>(null);
  const previousFocusRef = useRef<HTMLElement | null>(null);
  const submitLockRef = useRef(false);

  const [selectedFile, setSelectedFile] = useState<File | null>(null);
  const [parsedSession, setParsedSession] = useState<Record<string, unknown> | null>(null);
  const [preview, setPreview] = useState<RecorderSessionPreview | null>(null);
  const [validationError, setValidationError] = useState<string | null>(null);
  const [submitError, setSubmitError] = useState<string | null>(null);
  const [uncertainOutcome, setUncertainOutcome] = useState(false);
  const [isSubmitting, setIsSubmitting] = useState(false);

  const resetSelection = () => {
    setSelectedFile(null);
    setParsedSession(null);
    setPreview(null);
    setValidationError(null);
    setSubmitError(null);
    setUncertainOutcome(false);
  };

  useEffect(() => {
    if (!open) {
      return;
    }
    previousFocusRef.current = document.activeElement instanceof HTMLElement ? document.activeElement : null;
    closeButtonRef.current?.focus();

    const handleKeyDown = (event: KeyboardEvent) => {
      if (event.key === "Escape" && !submitLockRef.current) {
        onClose();
      }
    };
    window.addEventListener("keydown", handleKeyDown);
    return () => {
      window.removeEventListener("keydown", handleKeyDown);
      previousFocusRef.current?.focus();
    };
  }, [open, onClose]);

  if (!open) {
    return null;
  }

  const handleFileSelected = async (file: File) => {
    setSelectedFile(file);
    setParsedSession(null);
    setPreview(null);
    setSubmitError(null);
    setUncertainOutcome(false);

    const metaErr = validateRecordingMetadata(file);
    if (metaErr) {
      setValidationError(metaErr);
      return;
    }

    try {
      const text = await file.text();
      const result = parseAndPreviewRecording(text);
      if (!result.ok) {
        setValidationError(result.error);
        return;
      }
      setValidationError(null);
      setParsedSession(result.session);
      setPreview(result.preview);
    } catch {
      setValidationError("Unable to read the selected recording file.");
    }
  };

  const handleSubmit = async () => {
    if (!parsedSession || submitLockRef.current) {
      return;
    }
    submitLockRef.current = true;
    setIsSubmitting(true);
    setSubmitError(null);
    setUncertainOutcome(false);

    try {
      const result = await importWorkflowRecording(apiClient, parsedSession);
      resetSelection();
      onImported(result);
    } catch (err) {
      if (err instanceof ApiClientError) {
        if (err.status === 0 || err.status === 502 || err.status === 504) {
          setUncertainOutcome(true);
          setSubmitError(
            "The import request lost connection before receiving a response and may have completed on the backend. Refresh the workflow list before trying again.",
          );
        } else {
          setSubmitError(err.message);
        }
      } else {
        setSubmitError("Workflow import failed.");
      }
    } finally {
      submitLockRef.current = false;
      setIsSubmitting(false);
    }
  };

  return (
    <div
      className="fixed inset-0 z-50 flex items-center justify-center bg-black/70 p-4"
      role="dialog"
      aria-modal="true"
      aria-labelledby={titleId}
    >
      <Card className="max-h-[90vh] w-full max-w-xl overflow-y-auto shadow-xl">
        <CardHeader className="flex flex-row items-start justify-between gap-4 border-b border-border pb-4">
          <div>
            <CardTitle id={titleId}>Import Browser Recording</CardTitle>
            <CardDescription className="mt-1">
              Import a stopped MANORAX Chrome MV3 recorder export JSON to generate a deterministic workflow revision.
            </CardDescription>
          </div>
          <Button
            ref={closeButtonRef}
            type="button"
            variant="ghost"
            size="icon"
            disabled={isSubmitting}
            onClick={onClose}
            aria-label="Close import dialog"
          >
            <X className="h-4 w-4" aria-hidden="true" />
          </Button>
        </CardHeader>

        <CardContent className="space-y-4 pt-4">
          <div className="rounded-md border border-border bg-background/60 p-3 text-xs text-muted-foreground">
            <p className="font-medium text-foreground">How to export from the MANORAX extension</p>
            <p className="mt-1">
              Record your demonstration in the MANORAX Chrome MV3 extension, stop the session, and export the JSON file.
              Importing a recording generates a workflow revision only — it does not execute browser actions, approve
              repairs, or promote revisions.
            </p>
          </div>

          <FileDropzone
            selectedFile={selectedFile}
            onSelectFile={handleFileSelected}
            onClearFile={resetSelection}
            disabled={isSubmitting}
            maxSizeLabel={`Maximum file size: ${Math.round(MAX_RECORDING_FILE_BYTES / 1024)} KB (schema v0.1.0, max 50 events)`}
          />

          {validationError ? (
            <Alert variant="destructive" className="flex items-start gap-2">
              <ShieldAlert className="mt-0.5 h-4 w-4 shrink-0" aria-hidden="true" />
              <span>{validationError}</span>
            </Alert>
          ) : null}

          {preview ? (
            <div className="space-y-2 rounded-md border border-border bg-background/60 p-3 text-xs">
              <div className="flex flex-wrap items-center justify-between gap-2">
                <span className="font-semibold text-foreground">Untrusted Client Preview</span>
                <Badge variant="warning">Pending backend validation</Badge>
              </div>
              <dl className="grid grid-cols-2 gap-x-4 gap-y-1.5 pt-1">
                <div>
                  <dt className="text-muted-foreground">Schema version</dt>
                  <dd className="font-mono text-foreground">{preview.schemaVersion}</dd>
                </div>
                <div>
                  <dt className="text-muted-foreground">Session ID</dt>
                  <dd className="truncate font-mono text-foreground">{preview.sessionId}</dd>
                </div>
                <div>
                  <dt className="text-muted-foreground">Recording state</dt>
                  <dd className="font-medium text-foreground">{preview.status}</dd>
                </div>
                <div>
                  <dt className="text-muted-foreground">Recorded events</dt>
                  <dd className="font-medium text-foreground">{preview.eventCount}</dd>
                </div>
                <div>
                  <dt className="text-muted-foreground">Approved origin</dt>
                  <dd className="truncate font-mono text-foreground">{preview.allowedOrigin}</dd>
                </div>
                <div>
                  <dt className="text-muted-foreground">Duration</dt>
                  <dd className="font-medium text-foreground">
                    {preview.durationSeconds !== null ? `${preview.durationSeconds}s` : "Unavailable"}
                  </dd>
                </div>
              </dl>
              <div className="pt-1">
                <span className="text-muted-foreground">Event types: </span>
                <span className="font-mono text-foreground">{preview.actionTypes.join(", ")}</span>
              </div>
            </div>
          ) : null}

          {submitError ? (
            <Alert variant={uncertainOutcome ? "warning" : "destructive"} className="space-y-2">
              <div className="flex items-start gap-2">
                <AlertTriangle className="mt-0.5 h-4 w-4 shrink-0" aria-hidden="true" />
                <span>{submitError}</span>
              </div>
              {uncertainOutcome && onRefreshWorkflows ? (
                <div>
                  <Button
                    type="button"
                    variant="outline"
                    size="sm"
                    onClick={() => {
                      onRefreshWorkflows();
                      onClose();
                    }}
                  >
                    Refresh workflow list
                  </Button>
                </div>
              ) : null}
            </Alert>
          ) : null}

          <div className="flex flex-wrap items-center justify-end gap-2 border-t border-border pt-3">
            <Button type="button" variant="outline" disabled={isSubmitting} onClick={onClose}>
              Cancel
            </Button>
            <Button
              type="button"
              disabled={!parsedSession || Boolean(validationError) || isSubmitting}
              onClick={handleSubmit}
            >
              <CheckCircle2 className="h-4 w-4" aria-hidden="true" />
              {isSubmitting ? "Importing..." : "Import workflow"}
            </Button>
          </div>
        </CardContent>
      </Card>
    </div>
  );
}
