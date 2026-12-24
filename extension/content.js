(() => {
  const ALLOWED_ORIGIN = "http://127.0.0.1:8765";
  const ALLOWED_PATH = "/reports";

  if (window !== window.top) {
    return;
  }
  if (window.location.origin !== ALLOWED_ORIGIN || window.location.pathname !== ALLOWED_PATH) {
    return;
  }
  if (window.__manoraxRecorderBound) {
    return;
  }
  window.__manoraxRecorderBound = true;

  function currentPageMeta() {
    const params = new URLSearchParams(window.location.search);
    const variant = (params.get("variant") ?? "v1").trim().toLowerCase();
    return {
      path: ALLOWED_PATH,
      variant,
    };
  }

  function sendRecorderEvent(payload) {
    try {
      chrome.runtime.sendMessage({ type: "RECORDER_EVENT", payload }, () => {
        void chrome.runtime.lastError;
      });
    } catch {
      // Ignore if extension context was invalidated.
    }
  }

  document.addEventListener(
    "change",
    (event) => {
      const target = event.target;
      if (!(target instanceof HTMLSelectElement)) {
        return;
      }
      if (target.id !== "report-period" && target.id !== "report-type") {
        return;
      }
      sendRecorderEvent({
        event_type: "change",
        page: currentPageMeta(),
        element: {
          tag: "select",
          id: target.id,
          role: "combobox",
        },
        data: {
          value: target.value,
        },
        dedupe_key: `${event.timeStamp}`,
      });
    },
    true
  );

  document.addEventListener(
    "click",
    (event) => {
      const target = event.target;
      if (!(target instanceof Element)) {
        return;
      }
      const button = target.closest("button");
      if (!(button instanceof HTMLButtonElement)) {
        return;
      }
      if (button.id !== "export-csv" && button.id !== "download-report") {
        return;
      }
      sendRecorderEvent({
        event_type: "click",
        page: currentPageMeta(),
        element: {
          tag: "button",
          id: button.id,
          role: "button",
        },
        data: {},
        dedupe_key: `${event.timeStamp}`,
      });
    },
    true
  );
})();
