#!/usr/bin/env python3
"""Create a numbered life-areas file folder system.

Generates a tidy, numbered folder tree for organizing personal files by
area of life (Inbox, Personal, Finance, Health, Home, Work, Education,
Travel, Projects, Archive), each with ready-to-use subfolders.

Usage:
    python create_folders.py                     # create under ~/Documents
    python create_folders.py --root ~/MyFiles    # create somewhere else
    python create_folders.py --dry-run           # preview without creating

Uses only the Python standard library.
"""

import argparse
import sys
from pathlib import Path

# Top-level folders are numbered so they always sort in life-area order.
FOLDER_STRUCTURE: dict[str, list[str]] = {
    "00 Inbox": [],
    "01 Personal": [
        "IDs & Certificates",
        "Legal Documents",
        "Photos & Memories",
    ],
    "02 Finance": [
        "Bank Statements",
        "Taxes",
        "Receipts",
        "Invoices",
        "Investments",
    ],
    "03 Health": [
        "Medical Records",
        "Insurance",
        "Prescriptions",
        "Fitness",
    ],
    "04 Home": [
        "Lease & Mortgage",
        "Utilities",
        "Maintenance & Repairs",
        "Appliance Manuals",
    ],
    "05 Work": [
        "Contracts",
        "Payslips",
        "Projects",
        "Resume & Portfolio",
    ],
    "06 Education": [
        "Certificates & Diplomas",
        "Courses",
        "Notes",
    ],
    "07 Travel": [
        "Bookings",
        "Itineraries",
        "Travel Documents",
    ],
    "08 Projects": [
        "Active",
        "Someday",
    ],
    "09 Archive": [],
}


def iter_paths(root: Path):
    """Yield every folder path in the structure, parents before children."""
    for top, subfolders in FOLDER_STRUCTURE.items():
        top_path = root / top
        yield top_path
        for sub in subfolders:
            yield top_path / sub


def create_structure(root: Path, dry_run: bool = False) -> tuple[int, int]:
    """Create the folder tree under root. Returns (created, skipped) counts."""
    created = skipped = 0
    for path in iter_paths(root):
        if path.is_dir():
            skipped += 1
            print(f"  exists   {path}")
        else:
            created += 1
            print(f"  {'would create' if dry_run else 'created'}  {path}")
            if not dry_run:
                path.mkdir(parents=True, exist_ok=True)
    return created, skipped


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Create a numbered life-areas folder system."
    )
    parser.add_argument(
        "--root",
        type=Path,
        default=Path.home() / "Documents",
        help="Directory to create the folder system in (default: ~/Documents)",
    )
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Show what would be created without touching the filesystem",
    )
    args = parser.parse_args(argv)

    root = args.root.expanduser().resolve()
    print(f"Folder system root: {root}\n")

    if not args.dry_run and not root.parent.exists():
        print(f"error: parent directory {root.parent} does not exist", file=sys.stderr)
        return 1

    created, skipped = create_structure(root, dry_run=args.dry_run)
    verb = "Would create" if args.dry_run else "Created"
    print(f"\n{verb} {created} folder(s); {skipped} already existed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
