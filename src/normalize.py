"""Normalization logic – turning filenames into group keys"""

from pathlib import Path
from typing import List
from .config import COPY_REGEXES


def normalize_stem(path: Path) -> str:
    """
    Remove typical duplicate/copy markers from filename stem
    → used as group key
    """
    stem = path.stem.strip()

    for regex in COPY_REGEXES:
        stem = regex.sub('', stem).rstrip(' ._-\u200b')

    return stem.lower()
