import test from "node:test";
import assert from "node:assert/strict";
import fs from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";

import {
  ALLOWED_ORIGIN,
  MAX_EVENTS,
  clearRecording,
  createIdleState,
  exportSession,
  recordEvent,
  startRecording,
  stopRecording,
  validateStoppedSession,
} from "../../extension/recorder.js";

const __dirname = path.dirname(fileURLToPath(import.meta.url));
const FIXTURE_PATH = path.resolve(__dirname, "../fixtures/recorder-session-v1.json");
const MANIFEST_PATH = path.resolve(__dirname, "../../extension/manifest.json");
const BG_PATH = path.resolve(__dirname, "../../extension/background.js");
const CONTENT_PATH = path.resolve(__dirname, "../../extension/content.js");
const POPUP_JS_PATH = path.resolve(__dirname, "../../extension/popup/popup.js");

const V1_SENDER = {
  tabId: 101,
  frameId: 0,
  url: "http://127.0.0.1:8765/reports?variant=v1",
};

test("1-3. session initialization, unique session ID, and explicit start", () => {
  const idle = createIdleState();
  assert.equal(idle.status, "idle");
  assert.equal(idle.event_count, 0);

  const s1 = startRecording(idle, { tabId: 101, url: V1_SENDER.url, eventId: "e1" });
  const s2 = startRecording(idle, { tabId: 101, url: V1_SENDER.url, eventId: "e2" });
  assert.equal(s1.ok, true);
  assert.equal(s2.ok, true);
  assert.notEqual(s1.state.session_id, s2.state.session_id);
  assert.equal(s1.state.status, "recording");

  const overwriteAttempt = startRecording(s1.state, { tabId: 101, url: V1_SENDER.url });
  assert.equal(overwriteAttempt.ok, false);
});

test("4-12. full 4-event W-01 capture, ordering, unique IDs, count, and stopped export", () => {
  const expectedFixture = JSON.parse(fs.readFileSync(FIXTURE_PATH, "utf-8"));
  let state = createIdleState();

  const started = startRecording(state, {
    tabId: 101,
    url: V1_SENDER.url,
    sessionId: expectedFixture.session_id,
    eventId: "evt-0001",
    timestamp: "2026-12-22T12:00:00.000Z",
  });
  assert.equal(started.ok, true);
  state = started.state;

  const ev2 = recordEvent(
    state,
    {
      event_type: "change",
      page: { path: "/reports", variant: "v1" },
      element: { tag: "select", id: "report-period", role: "combobox" },
      data: { value: "2026-11" },
      dedupe_key: "100",
    },
    V1_SENDER,
    { eventId: "evt-0002", timestamp: "2026-12-22T12:00:01.000Z" }
  );
  assert.equal(ev2.ok, true);
  state = ev2.state;

  const ev3 = recordEvent(
    state,
    {
      event_type: "change",
      page: { path: "/reports", variant: "v1" },
      element: { tag: "select", id: "report-type", role: "combobox" },
      data: { value: "sales" },
      dedupe_key: "200",
    },
    V1_SENDER,
    { eventId: "evt-0003", timestamp: "2026-12-22T12:00:02.000Z" }
  );
  assert.equal(ev3.ok, true);
  state = ev3.state;

  const ev4 = recordEvent(
    state,
    {
      event_type: "click",
      page: { path: "/reports", variant: "v1" },
      element: { tag: "button", id: "export-csv", role: "button" },
      data: {},
      dedupe_key: "300",
    },
    V1_SENDER,
    { eventId: "evt-0004", timestamp: "2026-12-22T12:00:03.000Z" }
  );
  assert.equal(ev4.ok, true);
  state = ev4.state;

  const stopped = stopRecording(state);
  assert.equal(stopped.ok, true);
  state = stopped.state;

  const exported = exportSession(state);
  assert.equal(exported.ok, true);
  assert.equal(exported.filename, "manorax-recorder-session-w01-demo-session-001.json");
  assert.deepEqual(exported.session, expectedFixture);
  assert.equal(validateStoppedSession(exported.session).ok, true);
});

test("13-16. reject unsupported origin, route, unrelated tab, subframe, and targets", () => {
  const started = startRecording(createIdleState(), {
    tabId: 101,
    url: V1_SENDER.url,
    sessionId: "sess-sec-01",
    eventId: "e1",
  });
  const state = started.state;

  const badOrigin = recordEvent(
    state,
    {
      event_type: "click",
      page: { path: "/reports", variant: "v1" },
      element: { tag: "button", id: "export-csv", role: "button" },
      data: {},
    },
    { tabId: 101, frameId: 0, url: "http://127.0.0.1:9999/reports?variant=v1" }
  );
  assert.equal(badOrigin.ok, false);

  const badRoute = recordEvent(
    state,
    {
      event_type: "click",
      page: { path: "/admin", variant: "v1" },
      element: { tag: "button", id: "export-csv", role: "button" },
      data: {},
    },
    { tabId: 101, frameId: 0, url: "http://127.0.0.1:8765/admin" }
  );
  assert.equal(badRoute.ok, false);

  const badTab = recordEvent(
    state,
    {
      event_type: "click",
      page: { path: "/reports", variant: "v1" },
      element: { tag: "button", id: "export-csv", role: "button" },
      data: {},
    },
    { tabId: 999, frameId: 0, url: V1_SENDER.url }
  );
  assert.equal(badTab.ok, false);

  const badFrame = recordEvent(
    state,
    {
      event_type: "click",
      page: { path: "/reports", variant: "v1" },
      element: { tag: "button", id: "export-csv", role: "button" },
      data: {},
    },
    { tabId: 101, frameId: 2, url: V1_SENDER.url }
  );
  assert.equal(badFrame.ok, false);

  const badTarget = recordEvent(
    state,
    {
      event_type: "click",
      page: { path: "/reports", variant: "v1" },
      element: { tag: "button", id: "delete-all", role: "button" },
      data: {},
    },
    V1_SENDER
  );
  assert.equal(badTarget.ok, false);
});

