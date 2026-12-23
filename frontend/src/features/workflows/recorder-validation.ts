import type { RecorderSessionPreview } from "@/features/workflows/workflow-types";

// Backend max_request_body_bytes is 262,144 bytes; leave headroom for { "session": ... } envelope.
export const MAX_RECORDING_FILE_BYTES = 220 * 1024;
export const MAX_RECORDING_EVENTS = 50;

export type RecordingValidationResult =
  | {
      ok: true;
      session: Record<string, unknown>;
      preview: RecorderSessionPreview;
    }
  | {
      ok: false;
      error: string;
    };

function isPlainObject(value: unknown): value is Record<string, unknown> {
  return typeof value === "object" && value !== null && !Array.isArray(value);
}

function computeDurationSeconds(events: unknown[]): number | null {
  if (events.length < 2) {
    return events.length === 1 ? 0 : null;
  }
  const first = events[0];
  const last = events[events.length - 1];
  if (!isPlainObject(first) || !isPlainObject(last)) {
    return null;
  }
  if (typeof first.timestamp !== "string" || typeof last.timestamp !== "string") {
    return null;
  }
  const startMs = Date.parse(first.timestamp);
  const endMs = Date.parse(last.timestamp);
  if (!Number.isFinite(startMs) || !Number.isFinite(endMs)) {
    return null;
  }
  return Math.max(0, Math.round(((endMs - startMs) / 1000) * 10) / 10);
}

export function validateRecordingMetadata(file: File): string | null {
  const lowerName = file.name.toLowerCase();
  const hasJsonExt = lowerName.endsWith(".json");
  const hasJsonMime = file.type === "application/json" || file.type === "text/json";
  if (!hasJsonExt && !hasJsonMime) {
    return "Unsupported file type. Select a .json recorder export file.";
  }
  if (file.size <= 0) {
    return "Selected recording file is empty.";
  }
  if (file.size > MAX_RECORDING_FILE_BYTES) {
    return `Recording file exceeds the ${Math.round(MAX_RECORDING_FILE_BYTES / 1024)} KB client-side limit.`;
  }
  return null;
}

export function parseAndPreviewRecording(rawText: string): RecordingValidationResult {
  let parsed: unknown;
  try {
    parsed = JSON.parse(rawText);
  } catch {
    return { ok: false, error: "Selected file is not valid JSON." };
  }

  if (!isPlainObject(parsed)) {
    return { ok: false, error: "Recording JSON must be a top-level object." };
  }

  if (parsed.schema_version !== "0.1.0") {
    return {
      ok: false,
      error: "Unsupported recorder schema_version. Expected version 0.1.0.",
    };
  }

  if (typeof parsed.session_id !== "string" || parsed.session_id.trim().length < 4) {
    return { ok: false, error: "Recording is missing a valid session_id." };
  }

  if (parsed.status !== "stopped") {
    return {
      ok: false,
      error: 'Recording status must be "stopped" before import.',
    };
  }

  if (typeof parsed.allowed_origin !== "string" || !parsed.allowed_origin.trim()) {
    return { ok: false, error: "Recording is missing allowed_origin metadata." };
  }

  if (!Array.isArray(parsed.events) || parsed.events.length === 0) {
    return { ok: false, error: "Recording must include at least one recorded event." };
  }

  if (parsed.events.length > MAX_RECORDING_EVENTS) {
    return {
      ok: false,
      error: `Recording exceeds the maximum of ${MAX_RECORDING_EVENTS} events.`,
    };
  }

  if (typeof parsed.event_count !== "number" || parsed.event_count !== parsed.events.length) {
    return {
      ok: false,
      error: "Recording event_count does not match the number of events.",
    };
  }

  const actionSet = new Set<string>();
  for (const evt of parsed.events) {
    if (!isPlainObject(evt) || typeof evt.event_type !== "string" || !evt.event_type) {
      return { ok: false, error: "Recording contains an invalid event entry." };
    }
    actionSet.add(evt.event_type);
  }

  return {
    ok: true,
    session: parsed,
    preview: {
      schemaVersion: parsed.schema_version,
      sessionId: parsed.session_id,
      status: parsed.status,
      allowedOrigin: parsed.allowed_origin,
      eventCount: parsed.events.length,
      actionTypes: Array.from(actionSet),
      durationSeconds: computeDurationSeconds(parsed.events),
    },
  };
}
