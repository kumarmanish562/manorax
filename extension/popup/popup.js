const statusBadge = document.getElementById("status-badge");
const allowedOriginEl = document.getElementById("allowed-origin");
const sessionIdEl = document.getElementById("session-id");
const eventCountEl = document.getElementById("event-count");
const startBtn = document.getElementById("start-btn");
const stopBtn = document.getElementById("stop-btn");
const exportBtn = document.getElementById("export-btn");
const clearBtn = document.getElementById("clear-btn");
const confirmClearBox = document.getElementById("confirm-clear");
const confirmClearYes = document.getElementById("confirm-clear-yes");
const confirmClearNo = document.getElementById("confirm-clear-no");
const messageBox = document.getElementById("message-box");

let currentState = null;

function showMessage(text, isError = false) {
  if (!text) {
    messageBox.hidden = true;
    messageBox.textContent = "";
    messageBox.classList.remove("error");
    return;
  }
  messageBox.hidden = false;
  messageBox.textContent = text;
  messageBox.classList.toggle("error", isError);
}

function render(state) {
  currentState = state;
  const status = state?.status ?? "idle";
  statusBadge.textContent = status;
  statusBadge.className = `badge badge-${status}`;
  allowedOriginEl.textContent = state?.allowed_origin ?? "http://127.0.0.1:8765";
  sessionIdEl.textContent = state?.session_id ?? "None";
  eventCountEl.textContent = String(state?.event_count ?? 0);

  startBtn.disabled = status === "recording";
  stopBtn.disabled = status !== "recording";
  exportBtn.disabled = status !== "stopped" || (state?.event_count ?? 0) === 0;
  clearBtn.disabled = status === "idle" && (state?.event_count ?? 0) === 0;

  if (state?.last_error) {
    showMessage(state.last_error, true);
  }
}

async function sendMessage(payload) {
  return new Promise((resolve) => {
    chrome.runtime.sendMessage(payload, (response) => {
      if (chrome.runtime.lastError) {
        resolve({ ok: false, error: chrome.runtime.lastError.message });
        return;
      }
      resolve(response ?? { ok: false, error: "No response from background worker." });
    });
  });
}

async function refresh() {
  const res = await sendMessage({ type: "GET_STATE" });
  if (res.ok) {
    render(res.state);
  } else {
    showMessage(res.error, true);
  }
}

startBtn.addEventListener("click", async () => {
  confirmClearBox.hidden = true;
  showMessage("");
  const res = await sendMessage({ type: "START_RECORDING" });
  if (res.state) render(res.state);
  if (!res.ok) showMessage(res.error, true);
  else showMessage("Recording started.");
});

stopBtn.addEventListener("click", async () => {
  showMessage("");
  const res = await sendMessage({ type: "STOP_RECORDING" });
  if (res.state) render(res.state);
  if (!res.ok) showMessage(res.error, true);
  else showMessage("Recording stopped and frozen.");
});

exportBtn.addEventListener("click", async () => {
  showMessage("");
  const res = await sendMessage({ type: "EXPORT_SESSION" });
  if (res.state) render(res.state);
  if (!res.ok) {
    showMessage(res.error, true);
    return;
  }
  const blob = new Blob([JSON.stringify(res.session, null, 2)], { type: "application/json" });
  const url = URL.createObjectURL(blob);
  const link = document.createElement("a");
  link.href = url;
  link.download = res.filename;
  document.body.appendChild(link);
  link.click();
  link.remove();
  setTimeout(() => URL.revokeObjectURL(url), 1000);
  showMessage(`Exported ${res.filename}`);
});

clearBtn.addEventListener("click", async () => {
  if ((currentState?.event_count ?? 0) > 0) {
    confirmClearBox.hidden = false;
    return;
  }
  const res = await sendMessage({ type: "CLEAR_RECORDING", confirmed: true });
  if (res.state) render(res.state);
  if (!res.ok) showMessage(res.error, true);
  else showMessage("Session cleared.");
});

confirmClearYes.addEventListener("click", async () => {
  confirmClearBox.hidden = true;
  const res = await sendMessage({ type: "CLEAR_RECORDING", confirmed: true });
  if (res.state) render(res.state);
  if (!res.ok) showMessage(res.error, true);
  else showMessage("Recording cleared.");
});

confirmClearNo.addEventListener("click", () => {
  confirmClearBox.hidden = true;
});

chrome.storage.onChanged.addListener((changes, areaName) => {
  if (areaName === "local" && changes.manorax_recorder_session?.newValue) {
    render(changes.manorax_recorder_session.newValue);
  }
});

refresh();
