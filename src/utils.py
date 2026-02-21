# src/utils.py   (create this file if you want clean separation)

from pathlib import Path


def sizes_are_similar(path1: Path, path2: Path) -> bool:
    """
    Check if two files have 'similar enough' sizes
    Returns True if they are close enough to be considered duplicates
    """
    from .config import (
        SIZE_RELATIVE_TOLERANCE,
        MIN_ABSOLUTE_TOLERANCE_BYTES,
        MAX_ABSOLUTE_DIFFERENCE_BYTES,
        REQUIRE_SAME_EXTENSION
    )

    if REQUIRE_SAME_EXTENSION and path1.suffix.lower() != path2.suffix.lower():
        return False

    try:
        size1 = path1.stat().st_size
        size2 = path2.stat().st_size
    except Exception:
        return False

    if size1 == 0 or size2 == 0:
        return False

    # Calculate relative difference
    avg_size = (size1 + size2) / 2
    diff = abs(size1 - size2)
    relative_diff = diff / avg_size if avg_size > 0 else 1.0

    # Check tolerances
    if diff <= MIN_ABSOLUTE_TOLERANCE_BYTES:
        return True

    if diff > MAX_ABSOLUTE_DIFFERENCE_BYTES:
        return False

    return relative_diff <= SIZE_RELATIVE_TOLERANCE


def compute_sha256(path: Path, block_size: int = 65536) -> str:
    """
    Compute SHA256 hash of a file's content.
    Used for strong duplicate verification.
    """
    import hashlib

    sha256 = hashlib.sha256()
    try:
        with path.open("rb") as f:
            for block in iter(lambda: f.read(block_size), b""):
                sha256.update(block)
        return sha256.hexdigest()
    except Exception as e:
        print(f"  Cannot compute hash for {path.name}: {e}")
        return ""
