"""Database initialization, schema versioning, FK, WAL, and restart tests (P-EXP-011)."""

from __future__ import annotations

from pathlib import Path

import pytest
from sqlalchemy import text
from sqlalchemy.exc import IntegrityError

from manorax.database import (
    SUPPORTED_SCHEMA_VERSION,
    SchemaVersionError,
    create_sqlite_engine,
    init_database,
)
from manorax.db_models import SchemaMetaModel, WorkflowRevisionModel


def test_init_database_idempotent_wal_and_fk_enforced(tmp_path: Path) -> None:
    db_path = tmp_path / "manorax.db"
    engine = create_sqlite_engine(db_path)
    try:
        v1 = init_database(engine)
        v2 = init_database(engine)
        assert v1 == SUPPORTED_SCHEMA_VERSION
        assert v2 == SUPPORTED_SCHEMA_VERSION

        with engine.connect() as conn:
            fk = conn.execute(text("PRAGMA foreign_keys")).scalar_one()
            journal = conn.execute(text("PRAGMA journal_mode")).scalar_one()
            assert fk == 1
            assert str(journal).lower() == "wal"

            # Foreign key violation must raise IntegrityError
            with pytest.raises(IntegrityError):
                conn.execute(
                    text(
                        "INSERT INTO workflow_revisions "
                        "(revision_id, workflow_id, version, workflow_hash, lifecycle_status, workflow_json, created_at) "
                        "VALUES ('missing:v1', 'missing', 1, 'a', 'ACTIVE', '{}', '2026-12-22T00:00:00Z')"
                    )
                )
    finally:
        engine.dispose()


def test_incompatible_schema_version_fails_closed_without_dropping_data(tmp_path: Path) -> None:
    db_path = tmp_path / "compat.db"
    engine = create_sqlite_engine(db_path)
    try:
        init_database(engine)
        with engine.begin() as conn:
            conn.execute(text("UPDATE schema_meta SET value = '9.9.9' WHERE key = 'schema_version'"))
    finally:
        engine.dispose()

    engine2 = create_sqlite_engine(db_path)
    try:
        with pytest.raises(SchemaVersionError):
            init_database(engine2)
        with engine2.connect() as conn:
            val = conn.execute(text("SELECT value FROM schema_meta WHERE key = 'schema_version'")).scalar_one()
            assert val == "9.9.9"
    finally:
        engine2.dispose()


def test_database_path_traversal_rejected() -> None:
    with pytest.raises(ValueError):
        create_sqlite_engine(Path("../escape.db"))
