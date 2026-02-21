#!/usr/bin/env python3
"""
Photo Mover – Segregator
Only responsibility: find and move duplicate/extra copies to duplicates/
Does NOT verify content, does NOT delete anything.
"""

from pathlib import Path
from typing import List, Tuple

from src.grouping import scan_and_group
from src.mover import collect_moves, perform_moves
from src.config import DUPLICATES_FOLDER_NAME


def print_preview(moves: List[Tuple[Path, Path]]):
    if not moves:
        print("\nNo duplicate groups found.")
        return

    print(f"\nWould move {len(moves)} extra files:")
    print("─" * 80)

    from collections import defaultdict
    by_target_parent = defaultdict(list)

    for src, dst in moves:
        by_target_parent[dst.parent].append(src)

    for target_parent, srcs in sorted(by_target_parent.items()):
        print(f"\n→ {target_parent.relative_to(target_parent.parent.parent)}")
        for i, src in enumerate(sorted(srcs), 1):
            rel_path = src.relative_to(src.parent.parent)
            print(f"  {i:3d}. {str(rel_path):60}")

    print("\n" + "─" * 80)
    print(f"Total files to move : {len(moves)}")
    print(
        f"Target folder       : {target_parent.parent / DUPLICATES_FOLDER_NAME}")


def main():
    print("\n" + "═" * 70)
    print(" Photo Mover  –  Segregator ".center(70))
    print(" Only moves extras to duplicates/ folder ".center(70))
    print("═" * 70 + "\n")

    folder_input = input("Folder path to scan: ").strip()
    if not folder_input:
        print("No path provided.")
        return

    root = Path(folder_input).expanduser().resolve()
    if not root.is_dir():
        print(f"Error: Not a directory → {root}")
        return

    print(f"\nScanning: {root}")
    print(f"  Recursive: {True}")
    print("─" * 70)

    print("Scanning & grouping... ", end="", flush=True)
    groups = scan_and_group(root)
    print("done.")

    moves = collect_moves(groups, root)

    if not moves:
        print("\nNo duplicates found → nothing to do.")
        return

    print_preview(moves)

    answer = input("\nMove extra copies now? [yes / no]: ").strip().lower()
    if answer not in ("yes", "y"):
        print("Operation cancelled. No files were moved.")
        return

    print("\nMoving files...\n")
    moved, errors = perform_moves(moves)

    print("\n" + "═" * 70)
    print("Segregation finished:")
    print(f"  • Moved successfully : {moved}")
    print(f"  • Errors             : {errors}")
    print(f"  • Duplicates folder  : {root / DUPLICATES_FOLDER_NAME}")
    print("Use 'verifier.py' to check & possibly clean up duplicates/")
    print("═" * 70)


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\nInterrupted by user.")
    except Exception as e:
        import traceback
        print("\nUnexpected error:")
        traceback.print_exc()
