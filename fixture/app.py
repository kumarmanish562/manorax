"""FastAPI application for the MANORAX W-01 controlled local demo fixture."""

from __future__ import annotations

import html
import os
from pathlib import Path
from typing import Final

from fastapi import FastAPI, HTTPException, Query
from fastapi.responses import HTMLResponse, JSONResponse, Response
from fastapi.staticfiles import StaticFiles

from fixture.report_data import (
    ALLOWED_CATEGORIES,
    ALLOWED_PERIODS,
    ALLOWED_VARIANTS,
    STARTUP_VARIANTS,
    build_csv_bytes,
    compute_total,
    get_records,
)

BASE_DIR: Final[Path] = Path(__file__).resolve().parent
TEMPLATE_PATH: Final[Path] = BASE_DIR / "templates" / "reports.html"
STATIC_DIR: Final[Path] = BASE_DIR / "static"


def resolve_startup_variant(configured_variant: str | None = None) -> str:
    """Validate startup variant configuration, defaulting to v1."""
    raw = configured_variant if configured_variant is not None else os.environ.get("MANORAX_DEMO_VARIANT", "v1")
    normalized = raw.strip().lower()
    if normalized not in STARTUP_VARIANTS:
        raise ValueError(f"MANORAX_DEMO_VARIANT must be one of {STARTUP_VARIANTS}, got {raw!r}")
    return normalized


def _render_reports_html(variant: str, period: str, category: str) -> str:
    template = TEMPLATE_PATH.read_text(encoding="utf-8")
    records = get_records(period=period, category=category, variant=variant)
    total = compute_total(records)

    period_options = "\n".join(
        f'<option value="{html.escape(p)}"{" selected" if p == period else ""}>{html.escape(p)}</option>'
        for p in ALLOWED_PERIODS
    )
    category_options = "\n".join(
        f'<option value="{html.escape(c)}"{" selected" if c == category else ""}>{html.escape(c.title())}</option>'
        for c in ALLOWED_CATEGORIES
    )

    if variant == "v1":
        export_controls = '<button id="export-csv" type="submit" class="primary-btn">Export CSV</button>'
    elif variant == "v2":
        export_controls = '<button id="download-report" type="submit" class="primary-btn">Export CSV</button>'
    elif variant == "ambiguous":
        export_controls = (
            '<button id="export-primary" type="submit" class="primary-btn export-candidate">Export CSV</button>\n'
            '<button id="export-secondary" type="submit" class="primary-btn export-candidate">Export CSV</button>'
        )
    else:  # wrong-output
        export_controls = '<button id="export-csv" type="submit" class="primary-btn">Export CSV</button>'

    table_rows = "\n".join(
        "<tr>"
        f"<td>{html.escape(r.report_id)}</td>"
        f"<td>{html.escape(r.period)}</td>"
        f"<td>{html.escape(r.category)}</td>"
        f"<td>{html.escape(r.region)}</td>"
        f"<td>{html.escape(str(r.amount))}</td>"
        "</tr>"
        for r in records
    )

    error_block = ""
    if variant == "wrong-output":
        error_block = (
            '<div class="error-banner" role="alert">'
            "Negative test variant: wrong-output mode active."
            "</div>"
        )

    replacements = {
        "{{VARIANT_LABEL}}": html.escape(variant.upper()),
        "{{VARIANT_VALUE}}": html.escape(variant),
        "{{PERIOD_VALUE}}": html.escape(period),
        "{{CATEGORY_VALUE}}": html.escape(category),
        "{{PERIOD_OPTIONS}}": period_options,
        "{{CATEGORY_OPTIONS}}": category_options,
        "{{EXPORT_CONTROLS}}": export_controls,
        "{{TABLE_ROWS}}": table_rows,
        "{{ROW_COUNT}}": str(len(records)),
        "{{TOTAL_AMOUNT}}": str(total),
        "{{ERROR_BLOCK}}": error_block,
    }
    rendered = template
    for placeholder, value in replacements.items():
        rendered = rendered.replace(placeholder, value)
    return rendered


def create_app(default_variant: str | None = None, force_variant: str | None = None) -> FastAPI:
    """Create a FastAPI app configured for a validated default variant."""
    active_default = resolve_startup_variant(default_variant)
    forced_variant: str | None = None
    if force_variant is not None:
        normalized_forced = force_variant.strip().lower()
        if normalized_forced not in ALLOWED_VARIANTS:
            raise ValueError(f"force_variant must be one of {ALLOWED_VARIANTS}, got {force_variant!r}")
        forced_variant = normalized_forced
    app = FastAPI(title="MANORAX Demo Portal", version="0.1.0", docs_url=None, redoc_url=None)
    app.state.force_variant = forced_variant
    app.mount("/static", StaticFiles(directory=str(STATIC_DIR)), name="static")

    @app.get("/", response_class=HTMLResponse)
    def index() -> HTMLResponse:
        body = (
            "<!DOCTYPE html><html lang='en'><head><meta charset='utf-8' />"
            "<title>MANORAX Demo Portal</title>"
            "<link rel='stylesheet' href='/static/styles.css' /></head>"
            "<body><main class='container'><section class='card'>"
            "<h1>MANORAX Demo Portal</h1>"
            "<p>Controlled local synthetic reporting fixture.</p>"
            f"<p><a href='/reports?variant={html.escape(active_default)}'>Open Report Center</a></p>"
            "</section></main></body></html>"
        )
        return HTMLResponse(content=body)

    @app.get("/health", response_class=JSONResponse)
    def health() -> JSONResponse:
        return JSONResponse(content={"status": "ok", "service": "manorax-demo-fixture", "default_variant": active_default})

    @app.get("/reports", response_class=HTMLResponse)
    def reports(
        variant: str | None = Query(default=None),
        period: str = Query(default="2026-11"),
        category: str = Query(default="sales"),
    ) -> HTMLResponse:
        requested_variant = (variant if variant is not None else active_default).strip().lower()
        if requested_variant not in ALLOWED_VARIANTS:
            raise HTTPException(status_code=400, detail=f"Unsupported variant: {requested_variant}")
        if period not in ALLOWED_PERIODS:
            raise HTTPException(status_code=400, detail=f"Unsupported report period: {period}")
        if category not in ALLOWED_CATEGORIES:
            raise HTTPException(status_code=400, detail=f"Unsupported report category: {category}")
        effective_variant = app.state.force_variant or requested_variant
        return HTMLResponse(content=_render_reports_html(effective_variant, period, category))

    @app.get("/export")
    def export_csv(
        period: str = Query(...),
        category: str = Query(...),
        variant: str | None = Query(default=None),
    ) -> Response:
        selected_variant = (variant if variant is not None else active_default).strip().lower()
        if selected_variant not in ALLOWED_VARIANTS:
            raise HTTPException(status_code=400, detail=f"Unsupported variant: {selected_variant}")
        if period not in ALLOWED_PERIODS:
            raise HTTPException(status_code=400, detail=f"Unsupported report period: {period}")
        if category not in ALLOWED_CATEGORIES:
            raise HTTPException(status_code=400, detail=f"Unsupported report category: {category}")

        filename, payload = build_csv_bytes(period=period, category=category, variant=selected_variant)
        return Response(
            content=payload,
            media_type="text/csv; charset=utf-8",
            headers={"Content-Disposition": f'attachment; filename="{filename}"'},
        )

    return app


app = create_app()


if __name__ == "__main__":
    import uvicorn

    uvicorn.run(app, host="127.0.0.1", port=8765)
