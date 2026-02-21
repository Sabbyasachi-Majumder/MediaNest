# verifier.py
from pathlib import Path

from src.duplicate_verifier import verify_duplicates_folder
from src.duplicate_cleanup import safe_delete_duplicates_folder
# wait – we don't have it yet
from src.duplicate_verifier import print_verification_summary


def print_verification_summary(results: dict):
    """Simple summary table"""
    counts = {k: len(v) for k, v in results.items()}
    total = sum(counts.values())

    print("\n" + "═" * 80)
    print(" VERIFICATION SUMMARY ".center(80, "═"))
    print("═" * 80)
    print(f"Total files checked     : {total:5,d}")
    print(
        f"  Strong match           : {counts.get('strong', 0):5,d}   ← very safe")
    print(f"  Medium confidence      : {counts.get('medium', 0):5,d}")
    print(
        f"  Weak match             : {counts.get('weak', 0):5,d}     ← review needed")
    print(
        f"  No reasonable match    : {counts.get('no_match', 0):5,d}   ← HIGH RISK!")
    print("═" * 80)


def main():
    print("\n" + "═" * 70)
    print(" Photo Mover – Duplicates Verifier ".center(70))
    print("═" * 70 + "\n")

    folder = input(
        "Enter parent folder path (must contain 'duplicates'): ").strip()
    if not folder:
        return

    root = Path(folder).expanduser().resolve()
    if not root.is_dir():
        print(f"Not a directory: {root}")
        return

    while True:
        print("\nOptions:")
        print("  1   Fast verification (name + size)")
        print("  2   Strong verification (name + size + hash)")
        print("  d   Delete entire duplicates folder (DANGEROUS)")
        print("  q   Quit")
        choice = input("→ ").strip().lower()

        if choice == "1":
            result = verify_duplicates_folder(root, use_content_hash=False)
            print_verification_summary(result)

        elif choice == "2":
            print("(may take time on large files / videos)")
            result = verify_duplicates_folder(root, use_content_hash=True)
            print_verification_summary(result)

        elif choice == "d":
            safe_delete_duplicates_folder(root)

        elif choice in ("q", ""):
            print("Exiting verifier.")
            break

        else:
            print("Invalid choice.")


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\nInterrupted by user.")
    except Exception as e:
        import traceback
        print("\nUnexpected error:")
        traceback.print_exc()
