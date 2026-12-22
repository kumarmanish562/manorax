export const SCHEMA_VERSION = "0.1.0";
export const ALLOWED_ORIGIN = "http://127.0.0.1:8765";
export const ALLOWED_PATH = "/reports";
export const ALLOWED_VARIANTS = new Set(["v1", "v2"]);
export const ALLOWED_EVENT_TYPES = new Set(["navigate", "change", "click"]);
export const MAX_EVENTS = 50;
export const MAX_SESSION_BYTES = 65536;

export const ALLOWED_CONTROLS = Object.freeze({
  "report-period": Object.freeze({
    tag: "select",
    id: "report-period",
    role: "combobox",
    eventType: "change",
    allowedValues: new Set(["2026-11", "2026-12"]),
  }),
  "report-type": Object.freeze({
    tag: "select",
    id: "report-type",
    role: "combobox",
    eventType: "change",
    allowedValues: new Set(["sales", "inventory"]),
  }),
  "export-csv": Object.freeze({
    tag: "button",
    id: "export-csv",
    role: "button",
    eventType: "click",
    allowedValues: null,
  }),
  "download-report": Object.freeze({
    tag: "button",
    id: "download-report",
    role: "button",
    eventType: "click",
    allowedValues: null,
  }),
});

const SENSITIVE_KEY_PATTERN = /(password|passwd|otp|token|cookie|secret|credential|auth|clipboard)/i;

function isPlainObject(value) {
  return Boolean(value) && typeof value === "object" && !Array.isArray(value);
}

function hasOnlyKeys(obj, allowedKeys) {
  return Object.keys(obj).every((key) => allowedKeys.includes(key));
}

function defaultIdFactory() {
  if (globalThis.crypto && typeof globalThis.crypto.randomUUID === "function") {
    return globalThis.crypto.randomUUID();
  }
  return `id-${Date.now()}-${Math.random().toString(16).slice(2, 10)}`;
}

export function createIdleState() {
  return {
    schema_version: SCHEMA_VERSION,
    session_id: null,
    status: "idle",
    allowed_origin: ALLOWED_ORIGIN,
    bound_tab_id: null,
    last_error: null,
    last_dedupe_key: null,
    event_count: 0,
    events: [],
  };
}

export function parseAllowedPageUrl(rawUrl) {
  if (typeof rawUrl !== "string" || rawUrl.length === 0 || rawUrl.length > 512) {
    return { ok: false, error: "Invalid or overlong URL." };
  }
  let parsed;
  try {
    parsed = new URL(rawUrl);
  } catch {
    return { ok: false, error: "Malformed URL." };
  }
  if (parsed.origin !== ALLOWED_ORIGIN) {
    return { ok: false, error: `Unsupported origin: ${parsed.origin}` };
  }
  if (parsed.pathname !== ALLOWED_PATH) {
    return { ok: false, error: `Unsupported route: ${parsed.pathname}` };
  }
  const variantParam = parsed.searchParams.get("variant");
  const variant = (variantParam ?? "v1").trim().toLowerCase();
  if (!ALLOWED_VARIANTS.has(variant)) {
    return { ok: false, error: `Unsupported variant: ${variant}` };
  }
  return {
    ok: true,
    page: {
      path: ALLOWED_PATH,
      variant,
    },
  };
}

export function startRecording(
  currentState,
  {
    tabId,
    url,
    sessionId = defaultIdFactory(),
    eventId = defaultIdFactory(),
    timestamp = new Date().toISOString(),
    captureInitialNavigate = true,
  }
) {
  if (currentState && currentState.status === "recording") {
    return {
      ok: false,
      error: "Recording is already active. Stop the active session before starting a new one.",
      state: currentState,
    };
  }
  if (!Number.isInteger(tabId) || tabId < 0) {
    return { ok: false, error: "Valid active tab is required to start recording.", state: currentState };
  }
  if (typeof sessionId !== "string" || !/^[a-zA-Z0-9_-]{4,64}$/.test(sessionId)) {
    return { ok: false, error: "Invalid session identifier.", state: currentState };
  }
  const urlCheck = parseAllowedPageUrl(url);
  if (!urlCheck.ok) {
    return { ok: false, error: urlCheck.error, state: currentState };
  }

  const nextState = {
    schema_version: SCHEMA_VERSION,
    session_id: sessionId,
    status: "recording",
    allowed_origin: ALLOWED_ORIGIN,
    bound_tab_id: tabId,
    last_error: null,
    last_dedupe_key: null,
    event_count: 0,
    events: [],
  };

  if (captureInitialNavigate) {
    const initialEvent = {
      event_id: eventId,
      sequence: 1,
      event_type: "navigate",
      timestamp,
      page: urlCheck.page,
      element: null,
      data: {},
    };
    nextState.events.push(initialEvent);
    nextState.event_count = 1;
    nextState.last_dedupe_key = `navigate:${urlCheck.page.path}:${urlCheck.page.variant}`;
  }

  return { ok: true, state: nextState };
}

