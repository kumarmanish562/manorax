"""Automated tests for SQLite 0.1.0 -> 0.2.0 additive migration and integrity."""

from __future__ import annotations

import json
from pathlib import Path

import pytest
from sqlalchemy import inspect, text
from sqlalchemy.exc import IntegrityError

from manorax.database import (
    PREVIOUS_SCHEMA_VERSION,
    SUPPORTED_SCHEMA_VERSION,
    SchemaVersionError,
    create_sqlite_engine,
    init_database,
)
from manorax.db_models import ApplicationJobModel, ExecutionReservationModel, WorkflowModel
from manorax.store import ManoraxStore

WORKFLOW_FIXTURE_PATH = Path(__file__).resolve().parent / "fixtures" / "workflow-v1.json"


def _create_populated_010_db(db_path: Path) -> None:
    """Create a genuine populated 0.1.0 SQLite database using the 10-table schema."""
    engine = create_sqlite_engine(db_path)
    # Create only the 10 v0.1.0 tables (exclude application_jobs and execution_reservations)
    v010_tables = [
        tbl
        for name, tbl in WorkflowModel.metadata.tables.items()
        if name not in {"application_jobs", "execution_reservations"}
    ]
    WorkflowModel.metadata.create_all(engine, tables=v010_tables)
    with engine.begin() as conn:
        conn.execute(
            text("INSERT INTO schema_meta (key, value) VALUES ('schema_version', :ver)"),
            {"ver": PREVIOUS_SCHEMA_VERSION},
        )
    store = ManoraxStore(engine)
    wf_data = json.loads(WORKFLOW_FIXTURE_PATH.read_text(encoding="utf-8"))
    store.save_initial_workflow(wf_data)
    engine.dispose()


def test_fresh_database_initializes_at_020_with_all_12_tables(tmp_path: Path) -> None:
    db_path = tmp_path / "fresh.db"
    engine = create_sqlite_engine(db_path)
    try:
        ver = init_database(engine)
        assert ver == SUPPORTED_SCHEMA_VERSION == "0.2.0"
        tables = set(inspect(engine).get_table_names())
        assert "application_jobs" in tables
        assert "execution_reservations" in tables
        assert len(tables) == 12
        # Repeat initialization is idempotent
        assert init_database(engine) == "0.2.0"
    finally:
        engine.dispose()


def test_migrate_populated_010_to_020_preserves_data_and_is_idempotent(tmp_path: Path) -> None:
    db_path = tmp_path / "v010.db"
    _create_populated_010_db(db_path)

    engine = create_sqlite_engine(db_path)
    try:
        ver = init_database(engine)
        assert ver == "0.2.0"
        # Repeat migration is safe
        assert init_database(engine) == "0.2.0"

        store = ManoraxStore(engine)
        rev = store.get_active_revision("w01-report-download")
        assert rev.revision_id == "w01-report-download:v1"
        assert len(store.list_audit_events("w01-report-download")) == 1
    finally:
        engine.dispose()


def test_migration_failure_rolls_back_and_rejects_future_version(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    db_path = tmp_path / "fail_mig.db"
    _create_populated_010_db(db_path)

    def _boom(_conn: object) -> None:
        raise RuntimeError("simulated migration failure")

    monkeypatch.setattr("manorax.database._apply_010_to_020_migration", _boom)
    engine = create_sqlite_engine(db_path)
    try:
        with pytest.raises(RuntimeError, match="simulated migration failure"):
            init_database(engine)
        with engine.connect() as conn:
            ver = conn.execute(text("SELECT value FROM schema_meta WHERE key = 'schema_version'")).scalar_one()
            assert ver == "0.1.0"
            wf_count = conn.execute(text("SELECT COUNT(*) FROM workflows")).scalar_one()
            assert wf_count == 1
    finally:
        engine.dispose()

    # Unsupported future schema version rejected without modifying data
    db_future = tmp_path / "future.db"
    eng_f = create_sqlite_engine(db_future)
    try:
        init_database(eng_f)
        with eng_f.begin() as conn:
            conn.execute(text("UPDATE schema_meta SET value = '9.9.9' WHERE key = 'schema_version'"))
        with pytest.raises(SchemaVersionError):
            init_database(eng_f)
    finally:
        eng_f.dispose()


def test_job_and_reservation_constraints_enforced(tmp_path: Path) -> None:
    db_path = tmp_path / "constraints.db"
    engine = create_sqlite_engine(db_path)
    try:
        init_database(engine)
        store = ManoraxStore(engine)
        store.save_initial_workflow(json.loads(WORKFLOW_FIXTURE_PATH.read_text(encoding="utf-8")))

        # Invalid job status rejected by CHECK constraint
        with store.session_factory() as s:
            s.add(
                ApplicationJobModel(
                    job_id="job-bad",
                    job_type="RUN_WORKFLOW",
                    workflow_id="w01-report-download",
                    revision_id="w01-report-download:v1",
                    status="BOGUS",
                    created_at="2026-12-23T00:00:00Z",
                    updated_at="2026-12-23T00:00:00Z",
                )
            )
            with pytest.raises(IntegrityError):
                s.commit()

        # Partial unique index enforces at most 1 active reservation per workflow
        store.acquire_execution_reservation_and_job(
            job_id="job-1",
            reservation_id="res-1",
            workflow_id="w01-report-download",
            revision_id="w01-report-download:v1",
        )
        with store.session_factory() as s2:
            s2.add(
                ApplicationJobModel(
                    job_id="job-2",
                    job_type="RUN_WORKFLOW",
                    workflow_id="w01-report-download",
                    revision_id="w01-report-download:v1",
                    status="QUEUED",
                    created_at="2026-12-23T00:00:00Z",
                    updated_at="2026-12-23T00:00:00Z",
                )
            )
            s2.flush()
            s2.add(
                ExecutionReservationModel(
                    reservation_id="res-2",
                    workflow_id="w01-report-download",
                    revision_id="w01-report-download:v1",
                    job_id="job-2",
                    auth_mode="V1_ORIGINAL",
                    status="RESERVED",
                    created_at="2026-12-23T00:00:00Z",
                    expires_at="2026-12-23T00:05:00Z",
                )
            )
            with pytest.raises(IntegrityError):
                s2.commit()
    finally:
        engine.dispose()
