"""Strict Pydantic v2 schemas for MANORAX Recorder v0.1.0 and Workflow v0.1.0."""

from __future__ import annotations

from datetime import datetime
from decimal import Decimal, InvalidOperation
from typing import Annotated, Literal, Union
from urllib.parse import urlsplit

from pydantic import BaseModel, ConfigDict, Field, field_validator, model_validator

STRICT_CONFIG = ConfigDict(extra="forbid", strict=True)

ALLOWED_ORIGIN = "http://127.0.0.1:8765"
ALLOWED_REPORT_URL_V1 = "http://127.0.0.1:8765/reports?variant=v1"
EXPECTED_CSV_HEADERS = ["report_id", "period", "category", "region", "amount"]


class RecorderPage(BaseModel):
    model_config = STRICT_CONFIG

    path: Literal["/reports"]
    variant: Literal["v1", "v2"]


class RecorderElement(BaseModel):
    model_config = STRICT_CONFIG

    tag: Literal["select", "button"]
    id: Literal["report-period", "report-type", "export-csv", "download-report"]
    role: Literal["combobox", "button"]


class RecorderEvent(BaseModel):
    model_config = STRICT_CONFIG

    event_id: str = Field(min_length=1, max_length=64)
    sequence: int = Field(ge=1)
    event_type: Literal["navigate", "change", "click"]
    timestamp: str = Field(min_length=10, max_length=64)
    page: RecorderPage
    element: RecorderElement | None
    data: dict[str, str]

    @field_validator("timestamp")
    @classmethod
    def validate_iso_timestamp(cls, value: str) -> str:
        normalized = value.replace("Z", "+00:00") if value.endswith("Z") else value
        try:
            parsed = datetime.fromisoformat(normalized)
        except ValueError as exc:
            raise ValueError("Invalid ISO-8601 timestamp") from exc
        if parsed.tzinfo is None:
            raise ValueError("Timestamp must include timezone offset")
        return value

    @model_validator(mode="after")
    def validate_event_shape(self) -> RecorderEvent:
        if self.event_type == "navigate":
            if self.element is not None:
                raise ValueError("navigate event must have element=None")
            if self.data != {}:
                raise ValueError("navigate event must have empty data")
            return self

        if self.element is None:
            raise ValueError(f"{self.event_type} event requires element metadata")

        if self.event_type == "change":
            if self.element.id == "report-period":
                allowed_values = {"2026-11", "2026-12"}
            elif self.element.id == "report-type":
                allowed_values = {"sales", "inventory"}
            else:
                raise ValueError(f"change event not allowed for element {self.element.id}")
            if self.element.tag != "select" or self.element.role != "combobox":
                raise ValueError("change event element must be select/combobox")
            if set(self.data.keys()) != {"value"} or self.data["value"] not in allowed_values:
                raise ValueError(f"Invalid change value for {self.element.id}")
            return self

        # click
        if self.element.id not in {"export-csv", "download-report"}:
            raise ValueError(f"click event not allowed for element {self.element.id}")
        if self.element.tag != "button" or self.element.role != "button":
            raise ValueError("click event element must be button/button")
        if self.data != {}:
            raise ValueError("click event must have empty data")
        return self


class RecorderSession(BaseModel):
    model_config = STRICT_CONFIG

    schema_version: Literal["0.1.0"]
    session_id: str = Field(pattern=r"^[a-zA-Z0-9_-]{4,64}$")
    status: Literal["stopped"]
    allowed_origin: Literal["http://127.0.0.1:8765"]
    event_count: int = Field(ge=1, le=50)
    events: list[RecorderEvent]

    @model_validator(mode="after")
    def validate_session_integrity(self) -> RecorderSession:
        if len(self.events) != self.event_count:
            raise ValueError("event_count must match len(events)")
        seen_ids: set[str] = set()
        for idx, event in enumerate(self.events, start=1):
            if event.sequence != idx:
                raise ValueError(f"Expected sequence {idx}, got {event.sequence}")
            if event.event_id in seen_ids:
                raise ValueError(f"Duplicate event_id: {event.event_id}")
            seen_ids.add(event.event_id)
        return self


class SourceEventRef(BaseModel):
    model_config = STRICT_CONFIG

    session_id: str = Field(pattern=r"^[a-zA-Z0-9_-]{4,64}$")
    event_id: str = Field(min_length=1, max_length=64)
    sequence: int = Field(ge=1)


class LocatorSpec(BaseModel):
    model_config = STRICT_CONFIG

    type: Literal["css_id"]
    value: Literal["#report-period", "#report-type", "#export-csv", "#download-report"]


