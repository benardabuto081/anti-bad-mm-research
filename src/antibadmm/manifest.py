"""Provenance records for weight files."""

import hashlib
from pathlib import Path
from typing import Any

from safetensors import safe_open


def sha256_file(path: Path) -> str:
    """SHA-256 of a file, read in blocks so large weights do not fill RAM."""
    digest = hashlib.sha256()
    with open(path, "rb") as handle:
        while block := handle.read(1 << 22):
            digest.update(block)
    return digest.hexdigest()


def hub_commit(path: Path) -> str | None:
    """Source commit that huggingface_hub recorded for a file downloaded with local_dir."""
    record = path.parent / ".cache" / "huggingface" / "download" / f"{path.name}.metadata"
    return record.read_text(encoding="utf-8").splitlines()[0] if record.exists() else None


def describe_weights(path: Path) -> dict[str, Any]:
    """Size, hash, source commit and tensor layout of one .safetensors file."""
    with safe_open(path, framework="np") as handle:
        tensors = {
            key: {
                "shape": list(handle.get_slice(key).get_shape()),
                "dtype": str(handle.get_slice(key).get_dtype()),
            }
            for key in sorted(handle.keys())
        }
    return {
        "file": path.name,
        "bytes": path.stat().st_size,
        "sha256": sha256_file(path),
        "source_commit": hub_commit(path),
        "tensors": tensors,
    }
