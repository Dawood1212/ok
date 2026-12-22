"""Organize files in a folder by file extension.

Preview mode is the default. Add --apply to move files.
Only the files directly inside the chosen folder are considered.
"""

import argparse
import shutil
from pathlib import Path

CATEGORIES = {
    "Images": {".png", ".jpg", ".jpeg", ".gif", ".webp", ".svg"},
    "Documents": {".pdf", ".doc", ".docx", ".txt", ".rtf", ".odt"},
    "Spreadsheets": {".csv", ".xls", ".xlsx", ".ods"},
    "Presentations": {".ppt", ".pptx", ".odp"},
    "Audio": {".mp3", ".wav", ".m4a", ".flac"},
    "Video": {".mp4", ".mov", ".avi", ".mkv"},
    "Archives": {".zip", ".rar", ".7z", ".tar", ".gz"},
    "Code": {".py", ".js", ".html", ".css", ".java", ".json"},
}


def category_for(file_path: Path) -> str:
    """Return a folder name for a file based on its extension."""
    extension = file_path.suffix.lower()
    for category, extensions in CATEGORIES.items():
        if extension in extensions:
            return category
    return "Other"


def unique_destination(destination: Path) -> Path:
    """Return an unused path instead of overwriting an existing file."""
    if not destination.exists():
        return destination

    counter = 1
    while True:
        candidate = destination.with_name(
            f"{destination.stem}_{counter}{destination.suffix}"
        )
        if not candidate.exists():
            return candidate
        counter += 1


def organize(folder: Path, apply_changes: bool = False) -> int:
    """Preview or move files in folder; return the number of files handled."""
    if not folder.exists() or not folder.is_dir():
        raise ValueError(f"Not a valid directory: {folder}")

    files = [item for item in folder.iterdir() if item.is_file()]
    if not files:
        print("No files found in this folder.")
        return 0

    for file_path in files:
        category = category_for(file_path)
        destination_folder = folder / category
        destination = unique_destination(destination_folder / file_path.name)

        if apply_changes:
            destination_folder.mkdir(exist_ok=True)
            shutil.move(str(file_path), str(destination))
            print(f"Moved: {file_path.name} -> {category}/{destination.name}")
        else:
            print(f"Would move: {file_path.name} -> {category}/{destination.name}")

    if not apply_changes:
        print("\nPreview only. Add --apply to move these files.")
    return len(files)


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Sort files into folders by file type."
    )
    parser.add_argument("folder", type=Path, help="Folder whose files should be sorted")
    parser.add_argument(
        "--apply",
        action="store_true",
        help="Actually move files. Without this flag, only show a preview.",
    )
    args = parser.parse_args()

    try:
        count = organize(args.folder, args.apply)
    except ValueError as error:
        parser.error(str(error))
    else:
        print(f"\n{'Processed' if args.apply else 'Previewed'} {count} file(s).")


if __name__ == "__main__":
    main()
