"""SQLAlchemy 2.x ORM models for MANORAX durable persistence (P-EXP-011)."""

from __future__ import annotations

from sqlalchemy import (
    Boolean,
    CheckConstraint,
    ForeignKey,
    Index,
    Integer,
    String,
    Text,
    UniqueConstraint,
    text,
)
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column


class Base(DeclarativeBase):
    """Declarative base for MANORAX SQLite models."""


class SchemaMetaModel(Base):
    __tablename__ = "schema_meta"

    key: Mapped[str] = mapped_column(String(64), primary_key=True)
    value: Mapped[str] = mapped_column(String(128), nullable=False)


class WorkflowModel(Base):
    __tablename__ = "workflows"

    workflow_id: Mapped[str] = mapped_column(String(64), primary_key=True)
    name: Mapped[str] = mapped_column(String(128), nullable=False)
    active_revision_id: Mapped[str | None] = mapped_column(
        String(96),
        ForeignKey("workflow_revisions.revision_id", use_alter=True, name="fk_workflows_active_rev"),
        nullable=True,
    )
    created_at: Mapped[str] = mapped_column(String(64), nullable=False)


class WorkflowRevisionModel(Base):
    __tablename__ = "workflow_revisions"
    __table_args__ = (
        UniqueConstraint("workflow_id", "version", name="uq_workflow_version"),
        Index("ix_revisions_workflow_id", "workflow_id"),
    )

    revision_id: Mapped[str] = mapped_column(String(96), primary_key=True)
    workflow_id: Mapped[str] = mapped_column(
        String(64),
        ForeignKey("workflows.workflow_id", ondelete="RESTRICT"),
        nullable=False,
    )
    version: Mapped[int] = mapped_column(Integer, nullable=False)
    workflow_hash: Mapped[str] = mapped_column(String(64), nullable=False)
    parent_revision_id: Mapped[str | None] = mapped_column(
        String(96),
        ForeignKey("workflow_revisions.revision_id", ondelete="RESTRICT"),
        nullable=True,
    )
    repair_proposal_id: Mapped[str | None] = mapped_column(String(64), nullable=True)
    lifecycle_status: Mapped[str] = mapped_column(String(32), nullable=False)
    workflow_json: Mapped[str] = mapped_column(Text, nullable=False)
    created_at: Mapped[str] = mapped_column(String(64), nullable=False)


class ExecutionRunModel(Base):
    __tablename__ = "execution_runs"
    __table_args__ = (Index("ix_runs_workflow_rev", "workflow_id", "revision_id"),)

    run_id: Mapped[str] = mapped_column(String(64), primary_key=True)
    workflow_id: Mapped[str] = mapped_column(
        String(64),
        ForeignKey("workflows.workflow_id", ondelete="RESTRICT"),
        nullable=False,
    )
    revision_id: Mapped[str] = mapped_column(
        String(96),
        ForeignKey("workflow_revisions.revision_id", ondelete="RESTRICT"),
        nullable=False,
    )
    workflow_hash: Mapped[str] = mapped_column(String(64), nullable=False)
    policy_id: Mapped[str] = mapped_column(String(64), nullable=False)
    policy_hash: Mapped[str] = mapped_column(String(64), nullable=False)
    status: Mapped[str] = mapped_column(String(32), nullable=False)
    failed_step_id: Mapped[str | None] = mapped_column(String(32), nullable=True)
    failure_code: Mapped[str | None] = mapped_column(String(64), nullable=True)
    repair_proposal_id: Mapped[str | None] = mapped_column(String(64), nullable=True)
    approval_id: Mapped[str | None] = mapped_column(String(64), nullable=True)
    run_dir: Mapped[str] = mapped_column(String(512), nullable=False)
    run_result_json: Mapped[str] = mapped_column(Text, nullable=False)
    created_at: Mapped[str] = mapped_column(String(64), nullable=False)


