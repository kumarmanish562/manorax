"""Playwright browser tests for V1/V2 locators, CSV downloads, and network boundaries."""

from __future__ import annotations

import csv
import io
from decimal import Decimal
from pathlib import Path

from playwright.sync_api import Page, Route, sync_playwright

EXPECTED_ORACLE_PATH = Path(__file__).resolve().parent / "fixtures" / "sales-2026-11.csv"


def _attach_origin_guard(page: Page, allowed_origin: str, blocked_urls: list[str]) -> None:
    def _handle_route(route: Route) -> None:
        url = route.request.url
        if url.startswith(f"{allowed_origin}/") or url == allowed_origin:
            route.continue_()
        else:
            blocked_urls.append(url)
            route.abort("blockedbyclient")

    page.route("**/*", _handle_route)


def test_playwright_v1_select_filters_and_download_csv(v1_server_url: str, tmp_path: Path) -> None:
    blocked_urls: list[str] = []
    with sync_playwright() as playwright:
        browser = playwright.chromium.launch(headless=True)
        context = browser.new_context(accept_downloads=True)
        page = context.new_page()
        _attach_origin_guard(page, v1_server_url, blocked_urls)
        try:
            page.goto(f"{v1_server_url}/reports?variant=v1", wait_until="networkidle")
            assert page.locator("#report-period").count() == 1
            assert page.locator("#report-type").count() == 1
            assert page.locator("#export-csv").count() == 1
            assert page.locator("#download-report").count() == 0

            page.select_option("#report-period", "2026-11")
            page.select_option("#report-type", "sales")

            with page.expect_download() as download_info:
                page.click("#export-csv")
            download = download_info.value
            assert download.suggested_filename == "sales-2026-11.csv"

            target_path = tmp_path / download.suggested_filename
            download.save_as(str(target_path))

            actual_text = target_path.read_text(encoding="utf-8")
            expected_text = EXPECTED_ORACLE_PATH.read_text(encoding="utf-8")
            assert actual_text.replace("\r\n", "\n") == expected_text.replace("\r\n", "\n")

            rows = list(csv.reader(io.StringIO(actual_text)))
            assert rows[0] == ["report_id", "period", "category", "region", "amount"]
            assert len(rows[1:]) == 3
            assert sum((Decimal(r[4]) for r in rows[1:]), Decimal("0")) == Decimal("37900")
            assert blocked_urls == []
        finally:
            context.close()
            browser.close()


def test_playwright_v2_locator_mutation_and_download_csv(v2_server_url: str, tmp_path: Path) -> None:
    blocked_urls: list[str] = []
    with sync_playwright() as playwright:
        browser = playwright.chromium.launch(headless=True)
        context = browser.new_context(accept_downloads=True)
        page = context.new_page()
        _attach_origin_guard(page, v2_server_url, blocked_urls)
        try:
            page.goto(f"{v2_server_url}/reports?variant=v2", wait_until="networkidle")
            assert page.locator("#export-csv").count() == 0
            assert page.locator("#download-report").count() == 1

            page.select_option("#report-period", "2026-11")
            page.select_option("#report-type", "sales")

            with page.expect_download() as download_info:
                page.click("#download-report")
            download = download_info.value
            assert download.suggested_filename == "sales-2026-11.csv"

            target_path = tmp_path / download.suggested_filename
            download.save_as(str(target_path))

            actual_text = target_path.read_text(encoding="utf-8")
            expected_text = EXPECTED_ORACLE_PATH.read_text(encoding="utf-8")
            assert actual_text.replace("\r\n", "\n") == expected_text.replace("\r\n", "\n")
            assert blocked_urls == []
        finally:
            context.close()
            browser.close()


def test_playwright_blocks_unexpected_external_requests(v1_server_url: str) -> None:
    blocked_urls: list[str] = []
    with sync_playwright() as playwright:
        browser = playwright.chromium.launch(headless=True)
        context = browser.new_context()
        page = context.new_page()
        _attach_origin_guard(page, v1_server_url, blocked_urls)
        try:
            page.goto(f"{v1_server_url}/reports?variant=v1", wait_until="networkidle")
            failed = False
            try:
                page.goto("https://example.com/", wait_until="domcontentloaded", timeout=3000)
            except Exception:
                failed = True
            assert failed is True
            assert any(url.startswith("https://example.com/") for url in blocked_urls)
        finally:
            context.close()
            browser.close()
