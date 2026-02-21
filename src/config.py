from pathlib import Path
import re
from typing import List, Pattern

RECURSIVE = True
DUPLICATES_FOLDER_NAME = "duplicates"

COPY_PATTERNS: List[str] = [
    r'\s*\(\d+\)\s*$',
    r'\s*copy\s*\d*\s*$',
    r'\s*copy\s+of\s+',
    r'-\s*copy\s*$',
    r'\s*\[\d+\]\s*$',
    r'\s*duplicate\s*$',
    r'\s*edited\s*$',
]

COPY_REGEXES: List[Pattern] = [re.compile(
    p, re.IGNORECASE) for p in COPY_PATTERNS]

# Size similarity settings
SIZE_RELATIVE_TOLERANCE = 0.05          # 5%
MIN_ABSOLUTE_TOLERANCE_BYTES = 100 * 1024
MAX_ABSOLUTE_DIFFERENCE_BYTES = 10 * 1024 * 1024
REQUIRE_SAME_EXTENSION = True


def get_duplicates_folder(root: Path) -> Path:
    return root / DUPLICATES_FOLDER_NAME
