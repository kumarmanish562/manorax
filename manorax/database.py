"""SQLite database configuration, initialization, and additive 0.1.0 -> 0.2.0 migration."""

from __future__ import annotations

from collections.abc import Iterator
from contextlib import contextmanager
from pathlib import Path
from typing import Final

from sqlalchemy import Engine, create_engine, event, inspect, text
from sqlalchemy.orm import Session, sessionmaker

from manorax.db_models import (
    ApplicationJobModel,
    Base,
    ExecutionReservationModel,
)

PREVIOUS_SCHEMA_VERSION: Final[str] = "0.1.0"
SUPPORTED_SCHEMA_VERSION: Final[str] = "0.2.0"
DEFAULT_DB_PATH: Final[Path] = Path("runtime") / "manorax.db"


class SchemaVersionError(RuntimeError):
    """Raised when an existing database has an incompatible schema version."""


def _validate_db_path(db_path: Path | str) -> str:
    if isinstance(db_path, str) and db_path == ":memory:":
        return "sqlite:///:memory:"
    path_obj = Path(db_path)
    if ".." in path_obj.parts:
        raise ValueError(f"Database path must not contain traversal: {db_path}")
    path_obj.parent.mkdir(parents=True, exist_ok=True)
    return f"sqlite:///{path_obj.as_posix()}"


def create_sqlite_engine(
    db_path: Path | str = DEFAULT_DB_PATH,
    *,
    busy_timeout_ms: int = 5000,
    enable_wal: bool = True,
) -> Engine:
    """Create a SQLAlchemy 2.x SQLite engine with foreign keys and busy timeout enforced."""
    url = _validate_db_path(db_path)
    is_memory = url == "sqlite:///:memory:"
    engine = create_engine(
        url,
        connect_args={"timeout": busy_timeout_ms / 1000.0, "check_same_thread": False},
        future=True,
    )

    @event.listens_for(engine, "connect")
    def _configure_sqlite(dbapi_conn: object, _conn_record: object) -> None:
        cursor = dbapi_conn.cursor()  # type: ignore[attr-defined]
        cursor.execute("PRAGMA foreign_keys = ON")
        cursor.execute(f"PRAGMA busy_timeout = {int(busy_timeout_ms)}")
        if enable_wal and not is_memory:
            cursor.execute("PRAGMA journal_mode = WAL")
            cursor.execute("PRAGMA synchronous = NORMAL")
        else:
            cursor.execute("PRAGMA synchronous = FULL")
        cursor.close()

    return engine


def _apply_010_to_020_migration(conn: object) -> None:
    """Add application_jobs and execution_reservations tables and bump schema_version to 0.2.0."""
    ApplicationJobModel.__table__.create(bind=conn, checkfirst=True)  # type: ignore[arg-type]
    ExecutionReservationModel.__table__.create(bind=conn, checkfirst=True)  # type: ignore[arg-type]
    conn.execute(  # type: ignore[attr-defined]
        text("UPDATE schema_meta SET value = :ver WHERE key = 'schema_version'"),
        {"ver": SUPPORTED_SCHEMA_VERSION},
    )


def init_database(engine: Engine) -> str:
    """Idempotently initialize tables, migrate 0.1.0 -> 0.2.0, and verify schema_version."""
    with engine.begin() as conn:
        has_meta = inspect(conn).has_table("schema_meta")
        if not has_meta:
            Base.metadata.create_all(conn)
            conn.execute(
                text("INSERT INTO schema_meta (key, value) VALUES ('schema_version', :ver)"),
                {"ver": SUPPORTED_SCHEMA_VERSION},
            )
            return SUPPORTED_SCHEMA_VERSION

        existing = conn.execute(
            text("SELECT value FROM schema_meta WHERE key = 'schema_version'")
        ).scalar_one_or_none()

        if existing is None:
            Base.metadata.create_all(conn, checkfirst=True)
            conn.execute(
                text("INSERT INTO schema_meta (key, value) VALUES ('schema_version', :ver)"),
                {"ver": SUPPORTED_SCHEMA_VERSION},
            )
            return SUPPORTED_SCHEMA_VERSION

        if existing == SUPPORTED_SCHEMA_VERSION:
            Base.metadata.create_all(conn, checkfirst=True)
            return SUPPORTED_SCHEMA_VERSION

        if existing == PREVIOUS_SCHEMA_VERSION:
            _apply_010_to_020_migration(conn)
            return SUPPORTED_SCHEMA_VERSION

        raise SchemaVersionError(
            f"Incompatible database schema_version {existing!r}; expected {SUPPORTED_SCHEMA_VERSION!r}."
        )


def create_session_factory(engine: Engine) -> sessionmaker[Session]:
    """Create a SQLAlchemy 2.x sessionmaker."""
    return sessionmaker(bind=engine, expire_on_commit=False, future=True)


@contextmanager
def session_scope(factory: sessionmaker[Session]) -> Iterator[Session]:
    """Provide a transactional database session scope."""
    session = factory()
    try:
        yield session
        session.commit()
    except Exception:
        session.rollback()
        raise
    finally:
        session.close()
