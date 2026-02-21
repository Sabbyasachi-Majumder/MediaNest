# src/duplicate_cleanup.py
"""Safe deletion of the entire duplicates folder"""

from pathlib import Path
import shutil


def safe_delete_duplicates_folder(root_folder: Path):
    """Asks for explicit confirmation before deleting duplicates/ folder"""
    dups_dir = root_folder / "duplicates"
    if not dups_dir.is_dir():
        print("No duplicates folder found.")
        return

    print("\n" + "!!! DANGER !!!" * 6)
    print(f"PERMANENTLY DELETING folder:\n  {dups_dir}")
    print("This action is irreversible.")
    print("Only proceed if most matches are STRONG.")
    print("!!! DANGER !!!" * 6)

    confirm_phrase = "DELETE DUPLICATES"
    user_input = input(f'\nType "{confirm_phrase}" to confirm: ').strip()

    if user_input == confirm_phrase:
        try:
            shutil.rmtree(dups_dir)
            print(f"\nSuccessfully deleted: {dups_dir}")
        except Exception as e:
            print(f"Delete failed: {e}")
    else:
        print("Delete cancelled.")