export function recordEvent(
  currentState,
  rawPayload,
  senderContext,
  { eventId = defaultIdFactory(), timestamp = new Date().toISOString() } = {}
) {
  if (!currentState || currentState.status !== "recording") {
    return { ok: false, error: "Cannot record event when session is not recording.", state: currentState };
  }
  if (!senderContext || senderContext.tabId !== currentState.bound_tab_id) {
    return { ok: false, error: "Rejected event from unrelated tab.", state: currentState };
  }
  if (senderContext.frameId !== 0) {
    return { ok: false, error: "Rejected event from non-top-level frame.", state: currentState };
  }
  const senderUrlCheck = parseAllowedPageUrl(senderContext.url);
  if (!senderUrlCheck.ok) {
    return { ok: false, error: senderUrlCheck.error, state: currentState };
  }

  if (!isPlainObject(rawPayload) || !hasOnlyKeys(rawPayload, ["event_type", "page", "element", "data", "dedupe_key"])) {
    return { ok: false, error: "Malformed event payload.", state: currentState };
  }

  for (const key of Object.keys(rawPayload)) {
    if (SENSITIVE_KEY_PATTERN.test(key)) {
      return { ok: false, error: "Rejected sensitive payload field.", state: currentState };
    }
  }

  const { event_type: eventType, page, element, data, dedupe_key: dedupeKeyInput } = rawPayload;
  if (!ALLOWED_EVENT_TYPES.has(eventType)) {
    return { ok: false, error: `Unsupported event type: ${String(eventType)}`, state: currentState };
  }

  if (!isPlainObject(page) || !hasOnlyKeys(page, ["path", "variant"])) {
    return { ok: false, error: "Invalid page metadata.", state: currentState };
  }
  if (page.path !== senderUrlCheck.page.path || page.variant !== senderUrlCheck.page.variant) {
    return { ok: false, error: "Page metadata mismatch with verified tab URL.", state: currentState };
  }

  if (!isPlainObject(data)) {
    return { ok: false, error: "Event data must be an object.", state: currentState };
  }
  for (const key of Object.keys(data)) {
    if (SENSITIVE_KEY_PATTERN.test(key)) {
      return { ok: false, error: "Rejected sensitive data key.", state: currentState };
    }
  }

  let normalizedElement = null;
  let normalizedData = {};
  let dedupeKey = "";

  if (eventType === "navigate") {
    if (element !== null || Object.keys(data).length !== 0) {
      return { ok: false, error: "Navigate event must have null element and empty data.", state: currentState };
    }
    dedupeKey = `navigate:${page.path}:${page.variant}`;
    if (currentState.last_dedupe_key === dedupeKey) {
      return { ok: true, duplicate: true, state: currentState };
    }
  } else {
    if (!isPlainObject(element) || !hasOnlyKeys(element, ["tag", "id", "role"])) {
      return { ok: false, error: "Invalid element metadata.", state: currentState };
    }
    const control = ALLOWED_CONTROLS[element.id];
    if (!control) {
      return { ok: false, error: `Unsupported target element: ${String(element.id)}`, state: currentState };
    }
    if (element.tag !== control.tag || element.role !== control.role) {
      return { ok: false, error: `Element metadata mismatch for ${control.id}.`, state: currentState };
    }
    if (eventType !== control.eventType) {
      return { ok: false, error: `Event type ${eventType} not allowed for ${control.id}.`, state: currentState };
    }

    if (eventType === "change") {
      if (!hasOnlyKeys(data, ["value"]) || typeof data.value !== "string" || !control.allowedValues.has(data.value)) {
        return { ok: false, error: `Unsupported value for ${control.id}.`, state: currentState };
      }
      normalizedData = { value: data.value };
      dedupeKey = `change:${control.id}:${data.value}:${String(dedupeKeyInput ?? "")}`;
    } else {
      if (Object.keys(data).length !== 0) {
        return { ok: false, error: "Click event data must be empty.", state: currentState };
      }
      dedupeKey = `click:${control.id}:${String(dedupeKeyInput ?? "")}`;
    }

    if (dedupeKeyInput && currentState.last_dedupe_key === dedupeKey) {
      return { ok: true, duplicate: true, state: currentState };
    }

    normalizedElement = {
      tag: control.tag,
      id: control.id,
      role: control.role,
    };
  }

  if (currentState.events.length >= MAX_EVENTS) {
    return { ok: false, error: `Maximum event limit (${MAX_EVENTS}) reached.`, state: currentState };
  }

  const nextEvent = {
    event_id: eventId,
    sequence: currentState.events.length + 1,
    event_type: eventType,
    timestamp,
    page: {
      path: page.path,
      variant: page.variant,
    },
    element: normalizedElement,
    data: normalizedData,
  };

  const nextEvents = [...currentState.events, nextEvent];
  const candidateState = {
    ...currentState,
    last_error: null,
    last_dedupe_key: dedupeKey,
    event_count: nextEvents.length,
    events: nextEvents,
  };

  const serializedBytes = new TextEncoder().encode(JSON.stringify(buildExportEnvelope(candidateState))).length;
  if (serializedBytes > MAX_SESSION_BYTES) {
    return { ok: false, error: `Maximum session size (${MAX_SESSION_BYTES} bytes) exceeded.`, state: currentState };
  }

  return { ok: true, duplicate: false, event: nextEvent, state: candidateState };
}

