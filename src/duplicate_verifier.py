# src/duplicate_verifier.py
"""Main verification orchestration - used by verifier.py"""

from pathlib import Path
from typing import Dict, List, Tuple, Optional

from .duplicate_matcher import find_potential_original
from .config import DUPLICATES_FOLDER_NAME


def verify_duplicates_folder(
    root_folder: Path,
    use_content_hash: bool = False,
    max_preview: int = 20
) -> Dict[str, List[Tuple[Path, Optional[Path], str]]]:
    """
    Scans all files in duplicates/ and tries to match them with originals.
    Returns categorized results: strong / medium / weak / no_match
    """
    dups_dir = root_folder / DUPLICATES_FOLDER_NAME
    if not dups_dir.is_dir():
        print(f"→ Duplicates folder not found: {dups_dir}")
        return {}

    dup_files = [p for p in dups_dir.rglob("*") if p.is_file()]
    if not dup_files:
        print("→ Duplicates folder is empty.")
        return {}

    print(f"\nVerifying {len(dup_files)} files in {dups_dir}")
    print(f"  Search root: {root_folder}")
    print(f"  Using hash : {'YES' if use_content_hash else 'NO'}")
    print("─" * 90)

    results: Dict[str, List[Tuple[Path, Optional[Path], str]]] = {
        "strong": [], "medium": [], "weak": [], "no_match": []
    }

    for i, dup_file in enumerate(dup_files, 1):
        orig, reason = find_potential_original(
            dup_file, root_folder, use_content_hash)

        if "strong" in reason or "exact_path" in reason or "hash" in reason:
            category = "strong"
        elif "medium" in reason:
            category = "medium"
        elif orig is not None:
            category = "weak"
        else:
            category = "no_match"

        results[category].append((dup_file, orig, reason))

        # Show preview
        if i <= max_preview:
            orig_str = str(orig.relative_to(root_folder)) if orig else "—"
            print(
                f"  {i:4d} | {category.upper():8} | {dup_file.name:50} → {orig_str:60} ({reason})")

    if len(dup_files) > max_preview:
        print(f"  ... and {len(dup_files) - max_preview} more")

    print("─" * 90)
    return results


def print_verification_summary(results: Dict[str, List[Tuple[Path, Optional[Path], str]]]):
    """
    Prints a clear summary table of verification results
    """
    counts = {k: len(v) for k, v in results.items()}
    total = sum(counts.values())

    print("\n" + "═" * 80)
    print(" VERIFICATION SUMMARY ".center(80, "═"))
    print("═" * 80)
    print(f"Total files checked      : {total:5,d}")
    print(
        f"  Strong match            : {counts.get('strong', 0):5,d}   ← very safe to delete")
    print(
        f"  Medium confidence       : {counts.get('medium', 0):5,d}   ← likely safe")
    print(
        f"  Weak match              : {counts.get('weak', 0):5,d}     ← manual review recommended")
    print(
        f"  No reasonable match     : {counts.get('no_match', 0):5,d}   ← HIGH RISK!")
    print("═" * 80)