class StepResultModel(Base):
    __tablename__ = "step_results"
    __table_args__ = (Index("ix_steps_run_id", "run_id"),)

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    run_id: Mapped[str] = mapped_column(
        String(64),
        ForeignKey("execution_runs.run_id", ondelete="RESTRICT"),
        nullable=False,
    )
    step_id: Mapped[str] = mapped_column(String(32), nullable=False)
    action: Mapped[str] = mapped_column(String(32), nullable=False)
    locator: Mapped[str | None] = mapped_column(String(64), nullable=True)
    status: Mapped[str] = mapped_column(String(32), nullable=False)
    dispatch_state: Mapped[str] = mapped_column(String(32), nullable=False)
    failure_code: Mapped[str | None] = mapped_column(String(64), nullable=True)
    step_json: Mapped[str] = mapped_column(Text, nullable=False)


class ArtifactModel(Base):
    __tablename__ = "artifacts"
    __table_args__ = (
        UniqueConstraint("run_id", "artifact_id", name="uq_run_artifact"),
        Index("ix_artifacts_run_id", "run_id"),
    )

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    run_id: Mapped[str] = mapped_column(
        String(64),
        ForeignKey("execution_runs.run_id", ondelete="RESTRICT"),
        nullable=False,
    )
    artifact_id: Mapped[str] = mapped_column(String(64), nullable=False)
    relative_path: Mapped[str] = mapped_column(String(128), nullable=False)
    run_dir: Mapped[str] = mapped_column(String(512), nullable=False)
    size_bytes: Mapped[int] = mapped_column(Integer, nullable=False)
    sha256: Mapped[str] = mapped_column(String(64), nullable=False)
    created_at: Mapped[str] = mapped_column(String(64), nullable=False)


class RepairProposalModel(Base):
    __tablename__ = "repair_proposals"
    __table_args__ = (Index("ix_proposals_run_id", "failed_run_id"),)

    proposal_id: Mapped[str] = mapped_column(String(64), primary_key=True)
    failed_run_id: Mapped[str] = mapped_column(
        String(64),
        ForeignKey("execution_runs.run_id", ondelete="RESTRICT"),
        nullable=False,
    )
    workflow_id: Mapped[str] = mapped_column(
        String(64),
        ForeignKey("workflows.workflow_id", ondelete="RESTRICT"),
        nullable=False,
    )
    original_revision_id: Mapped[str] = mapped_column(
        String(96),
        ForeignKey("workflow_revisions.revision_id", ondelete="RESTRICT"),
        nullable=False,
    )
    candidate_revision_id: Mapped[str] = mapped_column(
        String(96),
        ForeignKey("workflow_revisions.revision_id", ondelete="RESTRICT"),
        nullable=False,
    )
    original_workflow_hash: Mapped[str] = mapped_column(String(64), nullable=False)
    candidate_workflow_hash: Mapped[str] = mapped_column(String(64), nullable=False)
    policy_id: Mapped[str] = mapped_column(String(64), nullable=False)
    policy_hash: Mapped[str] = mapped_column(String(64), nullable=False)
    original_locator: Mapped[str] = mapped_column(String(64), nullable=False)
    proposed_locator: Mapped[str] = mapped_column(String(64), nullable=False)
    score: Mapped[int] = mapped_column(Integer, nullable=False)
    proposal_hash: Mapped[str] = mapped_column(String(64), nullable=False)
    lifecycle_status: Mapped[str] = mapped_column(String(32), nullable=False)
    proposal_json: Mapped[str] = mapped_column(Text, nullable=False)
    created_at: Mapped[str] = mapped_column(String(64), nullable=False)
    expires_at: Mapped[str] = mapped_column(String(64), nullable=False)