export function stopRecording(currentState) {
  if (!currentState || currentState.status !== "recording") {
    return { ok: false, error: "No active recording to stop.", state: currentState };
  }
  return {
    ok: true,
    state: {
      ...currentState,
      status: "stopped",
      last_error: null,
    },
  };
}

export function clearRecording(currentState, { confirmed = false } = {}) {
  if (currentState && currentState.events.length > 0 && !confirmed) {
    return {
      ok: false,
      error: "Explicit confirmation is required to clear a non-empty recording.",
      state: currentState,
    };
  }
  return {
    ok: true,
    state: createIdleState(),
  };
}

export function buildExportEnvelope(state) {
  return {
    schema_version: state.schema_version,
    session_id: state.session_id,
    status: state.status,
    allowed_origin: state.allowed_origin,
    event_count: state.events.length,
    events: state.events,
  };
}

export function validateStoppedSession(session) {
  if (!isPlainObject(session)) {
    return { ok: false, error: "Session must be an object." };
  }
  if (!hasOnlyKeys(session, ["schema_version", "session_id", "status", "allowed_origin", "event_count", "events"])) {
    return { ok: false, error: "Session contains unexpected fields." };
  }
  if (session.schema_version !== SCHEMA_VERSION) {
    return { ok: false, error: "Unsupported schema_version." };
  }
  if (typeof session.session_id !== "string" || !/^[a-zA-Z0-9_-]{4,64}$/.test(session.session_id)) {
    return { ok: false, error: "Invalid session_id." };
  }
  if (session.status !== "stopped") {
    return { ok: false, error: "Only stopped sessions may be exported." };
  }
  if (session.allowed_origin !== ALLOWED_ORIGIN) {
    return { ok: false, error: "Invalid allowed_origin." };
  }
  if (!Array.isArray(session.events) || session.events.length === 0) {
    return { ok: false, error: "Stopped session must contain at least one event." };
  }
  if (session.event_count !== session.events.length) {
    return { ok: false, error: "event_count does not match events length." };
  }

  const seenIds = new Set();
  for (let idx = 0; idx < session.events.length; idx += 1) {
    const ev = session.events[idx];
    if (!isPlainObject(ev) || ev.sequence !== idx + 1) {
      return { ok: false, error: `Invalid event sequence at index ${idx}.` };
    }
    if (typeof ev.event_id !== "string" || ev.event_id.length === 0 || seenIds.has(ev.event_id)) {
      return { ok: false, error: `Duplicate or missing event_id at sequence ${idx + 1}.` };
    }
    seenIds.add(ev.event_id);
  }
  return { ok: true };
}

export function exportSession(state) {
  if (!state || state.status !== "stopped") {
    return { ok: false, error: "Stop recording before exporting." };
  }
  const envelope = buildExportEnvelope(state);
  const validation = validateStoppedSession(envelope);
  if (!validation.ok) {
    return { ok: false, error: validation.error };
  }
  const safeId = state.session_id.replace(/[^a-zA-Z0-9_-]/g, "_");
  return {
    ok: true,
    filename: `manorax-recorder-session-${safeId}.json`,
    session: envelope,
  };
}
