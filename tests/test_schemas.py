"""Positive and negative Pydantic schema validation tests for RecorderSession and Workflow."""

from __future__ import annotations

import copy
import json
from pathlib import Path
from typing import Any

import pytest
from pydantic import ValidationError

from manorax.exceptions import RecorderValidationError
from manorax.generator import load_recorder_session_json
from manorax.schemas import RecorderSession, Workflow

RECORDER_FIXTURE_PATH = Path(__file__).resolve().parent / "fixtures" / "recorder-session-v1.json"
WORKFLOW_FIXTURE_PATH = Path(__file__).resolve().parent / "fixtures" / "workflow-v1.json"


def _base_recording() -> dict[str, Any]:
    return json.loads(RECORDER_FIXTURE_PATH.read_text(encoding="utf-8"))


def _base_workflow() -> dict[str, Any]:
    return json.loads(WORKFLOW_FIXTURE_PATH.read_text(encoding="utf-8"))


def test_recorder_fixture_validates_strictly() -> None:
    session = RecorderSession.model_validate(_base_recording(), strict=True)
    assert session.schema_version == "0.1.0"
    assert session.status == "stopped"
    assert session.event_count == 4


def test_workflow_fixture_validates_strictly() -> None:
    wf = Workflow.model_validate(_base_workflow(), strict=True)
    assert wf.schema_version == "0.1.0"
    assert len(wf.steps) == 4
    assert wf.verification.expected_total_amount == "37900"


def test_duplicate_json_keys_rejected() -> None:
    raw = '{"schema_version": "0.1.0", "schema_version": "0.1.0"}'
    with pytest.raises(RecorderValidationError):
        load_recorder_session_json(raw)


def _mutated_recording(mutator: Any) -> dict[str, Any]:
    data = copy.deepcopy(_base_recording())
    mutator(data)
    return data


@pytest.mark.parametrize(
    "case_name,mutator",
    [
        ("unsupported_schema_version", lambda d: d.__setitem__("schema_version", "9.9.9")),
        ("invalid_session_id", lambda d: d.__setitem__("session_id", "bad id!")),
        ("recording_still_active", lambda d: d.__setitem__("status", "recording")),
        ("incorrect_event_count", lambda d: d.__setitem__("event_count", 3)),
        ("missing_event", lambda d: d["events"].pop()),
        (
            "duplicate_event_id",
            lambda d: d["events"][1].__setitem__("event_id", d["events"][0]["event_id"]),
        ),
        (
            "duplicate_sequence",
            lambda d: d["events"][1].__setitem__("sequence", 1),
        ),
        (
            "non_contiguous_sequence",
            lambda d: d["events"][3].__setitem__("sequence", 5),
        ),
        (
            "malformed_timestamp",
            lambda d: d["events"][0].__setitem__("timestamp", "not-a-timestamp"),
        ),
        (
            "naive_timestamp",
            lambda d: d["events"][0].__setitem__("timestamp", "2026-12-22T12:00:00"),
        ),
        ("unsupported_origin", lambda d: d.__setitem__("allowed_origin", "https://example.com")),
        ("incorrect_port", lambda d: d.__setitem__("allowed_origin", "http://127.0.0.1:9999")),
        ("unsupported_scheme", lambda d: d.__setitem__("allowed_origin", "https://127.0.0.1:8765")),
        ("unsupported_route", lambda d: d["events"][0]["page"].__setitem__("path", "/admin")),
        ("unsupported_variant", lambda d: d["events"][0]["page"].__setitem__("variant", "v3")),
        ("unsupported_event_type", lambda d: d["events"][3].__setitem__("event_type", "input")),
        ("unsupported_element_id", lambda d: d["events"][3]["element"].__setitem__("id", "submit-btn")),
        ("unsupported_report_period", lambda d: d["events"][1]["data"].__setitem__("value", "2099-01")),
        ("unsupported_report_type", lambda d: d["events"][2]["data"].__setitem__("value", "payroll")),
        ("missing_required_field", lambda d: d.pop("allowed_origin")),
        ("unexpected_top_field", lambda d: d.__setitem__("extra_field", "nope")),
        ("invalid_field_type", lambda d: d.__setitem__("event_count", "4")),
        ("sensitive_payload_field", lambda d: d["events"][1]["data"].__setitem__("password", "secret")),
    ],
)
def test_invalid_recorder_session_rejected(case_name: str, mutator: Any) -> None:
    payload = _mutated_recording(mutator)
    with pytest.raises(ValidationError):
        RecorderSession.model_validate(payload, strict=True)


def _mutated_workflow(mutator: Any) -> dict[str, Any]:
    data = copy.deepcopy(_base_workflow())
    mutator(data)
    return data


@pytest.mark.parametrize(
    "action_name",
    ["click", "fill", "wait_for", "assert", "eval", "execute_script", "shell", "command"],
)
def test_unsupported_workflow_actions_rejected(action_name: str) -> None:
    payload = _mutated_workflow(lambda w: w["steps"][3].__setitem__("action", action_name))
    with pytest.raises(ValidationError):
        Workflow.model_validate(payload, strict=True)


@pytest.mark.parametrize(
    "case_name,mutator",
    [
        ("url_credentials", lambda w: w["steps"][0].__setitem__("url", "http://user:pass@127.0.0.1:8765/reports?variant=v1")),
        ("external_origin", lambda w: w.__setitem__("allowed_origins", ["https://evil.example"])),
        ("arbitrary_css_selector", lambda w: w["steps"][3]["locator"].__setitem__("value", "button.primary:nth-child(2)")),
        ("arbitrary_xpath_type", lambda w: w["steps"][3]["locator"].__setitem__("type", "xpath")),
        ("arbitrary_code_field", lambda w: w["steps"][3].__setitem__("script", "alert(1)")),
        ("invalid_provenance_session", lambda w: w["steps"][0]["source_events"][0].__setitem__("session_id", "other-session")),
        ("empty_source_events", lambda w: w["steps"][0].__setitem__("source_events", [])),
        ("invalid_outcome_filename", lambda w: w["verification"].__setitem__("expected_filename", "other.csv")),
        ("invalid_outcome_headers", lambda w: w["verification"].__setitem__("expected_headers", ["a", "b"])),
        ("invalid_outcome_total", lambda w: w["verification"].__setitem__("expected_total_amount", "999")),
        ("invalid_outcome_rows", lambda w: w["verification"].__setitem__("expected_row_count", 99)),
    ],
)
def test_invalid_workflow_rejected(case_name: str, mutator: Any) -> None:
    payload = _mutated_workflow(mutator)
    with pytest.raises(ValidationError):
        Workflow.model_validate(payload, strict=True)
