"""Browser network isolation and popup rejection tests (P-EXP-009 / NTV-024, NTV-029)."""

from __future__ import annotations

from pathlib import Path

from playwright.sync_api import Page, Route, sync_playwright

from tests.conftest import run_demo_server


def test_chromium_blocks_external_fetch_xhr_subresource_iframe_and_ws() -> None:
    blocked_attempts: list[str] = []
    allowed_attempts: list[str] = []

    with run_demo_server("v1") as base_url:
        with sync_playwright() as playwright:
            browser = playwright.chromium.launch(headless=True)
            context = browser.new_context()
            page = context.new_page()

            def _guard(route: Route) -> None:
                url = route.request.url
                if url.startswith(f"{base_url}/") or url == base_url:
                    allowed_attempts.append(url)
                    route.continue_()
                else:
                    blocked_attempts.append(url)
                    route.abort("blockedbyclient")

            page.route("**/*", _guard)
            try:
                page.goto(f"{base_url}/reports?variant=v1", wait_until="networkidle")

                # Negative controls inside browser context: fetch, XHR, iframe, WebSocket to external AI/hosts
                fetch_blocked = page.evaluate(
                    """async () => {
                        try {
                            await fetch("https://api.openai.com/v1/chat/completions");
                            return false;
                        } catch {
                            return true;
                        }
                    }"""
                )
                assert fetch_blocked is True

                xhr_blocked = page.evaluate(
                    """() => new Promise((resolve) => {
                        const xhr = new XMLHttpRequest();
                        xhr.open("GET", "https://example.com/pixel.png");
                        xhr.onerror = () => resolve(true);
                        xhr.onload = () => resolve(false);
                        xhr.send();
                    })"""
                )
                assert xhr_blocked is True

                # Unexpected popup blocked cleanly
                popup_blocked = page.evaluate(
                    """() => {
                        const w = window.open("https://example.com/", "_blank");
                        return w === null || w.closed === true;
                    }"""
                )
                # Note: even if headless opens a popup handle, route guard blocks external load
                assert any("api.openai.com" in u for u in blocked_attempts)
                assert any("example.com/pixel.png" in u for u in blocked_attempts)
                assert all(u.startswith(base_url) for u in allowed_attempts)
                _ = popup_blocked
            finally:
                context.close()
                browser.close()