test("17-18. reject sensitive input capture and malformed messages", () => {
  const state = startRecording(createIdleState(), {
    tabId: 101,
    url: V1_SENDER.url,
    sessionId: "sess-sec-02",
    eventId: "e1",
  }).state;

  const sensitiveField = recordEvent(
    state,
    {
      event_type: "change",
      page: { path: "/reports", variant: "v1" },
      element: { tag: "input", id: "password", role: "textbox" },
      data: { value: "secret123" },
    },
    V1_SENDER
  );
  assert.equal(sensitiveField.ok, false);

  const sensitiveKey = recordEvent(
    state,
    {
      event_type: "click",
      page: { path: "/reports", variant: "v1" },
      element: { tag: "button", id: "export-csv", role: "button" },
      data: {},
      password: "leak",
    },
    V1_SENDER
  );
  assert.equal(sensitiveKey.ok, false);

  const malformed = recordEvent(state, null, V1_SENDER);
  assert.equal(malformed.ok, false);
});

test("19-21. duplicate event prevention, reject after stop, reject invalid export, and clear confirmation", () => {
  let state = startRecording(createIdleState(), {
    tabId: 101,
    url: V1_SENDER.url,
    sessionId: "sess-life-01",
    eventId: "e1",
  }).state;

  // Duplicate navigate should be ignored without incrementing count
  const dupNav = recordEvent(
    state,
    {
      event_type: "navigate",
      page: { path: "/reports", variant: "v1" },
      element: null,
      data: {},
    },
    V1_SENDER,
    { eventId: "e-dup" }
  );
  assert.equal(dupNav.ok, true);
  assert.equal(dupNav.duplicate, true);
  assert.equal(dupNav.state.event_count, 1);

  // Export before stop must fail
  assert.equal(exportSession(state).ok, false);

  // Stop freezes recording
  state = stopRecording(state).state;
  const afterStop = recordEvent(
    state,
    {
      event_type: "click",
      page: { path: "/reports", variant: "v1" },
      element: { tag: "button", id: "export-csv", role: "button" },
      data: {},
    },
    V1_SENDER
  );
  assert.equal(afterStop.ok, false);

  // Clear without confirmation fails when events exist
  assert.equal(clearRecording(state, { confirmed: false }).ok, false);
  const cleared = clearRecording(state, { confirmed: true });
  assert.equal(cleared.ok, true);
  assert.equal(cleared.state.status, "idle");
});

test("22-24. bounded session size, persistence shape recovery, manifest & zero external network", () => {
  let state = startRecording(createIdleState(), {
    tabId: 101,
    url: V1_SENDER.url,
    sessionId: "sess-bound-01",
    eventId: "e-0",
  }).state;

  for (let i = 1; i < MAX_EVENTS; i += 1) {
    const res = recordEvent(
      state,
      {
        event_type: "change",
        page: { path: "/reports", variant: "v1" },
        element: { tag: "select", id: "report-period", role: "combobox" },
        data: { value: i % 2 === 0 ? "2026-11" : "2026-12" },
        dedupe_key: `tok-${i}`,
      },
      V1_SENDER,
      { eventId: `e-${i}` }
    );
    assert.equal(res.ok, true);
    state = res.state;
  }
  assert.equal(state.event_count, MAX_EVENTS);

  const overflow = recordEvent(
    state,
    {
      event_type: "click",
      page: { path: "/reports", variant: "v1" },
      element: { tag: "button", id: "export-csv", role: "button" },
      data: {},
      dedupe_key: "overflow",
    },
    V1_SENDER,
    { eventId: "e-overflow" }
  );
  assert.equal(overflow.ok, false);

  // Simulated SW suspension/recovery via JSON round-trip
  const recovered = JSON.parse(JSON.stringify(state));
  const stoppedRecovered = stopRecording(recovered);
  assert.equal(stoppedRecovered.ok, true);
  assert.equal(exportSession(stoppedRecovered.state).ok, true);

  // Manifest and no external network transmission checks
  const manifest = JSON.parse(fs.readFileSync(MANIFEST_PATH, "utf-8"));
  assert.equal(manifest.manifest_version, 3);
  assert.equal(manifest.name, "MANORAX Browser Recorder");
  assert.equal(manifest.version, "0.1.0");
  assert.deepEqual(manifest.host_permissions, [`${ALLOWED_ORIGIN}/*`]);
  assert.equal(manifest.permissions.includes("<all_urls>"), false);
  assert.equal(manifest.permissions.includes("cookies"), false);

  for (const filePath of [BG_PATH, CONTENT_PATH, POPUP_JS_PATH]) {
    const src = fs.readFileSync(filePath, "utf-8");
    assert.equal(/\bfetch\s*\(/.test(src), false, `Unexpected fetch() in ${filePath}`);
    assert.equal(/\bXMLHttpRequest\b/.test(src), false, `Unexpected XHR in ${filePath}`);
    assert.equal(/\beval\s*\(/.test(src), false, `Unexpected eval() in ${filePath}`);
  }
});