class ApprovalModel(Base):
    __tablename__ = "approvals"
    __table_args__ = (Index("ix_approvals_proposal_id", "proposal_id"),)

    approval_id: Mapped[str] = mapped_column(String(64), primary_key=True)
    proposal_id: Mapped[str] = mapped_column(
        String(64),
        ForeignKey("repair_proposals.proposal_id", ondelete="RESTRICT"),
        nullable=False,
    )
    proposal_hash: Mapped[str] = mapped_column(String(64), nullable=False)
    failed_run_id: Mapped[str] = mapped_column(String(64), nullable=False)
    original_workflow_hash: Mapped[str] = mapped_column(String(64), nullable=False)
    candidate_workflow_hash: Mapped[str] = mapped_column(String(64), nullable=False)
    policy_hash: Mapped[str] = mapped_column(String(64), nullable=False)
    intended_origin: Mapped[str] = mapped_column(String(128), nullable=False)
    proposed_locator: Mapped[str] = mapped_column(String(64), nullable=False)
    decision: Mapped[str] = mapped_column(String(16), nullable=False)
    nonce_digest: Mapped[str] = mapped_column(String(64), nullable=False)
    consumed: Mapped[bool] = mapped_column(Boolean, nullable=False, default=False)
    consumed_at: Mapped[str | None] = mapped_column(String(64), nullable=True)
    decided_at: Mapped[str] = mapped_column(String(64), nullable=False)
    expires_at: Mapped[str] = mapped_column(String(64), nullable=False)


class VerificationResultModel(Base):
    __tablename__ = "verification_results"
    __table_args__ = (Index("ix_verifications_run_id", "run_id"),)

    verification_id: Mapped[str] = mapped_column(String(64), primary_key=True)
    run_id: Mapped[str] = mapped_column(
        String(64),
        ForeignKey("execution_runs.run_id", ondelete="RESTRICT"),
        nullable=False,
    )
    workflow_id: Mapped[str] = mapped_column(
        String(64),
        ForeignKey("workflows.workflow_id", ondelete="RESTRICT"),
        nullable=False,
    )
    revision_id: Mapped[str] = mapped_column(
        String(96),
        ForeignKey("workflow_revisions.revision_id", ondelete="RESTRICT"),
        nullable=False,
    )
    workflow_hash: Mapped[str] = mapped_column(String(64), nullable=False)
    policy_id: Mapped[str] = mapped_column(String(64), nullable=False)
    policy_hash: Mapped[str] = mapped_column(String(64), nullable=False)
    outcome_spec_id: Mapped[str] = mapped_column(String(64), nullable=False)
    outcome_spec_version: Mapped[str] = mapped_column(String(32), nullable=False)
    outcome_spec_hash: Mapped[str] = mapped_column(String(64), nullable=False)
    artifact_id: Mapped[str | None] = mapped_column(String(64), nullable=True)
    artifact_sha256: Mapped[str | None] = mapped_column(String(64), nullable=True)
    status: Mapped[str] = mapped_column(String(32), nullable=False)
    failure_code: Mapped[str | None] = mapped_column(String(64), nullable=True)
    repair_proposal_id: Mapped[str | None] = mapped_column(String(64), nullable=True)
    approval_id: Mapped[str | None] = mapped_column(String(64), nullable=True)
    promotion_eligible: Mapped[bool] = mapped_column(Boolean, nullable=False, default=False)
    verification_json: Mapped[str] = mapped_column(Text, nullable=False)
    verified_at: Mapped[str] = mapped_column(String(64), nullable=False)


class AuditEventModel(Base):
    __tablename__ = "audit_events"
    __table_args__ = (Index("ix_audit_workflow_id", "workflow_id"),)

    event_id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    event_type: Mapped[str] = mapped_column(String(64), nullable=False)
    workflow_id: Mapped[str | None] = mapped_column(String(64), nullable=True)
    revision_id: Mapped[str | None] = mapped_column(String(96), nullable=True)
    run_id: Mapped[str | None] = mapped_column(String(64), nullable=True)
    proposal_id: Mapped[str | None] = mapped_column(String(64), nullable=True)
    approval_id: Mapped[str | None] = mapped_column(String(64), nullable=True)
    verification_id: Mapped[str | None] = mapped_column(String(64), nullable=True)
    detail_json: Mapped[str] = mapped_column(Text, nullable=False)
    created_at: Mapped[str] = mapped_column(String(64), nullable=False)


