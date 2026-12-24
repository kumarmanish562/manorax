"""Synthetic deterministic reporting dataset and CSV builder for W-01."""

from __future__ import annotations

import csv
import io
from dataclasses import dataclass
from decimal import Decimal
from typing import Final

ALLOWED_PERIODS: Final[tuple[str, ...]] = ("2026-11", "2026-12")
ALLOWED_CATEGORIES: Final[tuple[str, ...]] = ("sales", "inventory")
ALLOWED_VARIANTS: Final[tuple[str, ...]] = ("v1", "v2", "wrong-output", "ambiguous")
STARTUP_VARIANTS: Final[tuple[str, ...]] = ("v1", "v2")
CSV_HEADERS: Final[tuple[str, ...]] = ("report_id", "period", "category", "region", "amount")


@dataclass(frozen=True, slots=True)
class ReportRecord:
    """Single immutable synthetic report row."""

    report_id: str
    period: str
    category: str
    region: str
    amount: Decimal


SYNTHETIC_RECORDS: Final[tuple[ReportRecord, ...]] = (
    ReportRecord("RPT-001", "2026-11", "sales", "North", Decimal("12500")),
    ReportRecord("RPT-002", "2026-11", "sales", "South", Decimal("9800")),
    ReportRecord("RPT-003", "2026-11", "sales", "West", Decimal("15600")),
    ReportRecord("RPT-004", "2026-11", "inventory", "North", Decimal("4200")),
    ReportRecord("RPT-005", "2026-11", "inventory", "South", Decimal("3500")),
    ReportRecord("RPT-006", "2026-12", "sales", "North", Decimal("14200")),
    ReportRecord("RPT-007", "2026-12", "sales", "West", Decimal("18900")),
    ReportRecord("RPT-008", "2026-12", "inventory", "East", Decimal("6100")),
)


def get_records(period: str, category: str, variant: str = "v1") -> list[ReportRecord]:
    """Return deterministic synthetic records for validated inputs."""
    if period not in ALLOWED_PERIODS:
        raise ValueError(f"Unsupported report period: {period}")
    if category not in ALLOWED_CATEGORIES:
        raise ValueError(f"Unsupported report category: {category}")
    if variant not in ALLOWED_VARIANTS:
        raise ValueError(f"Unsupported fixture variant: {variant}")

    effective_category = category
    if variant == "wrong-output" and period == "2026-11" and category == "sales":
        effective_category = "inventory"

    return [
        record
        for record in SYNTHETIC_RECORDS
        if record.period == period and record.category == effective_category
    ]


def compute_total(records: list[ReportRecord]) -> Decimal:
    """Compute exact Decimal total without floating-point arithmetic."""
    return sum((record.amount for record in records), Decimal("0"))


def build_csv_bytes(period: str, category: str, variant: str = "v1") -> tuple[str, bytes]:
    """Render deterministic UTF-8 CSV bytes and fixed attachment filename."""
    records = get_records(period=period, category=category, variant=variant)
    buffer = io.StringIO(newline="")
    writer = csv.writer(buffer, lineterminator="\n")
    writer.writerow(CSV_HEADERS)
    for record in records:
        writer.writerow(
            [
                record.report_id,
                record.period,
                record.category,
                record.region,
                str(record.amount),
            ]
        )
    filename = f"{category}-{period}.csv"
    return filename, buffer.getvalue().encode("utf-8")
