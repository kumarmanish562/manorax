"""HTTP and CSV contract tests for the MANORAX W-01 local demo fixture."""

from __future__ import annotations

import csv
import io
import json
import urllib.error
import urllib.request
from decimal import Decimal
from pathlib import Path

import pytest

EXPECTED_ORACLE_PATH = Path(__file__).resolve().parent / "fixtures" / "sales-2026-11.csv"


def _http_get(url: str) -> tuple[int, dict[str, str], bytes]:
    try:
        with urllib.request.urlopen(url, timeout=5.0) as resp:
            headers = {k.lower(): v for k, v in resp.headers.items()}
            return resp.status, headers, resp.read()
    except urllib.error.HTTPError as exc:
        headers = {k.lower(): v for k, v in exc.headers.items()}
        return exc.code, headers, exc.read()


def test_health_endpoint_returns_ok(v1_server_url: str) -> None:
    status, _, body = _http_get(f"{v1_server_url}/health")
    assert status == 200
    payload = json.loads(body.decode("utf-8"))
    assert payload["status"] == "ok"
    assert payload["default_variant"] == "v1"


def test_v1_reports_page_and_selectors(v1_server_url: str) -> None:
    status, _, body = _http_get(f"{v1_server_url}/reports?variant=v1")
    html = body.decode("utf-8")
    assert status == 200
    assert "MANORAX Demo Portal" in html
    assert 'id="report-period"' in html
    assert 'id="report-type"' in html
    assert html.count('id="export-csv"') == 1
    assert 'id="download-report"' not in html


def test_v2_reports_page_and_locator_mutation(v2_server_url: str) -> None:
    status, _, body = _http_get(f"{v2_server_url}/reports")
    html = body.decode("utf-8")
    assert status == 200
    assert 'id="report-period"' in html
    assert 'id="report-type"' in html
    assert html.count('id="download-report"') == 1
    assert 'id="export-csv"' not in html


def test_supported_csv_export_matches_oracle_and_decimal_total(v1_server_url: str) -> None:
    status, headers, body = _http_get(f"{v1_server_url}/export?period=2026-11&category=sales&variant=v1")
    assert status == 200
    assert "text/csv" in headers.get("content-type", "")
    assert 'filename="sales-2026-11.csv"' in headers.get("content-disposition", "")

    actual_text = body.decode("utf-8")
    expected_text = EXPECTED_ORACLE_PATH.read_text(encoding="utf-8")

    actual_rows = list(csv.reader(io.StringIO(actual_text)))
    expected_rows = list(csv.reader(io.StringIO(expected_text)))

    assert actual_rows[0] == ["report_id", "period", "category", "region", "amount"]
    assert len(actual_rows[1:]) == 3
    assert actual_rows == expected_rows

    total = sum((Decimal(row[4]) for row in actual_rows[1:]), Decimal("0"))
    assert total == Decimal("37900")


def test_repeated_exports_are_deterministic(v1_server_url: str, v2_server_url: str) -> None:
    _, _, first = _http_get(f"{v1_server_url}/export?period=2026-11&category=sales&variant=v1")
    _, _, second = _http_get(f"{v1_server_url}/export?period=2026-11&category=sales&variant=v1")
    _, _, v2_export = _http_get(f"{v2_server_url}/export?period=2026-11&category=sales&variant=v2")
    assert first == second
    assert first == v2_export


@pytest.mark.parametrize(
    "query",
    [
        "period=2099-01&category=sales",
        "period=2026-11&category=payroll",
        "period=../etc&category=sales",
    ],
)
def test_unsupported_period_or_category_rejected(v1_server_url: str, query: str) -> None:
    status, _, _ = _http_get(f"{v1_server_url}/export?{query}")
    assert status == 400