class ApplicationJobModel(Base):
    __tablename__ = "application_jobs"
    __table_args__ = (
        CheckConstraint(
            "status IN ('QUEUED','RUNNING','COMPLETED','FAILED','OUTCOME_UNKNOWN')",
            name="ck_application_jobs_status",
        ),
        Index("ix_jobs_status", "status"),
        Index("ix_jobs_workflow_rev", "workflow_id", "revision_id"),
    )

    job_id: Mapped[str] = mapped_column(String(64), primary_key=True)
    job_type: Mapped[str] = mapped_column(String(32), nullable=False)
    workflow_id: Mapped[str] = mapped_column(
        String(64),
        ForeignKey("workflows.workflow_id", ondelete="RESTRICT"),
        nullable=False,
    )
    revision_id: Mapped[str] = mapped_column(
        String(96),
        ForeignKey("workflow_revisions.revision_id", ondelete="RESTRICT"),
        nullable=False,
    )
    run_id: Mapped[str | None] = mapped_column(
        String(64),
        ForeignKey("execution_runs.run_id", ondelete="RESTRICT"),
        nullable=True,
    )
    proposal_id: Mapped[str | None] = mapped_column(
        String(64),
        ForeignKey("repair_proposals.proposal_id", ondelete="RESTRICT"),
        nullable=True,
    )
    status: Mapped[str] = mapped_column(String(32), nullable=False)
    error_code: Mapped[str | None] = mapped_column(String(64), nullable=True)
    created_at: Mapped[str] = mapped_column(String(64), nullable=False)
    updated_at: Mapped[str] = mapped_column(String(64), nullable=False)


class ExecutionReservationModel(Base):
    __tablename__ = "execution_reservations"
    __table_args__ = (
        CheckConstraint(
            "auth_mode IN ('V1_ORIGINAL','SINGLE_USE_APPROVAL','PROMOTED_OPTION_B')",
            name="ck_reservations_auth_mode",
        ),
        CheckConstraint(
            "status IN ('RESERVED','COMPLETED','ORPHANED','ORPHANED_LOCKED')",
            name="ck_reservations_status",
        ),
        Index(
            "uq_one_active_reservation_per_workflow",
            "workflow_id",
            unique=True,
            sqlite_where=text("status IN ('RESERVED','ORPHANED_LOCKED')"),
        ),
    )

    reservation_id: Mapped[str] = mapped_column(String(64), primary_key=True)
    workflow_id: Mapped[str] = mapped_column(
        String(64),
        ForeignKey("workflows.workflow_id", ondelete="RESTRICT"),
        nullable=False,
    )
    revision_id: Mapped[str] = mapped_column(
        String(96),
        ForeignKey("workflow_revisions.revision_id", ondelete="RESTRICT"),
        nullable=False,
    )
    job_id: Mapped[str] = mapped_column(
        String(64),
        ForeignKey("application_jobs.job_id", ondelete="RESTRICT"),
        nullable=False,
    )
    auth_mode: Mapped[str] = mapped_column(String(32), nullable=False)
    approval_id: Mapped[str | None] = mapped_column(
        String(64),
        ForeignKey("approvals.approval_id", ondelete="RESTRICT"),
        nullable=True,
    )
    auth_token_digest: Mapped[str | None] = mapped_column(String(64), nullable=True)
    consumed: Mapped[bool] = mapped_column(Boolean, nullable=False, default=False)
    worker_pid: Mapped[int | None] = mapped_column(Integer, nullable=True)
    status: Mapped[str] = mapped_column(String(32), nullable=False)
    created_at: Mapped[str] = mapped_column(String(64), nullable=False)
    expires_at: Mapped[str] = mapped_column(String(64), nullable=False)
