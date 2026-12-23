"""COR-003-04 secure artifact validation and same-handle bounded reader service."""

from __future__ import annotations

import hashlib
import os
import re
import stat
from dataclasses import dataclass
from pathlib import Path

from manorax.api.schemas.artifacts import ArtifactListResponse, ArtifactMetadataItem
from manorax.api.services.orchestrator import RunNotFoundError
from manorax.store import ManoraxStore
from manorax.verifier import MAX_ARTIFACT_BYTES, WINDOWS_RESERVED_NAMES

SAFE_DISPLAY_FILENAME_RE = re.compile(r"^[a-zA-Z0-9._-]{1,64}\.csv$")


class ArtifactNotFoundError(LookupError):
    """Raised when a requested artifact does not exist for the run."""


class ArtifactSecurityError(PermissionError):
    """Raised when artifact path, containment, handle, size, or SHA-256 validation fails."""


@dataclass(frozen=True)
class ValidatedArtifact:
    """Immutable validated artifact bytes read from a single verified OS file handle."""

    artifact_id: str
    filename: str
    content_type: str
    size_bytes: int
    sha256: str
    content: bytes


def _has_reparse_or_symlink(path: Path) -> bool:
    try:
        st = os.lstat(path)
    except FileNotFoundError as exc:
        raise ArtifactNotFoundError("Artifact file or directory does not exist.") from exc
    except OSError:
        return True
    if stat.S_ISLNK(st.st_mode) or path.is_symlink():
        return True
    attrs = getattr(st, "st_file_attributes", 0)
    if attrs & getattr(stat, "FILE_ATTRIBUTE_REPARSE_POINT", 0x400):
        return True
    return False


def _validate_component_chain(root_dir: Path, run_dir: Path, relative_path: str) -> Path:
    if not relative_path or len(relative_path) > 128:
        raise ArtifactSecurityError("Empty or overlong artifact path.")
    if os.path.isabs(relative_path) or "/" in relative_path or "\\" in relative_path or ":" in relative_path:
        raise ArtifactSecurityError("Unsafe or non-flat artifact path.")
    if relative_path in {".", ".."} or ".." in relative_path:
        raise ArtifactSecurityError("Path traversal rejected.")
    stem = Path(relative_path).stem.upper()
    if stem in WINDOWS_RESERVED_NAMES:
        raise ArtifactSecurityError("Windows reserved device name rejected.")
    if not SAFE_DISPLAY_FILENAME_RE.match(relative_path):
        raise ArtifactSecurityError("Unauthorized artifact filename.")

    resolved_root = root_dir.resolve()
    resolved_run_dir = run_dir.resolve()
    if not resolved_run_dir.is_relative_to(resolved_root):
        raise ArtifactSecurityError("Run directory is outside trusted artifact root.")

    if _has_reparse_or_symlink(resolved_root) or _has_reparse_or_symlink(resolved_run_dir):
        raise ArtifactSecurityError("Symlink or reparse point rejected in directory chain.")

    candidate = resolved_run_dir / relative_path
    if _has_reparse_or_symlink(candidate):
        raise ArtifactSecurityError("Symlink or reparse point artifact rejected.")

    resolved_candidate = candidate.resolve()
    if resolved_candidate.parent != resolved_run_dir:
        raise ArtifactSecurityError("Artifact escaped trusted run directory.")
    return resolved_candidate


def read_validated_artifact_bytes(
    *,
    root_dir: Path,
    run_dir: Path,
    relative_path: str,
    expected_size_bytes: int,
    expected_sha256: str,
    artifact_id: str = "report",
) -> ValidatedArtifact:
    """Validate path containment, open a single file handle, fstat, read bounded bytes, and verify SHA-256."""
    if expected_size_bytes < 0 or expected_size_bytes > MAX_ARTIFACT_BYTES:
        raise ArtifactSecurityError("Recorded artifact size exceeds supported bounds.")

    safe_path = _validate_component_chain(root_dir, run_dir, relative_path)
    flags = os.O_RDONLY | getattr(os, "O_BINARY", 0) | getattr(os, "O_NOFOLLOW", 0)
    try:
        fd = os.open(safe_path, flags)
    except OSError as exc:
        raise ArtifactNotFoundError("Artifact file could not be opened.") from exc

    try:
        with os.fdopen(fd, "rb") as fh:
            st = os.fstat(fh.fileno())
            if not stat.S_ISREG(st.st_mode):
                raise ArtifactSecurityError("Non-regular artifact file rejected.")
            if st.st_size > MAX_ARTIFACT_BYTES:
                raise ArtifactSecurityError("Artifact exceeds maximum supported size.")
            raw_bytes = fh.read(MAX_ARTIFACT_BYTES + 1)
    except (ArtifactSecurityError, ArtifactNotFoundError):
        raise
    except OSError as exc:
        raise ArtifactSecurityError("Artifact read failed.") from exc

    if len(raw_bytes) > MAX_ARTIFACT_BYTES:
        raise ArtifactSecurityError("Artifact exceeds maximum supported size.")
    if len(raw_bytes) != expected_size_bytes:
        raise ArtifactSecurityError("Artifact size does not match recorded size.")
    actual_sha = hashlib.sha256(raw_bytes).hexdigest()
    if actual_sha != expected_sha256:
        raise ArtifactSecurityError("Artifact SHA-256 integrity mismatch.")

    return ValidatedArtifact(
        artifact_id=artifact_id,
        filename=relative_path,
        content_type="text/csv; charset=utf-8",
        size_bytes=len(raw_bytes),
        sha256=actual_sha,
        content=raw_bytes,
    )


class ArtifactService:
    """Trusted artifact metadata and COR-003-04 validated download service."""

    def __init__(self, store: ManoraxStore, artifacts_dir: Path) -> None:
        self._store = store
        self._artifacts_dir = artifacts_dir

    def list_artifacts(self, run_id: str) -> ArtifactListResponse:
        run_row = self._store.get_run_record(run_id)
        if run_row is None:
            raise RunNotFoundError(f"Run {run_id} not found.")
        reg = self._store.run_registry.get(run_id)
        if reg is None:
            raise RunNotFoundError(f"Run {run_id} not found.")
        run_result, _ = reg
        items = [
            ArtifactMetadataItem(
                artifact_id=art.artifact_id,
                run_id=run_id,
                display_filename=art.relative_path,
                content_type="text/csv; charset=utf-8",
                size_bytes=art.size_bytes,
                sha256=art.sha256,
                created_at=run_row.created_at,
            )
            for art in run_result.artifacts
        ]
        return ArtifactListResponse(items=items, total=len(items))

    def load_artifact_for_download(self, run_id: str, artifact_id: str) -> ValidatedArtifact:
        reg = self._store.run_registry.get(run_id)
        if reg is None:
            raise RunNotFoundError(f"Run {run_id} not found.")
        run_result, run_dir = reg
        matching = [art for art in run_result.artifacts if art.artifact_id == artifact_id]
        if not matching:
            raise ArtifactNotFoundError(f"Artifact {artifact_id} not found for run {run_id}.")
        art = matching[0]
        return read_validated_artifact_bytes(
            root_dir=self._artifacts_dir,
            run_dir=run_dir,
            relative_path=art.relative_path,
            expected_size_bytes=art.size_bytes,
            expected_sha256=art.sha256,
            artifact_id=art.artifact_id,
        )
