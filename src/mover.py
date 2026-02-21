"""Handles moving files to duplicates folder"""

from pathlib import Path
from typing import List, Tuple

from .config import get_duplicates_folder
from .keeper import choose_keeper


def collect_moves(groups: dict, root: Path) -> List[Tuple[Path, Path]]:
    """Build list of (source, target) pairs for files that should be moved"""
    moves = []

    duplicates_root = get_duplicates_folder(root)  # from config

    # NEW: Optional print for learning/debug
    if duplicates_root.exists():
        print(f"Using existing duplicates folder: {duplicates_root}")
    else:
        print(f"Will create new duplicates folder: {duplicates_root}")

    for norm_key, files in groups.items():
        if len(files) < 2:
            continue

        keeper = choose_keeper(files)
        extras = [f for f in files if f != keeper]

        for extra in extras:
            relative = extra.relative_to(root)
            destination = duplicates_root / relative
            moves.append((extra, destination))

    return moves


def perform_moves(moves: List[Tuple[Path, Path]]) -> tuple[int, int]:
    """Actually move files – returns (moved_count, error_count)"""
    moved = 0
    errors = 0

    for src, dst in moves:
        try:
            dst.parent.mkdir(parents=True, exist_ok=True)
            src.rename(dst)           # atomic move on same filesystem
            print(f"MOVED  {src.name:60} → {dst.name}")
            moved += 1
        except Exception as e:
            print(f"ERROR  {src.name} → {e}")
            errors += 1

    return moved, errors
