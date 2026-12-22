"""Deterministic structured workflow generator for MANORAX W-01."""

from __future__ import annotations

import hashlib
import json
from typing import Any, Literal

from pydantic import ValidationError

from manorax.exceptions import (
    RecorderValidationError,
    WorkflowGenerationError,
    WorkflowValidationError,
)
from manorax.schemas import (
    ALLOWED_ORIGIN,
    ALLOWED_REPORT_URL_V1,
    EXPECTED_CSV_HEADERS,
    CsvVerificationConfig,
    DownloadStep,
    LocatorSpec,
    NavigateStep,
    RecorderSession,
    SelectOptionStep,
    SourceEventRef,
    Workflow,
    WorkflowMetadata,
)


def _reject_duplicate_keys(pairs: list[tuple[str, Any]]) -> dict[str, Any]:
    obj: dict[str, Any] = {}
    for key, value in pairs:
        if key in obj:
            raise ValueError(f"Duplicate JSON key: {key}")
        obj[key] = value
    return obj


def _format_pydantic_errors(exc: ValidationError) -> list[str]:
    return [f"{'.'.join(str(p) for p in err['loc'])}: {err['msg']}" for err in exc.errors()]


def load_recorder_session_json(raw_json: str) -> RecorderSession:
    """Parse raw JSON strictly (rejecting duplicate keys) and validate RecorderSession."""
    try:
        payload = json.loads(raw_json, object_pairs_hook=_reject_duplicate_keys)
    except (json.JSONDecodeError, ValueError) as exc:
        raise RecorderValidationError(f"Invalid recorder JSON: {exc}") from exc

    if not isinstance(payload, dict):
        raise RecorderValidationError("Recorder JSON root must be an object.")
    return validate_recorder_session(payload)


def validate_recorder_session(session_input: dict[str, Any] | RecorderSession) -> RecorderSession:
    """Validate a recorder-session dict or model without mutating the input."""
    if isinstance(session_input, RecorderSession):
        return session_input
    if not isinstance(session_input, dict):
        raise RecorderValidationError("Recorder session input must be a dict or RecorderSession.")
    try:
        return RecorderSession.model_validate(session_input, strict=True)
    except ValidationError as exc:
        errors = _format_pydantic_errors(exc)
        raise RecorderValidationError("Recorder session validation failed.", errors=errors) from exc


def generate_workflow(
    session_input: dict[str, Any] | RecorderSession | str,
    *,
    input_classification: Literal["synthetic_fixture", "recorder_export"] = "recorder_export",
) -> Workflow:
    """Deterministically transform a validated 4-event W-01 V1 recording into a Workflow."""
    if isinstance(session_input, str):
        session = load_recorder_session_json(session_input)
    else:
        session = validate_recorder_session(session_input)

    if session.event_count != 4 or len(session.events) != 4:
        raise WorkflowGenerationError(
            f"W-01 generation requires exactly 4 events, got {session.event_count}."
        )

    ev1, ev2, ev3, ev4 = session.events

    if ev1.event_type != "navigate" or ev1.page.path != "/reports" or ev1.page.variant != "v1":
        raise WorkflowGenerationError("Event 1 must be navigate to /reports variant v1.")

    if (
        ev2.event_type != "change"
        or ev2.page.variant != "v1"
        or ev2.element is None
        or ev2.element.id != "report-period"
        or ev2.data.get("value") != "2026-11"
    ):
        raise WorkflowGenerationError("Event 2 must be change on #report-period with value 2026-11.")

    if (
        ev3.event_type != "change"
        or ev3.page.variant != "v1"
        or ev3.element is None
        or ev3.element.id != "report-type"
        or ev3.data.get("value") != "sales"
    ):
        raise WorkflowGenerationError("Event 3 must be change on #report-type with value sales.")

    if (
        ev4.event_type != "click"
        or ev4.page.variant != "v1"
        or ev4.element is None
        or ev4.element.id != "export-csv"
    ):
        raise WorkflowGenerationError("Event 4 must be click on #export-csv (V1).")

    def _ref(ev: Any) -> list[SourceEventRef]:
        return [
            SourceEventRef(
                session_id=session.session_id,
                event_id=ev.event_id,
                sequence=ev.sequence,
            )
        ]

    steps = [
        NavigateStep(
            id="step-1",
            action="navigate",
            url=ALLOWED_REPORT_URL_V1,
            source_events=_ref(ev1),
        ),
        SelectOptionStep(
            id="step-2",
            action="select_option",
            locator=LocatorSpec(type="css_id", value="#report-period"),
            value="2026-11",
            source_events=_ref(ev2),
        ),
        SelectOptionStep(
            id="step-3",
            action="select_option",
            locator=LocatorSpec(type="css_id", value="#report-type"),
            value="sales",
            source_events=_ref(ev3),
        ),
        DownloadStep(
            id="step-4",
            action="download",
            locator=LocatorSpec(type="css_id", value="#export-csv"),
            artifact_id="report",
            source_events=_ref(ev4),
        ),
    ]

    candidate_payload: dict[str, Any] = {
        "schema_version": "0.1.0",
        "workflow_id": "w01-report-download",
        "name": "W-01 Report Download (Sales 2026-11)",
        "version": 1,
        "source_session_id": session.session_id,
        "allowed_origins": [ALLOWED_ORIGIN],
        "steps": [step.model_dump(mode="python") for step in steps],
        "verification": CsvVerificationConfig(
            type="csv",
            artifact_id="report",
            fixture_id="sales-2026-11",
            expected_filename="sales-2026-11.csv",
            expected_headers=list(EXPECTED_CSV_HEADERS),
            expected_row_count=3,
            expected_period="2026-11",
            expected_category="sales",
            expected_total_amount="37900",
        ).model_dump(mode="python"),
        "metadata": WorkflowMetadata(
            input_classification=input_classification,
            source_schema_version="0.1.0",
            generator_version="0.1.0",
            policy_id="w01-local-demo-v1",
        ).model_dump(mode="python"),
    }

    try:
        return Workflow.model_validate(candidate_payload, strict=True)
    except ValidationError as exc:
        errors = _format_pydantic_errors(exc)
        raise WorkflowValidationError("Generated workflow failed validation.", errors=errors) from exc


def canonical_workflow_json(workflow: Workflow) -> str:
    """Serialize a validated Workflow into deterministic canonical JSON."""
    return json.dumps(
        workflow.model_dump(mode="json"),
        sort_keys=True,
        separators=(",", ":"),
        ensure_ascii=False,
    )


def compute_workflow_hash(workflow: Workflow) -> str:
    """Compute SHA-256 hex digest over canonical_workflow_json(workflow)."""
    return hashlib.sha256(canonical_workflow_json(workflow).encode("utf-8")).hexdigest()


def serialize_workflow(workflow: Workflow, *, indent: int = 2) -> str:
    """Serialize a validated Workflow into readable JSON."""
    return json.dumps(workflow.model_dump(mode="json"), indent=indent, ensure_ascii=False) + "\n"