class NavigateStep(BaseModel):
    model_config = STRICT_CONFIG

    id: str = Field(pattern=r"^step-[0-9]+$")
    action: Literal["navigate"]
    url: Literal["http://127.0.0.1:8765/reports?variant=v1"]
    source_events: list[SourceEventRef] = Field(min_length=1)

    @field_validator("url")
    @classmethod
    def validate_url_components(cls, value: str) -> str:
        parts = urlsplit(value)
        if parts.scheme != "http" or parts.netloc != "127.0.0.1:8765":
            raise ValueError("URL origin must be http://127.0.0.1:8765")
        if parts.username or parts.password or parts.fragment:
            raise ValueError("URL must not contain credentials or fragment")
        if parts.path != "/reports":
            raise ValueError("URL path must be /reports")
        return value


class SelectOptionStep(BaseModel):
    model_config = STRICT_CONFIG

    id: str = Field(pattern=r"^step-[0-9]+$")
    action: Literal["select_option"]
    locator: LocatorSpec
    value: Literal["2026-11", "2026-12", "sales", "inventory"]
    source_events: list[SourceEventRef] = Field(min_length=1)

    @model_validator(mode="after")
    def validate_locator_and_value(self) -> SelectOptionStep:
        if self.locator.value == "#report-period" and self.value not in {"2026-11", "2026-12"}:
            raise ValueError("Invalid period value for #report-period")
        if self.locator.value == "#report-type" and self.value not in {"sales", "inventory"}:
            raise ValueError("Invalid category value for #report-type")
        if self.locator.value not in {"#report-period", "#report-type"}:
            raise ValueError("select_option requires #report-period or #report-type")
        return self


class DownloadStep(BaseModel):
    model_config = STRICT_CONFIG

    id: str = Field(pattern=r"^step-[0-9]+$")
    action: Literal["download"]
    locator: LocatorSpec
    artifact_id: Literal["report"]
    source_events: list[SourceEventRef] = Field(min_length=1)

    @model_validator(mode="after")
    def validate_download_locator(self) -> DownloadStep:
        if self.locator.value not in {"#export-csv", "#download-report"}:
            raise ValueError("download step requires #export-csv or #download-report locator")
        return self


WorkflowStep = Annotated[
    Union[NavigateStep, SelectOptionStep, DownloadStep],
    Field(discriminator="action"),
]


class CsvVerificationConfig(BaseModel):
    model_config = STRICT_CONFIG

    type: Literal["csv"]
    artifact_id: Literal["report"]
    fixture_id: Literal["sales-2026-11"]
    expected_filename: Literal["sales-2026-11.csv"]
    expected_headers: list[str]
    expected_row_count: Literal[3]
    expected_period: Literal["2026-11"]
    expected_category: Literal["sales"]
    expected_total_amount: Literal["37900"]

    @field_validator("expected_headers")
    @classmethod
    def validate_headers(cls, value: list[str]) -> list[str]:
        if value != EXPECTED_CSV_HEADERS:
            raise ValueError("expected_headers must match contract order")
        return value

    @field_validator("expected_total_amount")
    @classmethod
    def validate_decimal_string(cls, value: str) -> str:
        try:
            parsed = Decimal(value)
        except InvalidOperation as exc:
            raise ValueError("expected_total_amount must be a valid Decimal string") from exc
        if parsed != Decimal("37900"):
            raise ValueError("expected_total_amount must equal 37900")
        return value


class WorkflowMetadata(BaseModel):
    model_config = STRICT_CONFIG

    input_classification: Literal["synthetic_fixture", "recorder_export"]
    source_schema_version: Literal["0.1.0"]
    generator_version: Literal["0.1.0"]
    policy_id: Literal["w01-local-demo-v1"]


class Workflow(BaseModel):
    model_config = STRICT_CONFIG

    schema_version: Literal["0.1.0"]
    workflow_id: Literal["w01-report-download"]
    name: Literal["W-01 Report Download (Sales 2026-11)"]
    version: int = Field(ge=1)
    source_session_id: str = Field(pattern=r"^[a-zA-Z0-9_-]{4,64}$")
    allowed_origins: list[Literal["http://127.0.0.1:8765"]] = Field(min_length=1, max_length=1)
    steps: list[WorkflowStep] = Field(min_length=4, max_length=4)
    verification: CsvVerificationConfig
    metadata: WorkflowMetadata

    @model_validator(mode="after")
    def validate_step_order_and_provenance(self) -> Workflow:
        expected_actions = ("navigate", "select_option", "select_option", "download")
        actual_actions = tuple(step.action for step in self.steps)
        if actual_actions != expected_actions:
            raise ValueError(f"Expected step order {expected_actions}, got {actual_actions}")
        for idx, step in enumerate(self.steps, start=1):
            if step.id != f"step-{idx}":
                raise ValueError(f"Expected step id step-{idx}, got {step.id}")
            for ref in step.source_events:
                if ref.session_id != self.source_session_id:
                    raise ValueError("Source event session_id must match source_session_id")
        if self.version == 1 and self.steps[3].locator.value != "#export-csv":
            raise ValueError("Original v1 workflow download step must use #export-csv")
        return self
