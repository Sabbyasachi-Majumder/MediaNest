"""Logic for scanning folder and grouping similar files"""

from pathlib import Path
from collections import defaultdict
from typing import Dict, List

from .normalize import normalize_stem
# ← import DUPLICATES_FOLDER_NAME
from .config import RECURSIVE, DUPLICATES_FOLDER_NAME


def scan_and_group(root: Path) -> Dict[str, List[Path]]:
    """
    Returns: normalized_stem → list of matching file paths
    Only groups with 2+ files are kept

    NEW: Excludes any files under root/duplicates/ to prevent re-processing already moved files
    """
    groups = defaultdict(list)

    # Compute the duplicates directory path once (efficient)
    duplicates_dir = root / DUPLICATES_FOLDER_NAME

    pattern = "**/*" if RECURSIVE else "*"

    for path in root.glob(pattern):
        # NEW: Skip if path is inside duplicates_dir or its subfolders
        # Learning: path.is_relative_to() checks if path is descendant of duplicates_dir
        # Alternative: if duplicates_dir in path.parents (same effect)
        if path.is_relative_to(duplicates_dir):
            continue  # Skip this file/path

        if not path.is_file():
            continue

        norm = normalize_stem(path)

        # Skip very short / generic names (reduce false positives)
        if len(norm) < 6:
            continue

        groups[norm].append(path)

    # Filter to groups that actually have duplicates
    return {k: sorted(v) for k, v in groups.items() if len(v) >= 2}
