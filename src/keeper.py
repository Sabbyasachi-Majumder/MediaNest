"""Decides which file should stay in original location"""

from pathlib import Path
from typing import List

from .config import COPY_REGEXES


def choose_keeper(files: List[Path]) -> Path:
    """
    Preference order:
    1. File without any copy marker in name
    2. Oldest file (creation time)
    """
    # Try to find "clean" name first
    for f in files:
        if not any(regex.search(f.stem.lower()) for regex in COPY_REGEXES):
            return f

    # Fallback: oldest file
    return min(files, key=lambda p: p.stat().st_ctime)
