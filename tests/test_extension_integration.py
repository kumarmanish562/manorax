"""Real Playwright Chromium MV3 extension integration test on 127.0.0.1:8765."""

from __future__ import annotations

import json
import socket
import threading
import time
import urllib.error
import urllib.request
from collections.abc import Iterator
from contextlib import contextmanager
from pathlib import Path

import pytest
import uvicorn
from playwright.sync_api import sync_playwright

from fixture.app import create_app
from manorax.generator import compute_workflow_hash, generate_workflow

EXTENSION_DIR = Path(__file__).resolve().parent.parent / "extension"
FIXTURE_SESSION_PATH = Path(__file__).resolve().parent / "fixtures" / "recorder-session-v1.json"


def _is_port_free(port: int) -> bool:
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
        return sock.connect_ex(("127.0.0.1", port)) != 0


@contextmanager
def _run_fixture_on_8765() -> Iterator[str]:
    if not _is_port_free(8765):
        pytest.skip("Port 8765 is already in use; skipping 127.0.0.1:8765 extension integration.")
    app = create_app(default_variant="v1")
    config = uvicorn.Config(app, host="127.0.0.1", port=8765, log_level="warning")
    server = uvicorn.Server(config)
    thread = threading.Thread(target=server.run, daemon=True)
    thread.start()

    base_url = "http://127.0.0.1:8765"
    deadline = time.monotonic() + 10.0
    while time.monotonic() < deadline:
        try:
            with urllib.request.urlopen(f"{base_url}/health", timeout=1.0) as resp:
                if resp.status == 200:
                    break
        except (urllib.error.URLError, ConnectionError, TimeoutError):
            time.sleep(0.05)
    else:
        server.should_exit = True
        thread.join(timeout=2.0)
        raise RuntimeError("Fixture server failed to start on 127.0.0.1:8765")

    try:
        yield base_url
    finally:
        server.should_exit = True
        thread.join(timeout=5.0)


def test_mv3_extension_loads_records_and_exports_four_event_session(tmp_path: Path) -> None:
    user_data_dir = tmp_path / "chrome-profile"
    user_data_dir.mkdir(parents=True, exist_ok=True)

    with _run_fixture_on_8765() as base_url:
        with sync_playwright() as playwright:
            context = playwright.chromium.launch_persistent_context(
                str(user_data_dir),
                channel="chromium",
                headless=True,
                accept_downloads=True,
                args=[
                    f"--disable-extensions-except={EXTENSION_DIR}",
                    f"--load-extension={EXTENSION_DIR}",
                ],
            )
            try:
                service_workers = context.service_workers
                if not service_workers:
                    service_workers = [context.wait_for_event("serviceworker", timeout=10000)]
                sw = service_workers[0]
                extension_id = sw.url.split("/")[2]

                report_page = context.new_page()
                report_page.goto(f"{base_url}/reports?variant=v1", wait_until="networkidle")
                # Pre-set non-default values before recording so genuine change events fire for 2026-11 and sales.
                report_page.select_option("#report-period", "2026-12")
                report_page.select_option("#report-type", "inventory")

                popup_page = context.new_page()
                popup_page.goto(f"chrome-extension://{extension_id}/popup/popup.html", wait_until="domcontentloaded")
                popup_page.wait_for_timeout(200)

                # Bind recording explicitly to the report tab via popup/background flow.
                report_page.bring_to_front()
                popup_page.evaluate(
                    """async () => {
                        const tabs = await chrome.tabs.query({ url: "http://127.0.0.1:8765/reports*" });
                        const reportTab = tabs[0];
                        await chrome.tabs.update(reportTab.id, { active: true });
                    }"""
                )
                popup_page.click("#start-btn")
                popup_page.wait_for_function(
                    "() => document.getElementById('status-badge').textContent === 'recording'"
                )

                report_page.select_option("#report-period", "2026-11")
                report_page.select_option("#report-type", "sales")
                with report_page.expect_download() as csv_dl:
                    report_page.click("#export-csv")
                _ = csv_dl.value

                popup_page.wait_for_function(
                    "() => document.getElementById('event-count').textContent === '4'"
                )
                popup_page.click("#stop-btn")
                popup_page.wait_for_function(
                    "() => document.getElementById('status-badge').textContent === 'stopped'"
                )

                with popup_page.expect_download() as json_dl:
                    popup_page.click("#export-btn")
                exported_file = tmp_path / json_dl.value.suggested_filename
                json_dl.value.save_as(str(exported_file))

                actual = json.loads(exported_file.read_text(encoding="utf-8"))
                expected = json.loads(FIXTURE_SESSION_PATH.read_text(encoding="utf-8"))

                assert actual["schema_version"] == expected["schema_version"]
                assert actual["status"] == "stopped"
                assert actual["allowed_origin"] == "http://127.0.0.1:8765"
                assert actual["event_count"] == 4
                assert len(actual["events"]) == 4

                for idx, (act_ev, exp_ev) in enumerate(zip(actual["events"], expected["events"], strict=True), start=1):
                    assert act_ev["sequence"] == idx
                    assert act_ev["event_type"] == exp_ev["event_type"]
                    assert act_ev["page"] == exp_ev["page"]
                    assert act_ev["element"] == exp_ev["element"]
                    assert act_ev["data"] == exp_ev["data"]
                    assert act_ev["event_id"]

                # P-EXP-003 real recorder-to-generator integration:
                workflow = generate_workflow(actual, input_classification="recorder_export")
                assert [step.action for step in workflow.steps] == [
                    "navigate",
                    "select_option",
                    "select_option",
                    "download",
                ]
                for idx, step in enumerate(workflow.steps):
                    assert step.source_events[0].session_id == actual["session_id"]
                    assert step.source_events[0].event_id == actual["events"][idx]["event_id"]
                    assert step.source_events[0].sequence == idx + 1
                assert len(compute_workflow_hash(workflow)) == 64
            finally:
                context.close()
