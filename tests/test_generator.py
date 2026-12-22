"""Positive and negative tests for MANORAX deterministic structured workflow generation."""

from __future__ import annotations

import copy
import json
from pathlib import Path
from typing import Any

import pytest

from manorax.exceptions import RecorderValidationError, WorkflowGenerationError
from manorax.generator import (
    canonical_workflow_json,
    compute_workflow_hash,
    generate_workflow,
    serialize_workflow,
)
from manorax.schemas import RecorderSession, Workflow

RECORDER_FIXTURE_PATH = Path(__file__).resolve().parent / "fixtures" / "recorder-session-v1.json"
WORKFLOW_FIXTURE_PATH = Path(__file__).resolve().parent / "fixtures" / "workflow-v1.json"


def _load_recording() -> dict[str, Any]:
    return json.loads(RECORDER_FIXTURE_PATH.read_text(encoding="utf-8"))


def _load_expected_workflow() -> dict[str, Any]:
    return json.loads(WORKFLOW_FIXTURE_PATH.read_text(encoding="utf-8"))


def test_generate_workflow_matches_independent_fixture() -> None:
    recording = _load_recording()
    recording_snapshot = copy.deepcopy(recording)

    workflow = generate_workflow(recording, input_classification="synthetic_fixture")
    expected = _load_expected_workflow()

    # 15. Input recording is not mutated
    assert recording == recording_snapshot

    # 3-10. Four ordered steps, provenance, strict validation, outcome contract
    assert len(workflow.steps) == 4
    assert workflow.steps[0].action == "navigate"
    assert workflow.steps[0].url == "http://127.0.0.1:8765/reports?variant=v1"
    assert workflow.steps[1].action == "select_option"
    assert workflow.steps[1].locator.value == "#report-period"
    assert workflow.steps[1].value == "2026-11"
    assert workflow.steps[2].action == "select_option"
    assert workflow.steps[2].locator.value == "#report-type"
    assert workflow.steps[2].value == "sales"
    assert workflow.steps[3].action == "download"
    assert workflow.steps[3].locator.value == "#export-csv"
    assert workflow.steps[3].artifact_id == "report"

    for idx, step in enumerate(workflow.steps, start=1):
        assert len(step.source_events) == 1
        assert step.source_events[0].session_id == recording["session_id"]
        assert step.source_events[0].event_id == recording["events"][idx - 1]["event_id"]
        assert step.source_events[0].sequence == idx

    assert workflow.model_dump(mode="json") == expected


def test_workflow_serialization_round_trip_and_determinism() -> None:
    recording = _load_recording()
    wf1 = generate_workflow(recording)
    wf2 = generate_workflow(RecorderSession.model_validate(recording, strict=True))

    serialized = serialize_workflow(wf1)
    reloaded = Workflow.model_validate_json(serialized, strict=True)
    assert reloaded == wf1
    assert canonical_workflow_json(wf1) == canonical_workflow_json(wf2)
    assert compute_workflow_hash(wf1) == compute_workflow_hash(wf2)


def test_hash_changes_on_meaningful_modification() -> None:
    wf1 = generate_workflow(_load_recording())
    modified_recording = _load_recording()
    modified_recording["session_id"] = "w01-demo-session-002"
    wf2 = generate_workflow(modified_recording)
    assert compute_workflow_hash(wf1) != compute_workflow_hash(wf2)


def test_reject_extra_event_or_wrong_order_or_v2_recording() -> None:
    # Extra event (5 events)
    extra = _load_recording()
    extra_ev = copy.deepcopy(extra["events"][3])
    extra_ev["event_id"] = "evt-0005"
    extra_ev["sequence"] = 5
    extra["events"].append(extra_ev)
    extra["event_count"] = 5
    with pytest.raises(WorkflowGenerationError):
        generate_workflow(extra)

    # Incorrect ordering (swap step 2 and step 3)
    swapped = _load_recording()
    swapped["events"][1], swapped["events"][2] = swapped["events"][2], swapped["events"][1]
    swapped["events"][1]["sequence"] = 2
    swapped["events"][2]["sequence"] = 3
    with pytest.raises(WorkflowGenerationError):
        generate_workflow(swapped)

    # V2 recording rejected for W-01 generation
    v2_rec = _load_recording()
    for ev in v2_rec["events"]:
        ev["page"]["variant"] = "v2"
    v2_rec["events"][3]["element"]["id"] = "download-report"
    with pytest.raises(WorkflowGenerationError):
        generate_workflow(v2_rec)

    # Active recording rejected
    active = _load_recording()
    active["status"] = "recording"
    with pytest.raises(RecorderValidationError):
        generate_workflow(active)
