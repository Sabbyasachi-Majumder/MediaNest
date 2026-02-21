# src/duplicate_matcher.py
"""Logic to find if a file in duplicates/ has a reasonable original in the parent tree"""

from pathlib import Path
from typing import Tuple, Optional

from .normalize import normalize_stem
from .utils import sizes_are_similar, compute_sha256
from .config import RECURSIVE, DUPLICATES_FOLDER_NAME


def find_potential_original(
    dup_file: Path,
    search_root: Path,
    use_hash: bool = False
) -> Tuple[Optional[Path], str]:
    """
    Returns (candidate_original, match_reason)
    Possible reasons:
    - exact_path_strong_hash
    - exact_path_exact_size
    - exact_path_name_only
    - strong_size / strong_hash
    - medium_size
    - weak
    - no_match
    """
    # 1. Strongest match: same relative path still exists in root
    try:
        # Remove 'duplicates/' prefix
        parts = dup_file.parts
        idx = parts.index(DUPLICATES_FOLDER_NAME)
        relative = Path(*parts[idx + 1:])
        candidate = search_root / relative

        if candidate.is_file():
            if use_hash and compute_sha256(dup_file) == compute_sha256(candidate):
                return candidate, "exact_path_strong_hash"
            if candidate.stat().st_size == dup_file.stat().st_size:
                return candidate, "exact_path_exact_size"
            return candidate, "exact_path_name_only"
    except (ValueError, OSError):
        pass

    # 2. Name-based + size similarity fallback
    norm_dup = normalize_stem(dup_file)
    size_dup = dup_file.stat().st_size

    best_match = None
    best_score = 0
    best_reason = "no_match"

    pattern = "**/*" if RECURSIVE else "*"

    for cand in search_root.glob(pattern):
        if not cand.is_file():
            continue
        if cand.suffix.lower() != dup_file.suffix.lower():
            continue

        if normalize_stem(cand) != norm_dup:
            continue

        if not sizes_are_similar(dup_file, cand):
            continue

        score = 100 if cand.stat().st_size == size_dup else 70
        reason = "strong_size" if score == 100 else "medium_size"

        if use_hash and score >= 70:
            if compute_sha256(dup_file) == compute_sha256(cand):
                score = 100
                reason = "strong_hash"

        if score > best_score:
            best_score = score
            best_match = cand
            best_reason = reason

    return best_match, best_reason
