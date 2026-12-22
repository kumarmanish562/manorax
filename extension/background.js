import {
  ALLOWED_ORIGIN,
  clearRecording,
  createIdleState,
  exportSession,
  parseAllowedPageUrl,
  recordEvent,
  startRecording,
  stopRecording,
} from "./recorder.js";

const STORAGE_KEY = "manorax_recorder_session";
let operationQueue = Promise.resolve();

async function loadState() {
  const stored = await chrome.storage.local.get(STORAGE_KEY);
  return stored[STORAGE_KEY] ?? createIdleState();
}

async function saveState(state) {
  await chrome.storage.local.set({ [STORAGE_KEY]: state });
  return state;
}

function enqueue(task) {
  const next = operationQueue.then(task, task);
  operationQueue = next.catch(() => {});
  return next;
}

async function getActiveTab() {
  const tabs = await chrome.tabs.query({ active: true, currentWindow: true });
  return tabs[0] ?? null;
}

function publicState(state) {
  return {
    schema_version: state.schema_version,
    session_id: state.session_id,
    status: state.status,
    allowed_origin: state.allowed_origin,
    bound_tab_id: state.bound_tab_id,
    last_error: state.last_error,
    event_count: state.event_count,
    events: state.events,
  };
}

chrome.runtime.onMessage.addListener((message, sender, sendResponse) => {
  enqueue(async () => {
    const state = await loadState();
    const type = message?.type;

    if (type === "GET_STATE") {
      sendResponse({ ok: true, state: publicState(state) });
      return;
    }

    if (type === "START_RECORDING") {
      const activeTab = await getActiveTab();
      if (!activeTab || typeof activeTab.id !== "number") {
        sendResponse({ ok: false, error: "No active browser tab found.", state: publicState(state) });
        return;
      }
      const result = startRecording(state, {
        tabId: activeTab.id,
        url: activeTab.url ?? "",
      });
      if (!result.ok) {
        const errorState = { ...state, last_error: result.error };
        await saveState(errorState);
        sendResponse({ ok: false, error: result.error, state: publicState(errorState) });
        return;
      }
      await saveState(result.state);
      sendResponse({ ok: true, state: publicState(result.state) });
      return;
    }

    if (type === "STOP_RECORDING") {
      const result = stopRecording(state);
      if (!result.ok) {
        sendResponse({ ok: false, error: result.error, state: publicState(state) });
        return;
      }
      await saveState(result.state);
      sendResponse({ ok: true, state: publicState(result.state) });
      return;
    }

    if (type === "CLEAR_RECORDING") {
      const result = clearRecording(state, { confirmed: Boolean(message?.confirmed) });
      if (!result.ok) {
        sendResponse({ ok: false, error: result.error, state: publicState(state) });
        return;
      }
      await saveState(result.state);
      sendResponse({ ok: true, state: publicState(result.state) });
      return;
    }

    if (type === "EXPORT_SESSION") {
      const exported = exportSession(state);
      if (!exported.ok) {
        sendResponse({ ok: false, error: exported.error, state: publicState(state) });
        return;
      }
      sendResponse({
        ok: true,
        filename: exported.filename,
        session: exported.session,
        state: publicState(state),
      });
      return;
    }

    if (type === "RECORDER_EVENT") {
      const senderContext = {
        tabId: sender?.tab?.id ?? -1,
        frameId: typeof sender?.frameId === "number" ? sender.frameId : -1,
        url: sender?.url ?? sender?.tab?.url ?? "",
      };
      const result = recordEvent(state, message?.payload, senderContext);
      if (!result.ok) {
        const updated = { ...state, last_error: result.error };
        await saveState(updated);
        sendResponse({ ok: false, error: result.error });
        return;
      }
      await saveState(result.state);
      sendResponse({ ok: true, duplicate: Boolean(result.duplicate) });
      return;
    }

    sendResponse({ ok: false, error: `Unknown message type: ${String(type)}` });
  });
  return true;
});

chrome.tabs.onUpdated.addListener((tabId, changeInfo, tab) => {
  if (changeInfo.status !== "complete") {
    return;
  }
  enqueue(async () => {
    const state = await loadState();
    if (state.status !== "recording" || tabId !== state.bound_tab_id) {
      return;
    }
    const urlCheck = parseAllowedPageUrl(tab?.url ?? "");
    if (!urlCheck.ok) {
      const stopped = stopRecording(state);
      const frozen = {
        ...(stopped.ok ? stopped.state : state),
        last_error: `Recording stopped: navigated outside ${ALLOWED_ORIGIN}/reports.`,
      };
      await saveState(frozen);
      return;
    }
    const result = recordEvent(
      state,
      {
        event_type: "navigate",
        page: urlCheck.page,
        element: null,
        data: {},
      },
      { tabId, frameId: 0, url: tab.url }
    );
    if (result.ok) {
      await saveState(result.state);
    }
  });
});
