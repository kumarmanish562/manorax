"""Platform and COR-003-04 security tests for read_validated_artifact_bytes."""

from __future__ import annotations

import hashlib
import os
from pathlib import Path

import pytest

from manorax.api.services.artifact_service import (
    ArtifactNotFoundError,
    ArtifactSecurityError,
    read_validated_artifact_bytes,
)
from manorax.verifier import MAX_ARTIFACT_BYTES


def test_valid_artifact_read_returns_exact_verified_bytes(tmp_path: Path) -> None:
    root = tmp_path / "artifacts"
    run_dir = root / "run-1"
    run_dir.mkdir(parents=True)
    data = b"report_id,period,category,region,amount\nRPT-001,2026-11,sales,North,12500\n"
    (run_dir / "sales-2026-11.csv").write_bytes(data)
    sha = hashlib.sha256(data).hexdigest()

    art = read_validated_artifact_bytes(
        root_dir=root,
        run_dir=run_dir,
        relative_path="sales-2026-11.csv",
        expected_size_bytes=len(data),
        expected_sha256=sha,
    )
    assert art.content == data
    assert art.size_bytes == len(data)
    assert art.sha256 == sha
    assert art.filename == "sales-2026-11.csv"


@pytest.mark.parametrize(
    "bad_path",
    [
        "../sales-2026-11.csv",
        "..\\sales-2026-11.csv",
        "sub/sales-2026-11.csv",
        "C:\\temp\\sales-2026-11.csv",
        "\\\\server\\share\\sales-2026-11.csv",
        "sales-2026-11.csv:stream",
        "CON.csv",
        "NUL.csv",
        "report.txt",
        "",
    ],
)
def test_unsafe_artifact_paths_rejected(tmp_path: Path, bad_path: str) -> None:
    root = tmp_path / "artifacts"
    run_dir = root / "run-1"
    run_dir.mkdir(parents=True)
    with pytest.raises(ArtifactSecurityError):
        read_validated_artifact_bytes(
            root_dir=root,
            run_dir=run_dir,
            relative_path=bad_path,
            expected_size_bytes=10,
            expected_sha256="0" * 64,
        )


def test_outside_root_directory_missing_oversized_and_tampered_rejected(tmp_path: Path) -> None:
    root = tmp_path / "artifacts"
    root.mkdir()
    outside = tmp_path / "outside"
    outside.mkdir()
    data = b"a,b\n1,2\n"
    (outside / "sales-2026-11.csv").write_bytes(data)

    # Escape root_dir
    with pytest.raises(ArtifactSecurityError):
        read_validated_artifact_bytes(
            root_dir=root,
            run_dir=outside,
            relative_path="sales-2026-11.csv",
            expected_size_bytes=len(data),
            expected_sha256=hashlib.sha256(data).hexdigest(),
        )

    run_dir = root / "run-2"
    run_dir.mkdir()

    # Directory masquerading as CSV
    (run_dir / "dir.csv").mkdir()
    with pytest.raises((ArtifactSecurityError, ArtifactNotFoundError)):
        read_validated_artifact_bytes(
            root_dir=root,
            run_dir=run_dir,
            relative_path="dir.csv",
            expected_size_bytes=0,
            expected_sha256=hashlib.sha256(b"").hexdigest(),
        )

    # Missing file
    with pytest.raises(ArtifactNotFoundError):
        read_validated_artifact_bytes(
            root_dir=root,
            run_dir=run_dir,
            relative_path="missing.csv",
            expected_size_bytes=10,
            expected_sha256="0" * 64,
        )

    # Size mismatch & SHA-256 mismatch
    (run_dir / "sales-2026-11.csv").write_bytes(data)
    with pytest.raises(ArtifactSecurityError):
        read_validated_artifact_bytes(
            root_dir=root,
            run_dir=run_dir,
            relative_path="sales-2026-11.csv",
            expected_size_bytes=len(data) + 1,
            expected_sha256=hashlib.sha256(data).hexdigest(),
        )
    with pytest.raises(ArtifactSecurityError):
        read_validated_artifact_bytes(
            root_dir=root,
            run_dir=run_dir,
            relative_path="sales-2026-11.csv",
            expected_size_bytes=len(data),
            expected_sha256="f" * 64,
        )

    # Oversized artifact rejected
    with pytest.raises(ArtifactSecurityError):
        read_validated_artifact_bytes(
            root_dir=root,
            run_dir=run_dir,
            relative_path="sales-2026-11.csv",
            expected_size_bytes=MAX_ARTIFACT_BYTES + 1,
            expected_sha256="0" * 64,
        )


def test_symlink_and_reparse_point_rejected_when_supported(tmp_path: Path) -> None:
    root = tmp_path / "artifacts"
    run_dir = root / "run-sym"
    run_dir.mkdir(parents=True)
    target = tmp_path / "secret.csv"
    target.write_bytes(b"secret")
    link = run_dir / "sales-2026-11.csv"
    try:
        os.symlink(target, link)
    except OSError:
        pytest.skip("Unprivileged symlink creation is restricted on this Windows host (NTV-064).")

    with pytest.raises(ArtifactSecurityError):
        read_validated_artifact_bytes(
            root_dir=root,
            run_dir=run_dir,
            relative_path="sales-2026-11.csv",
            expected_size_bytes=6,
            expected_sha256=hashlib.sha256(b"secret").hexdigest(),
        )
