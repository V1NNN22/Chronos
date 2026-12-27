
import os
import csv
from pathlib import Path
from datetime import datetime


def format_time(timestamp):
    """Convert Unix timestamp into readable local time."""
    return datetime.fromtimestamp(timestamp).astimezone().isoformat(
        timespec="seconds"
    )


def inspect_file(file_path):
    """Read file metadata without modifying the file."""
    path = Path(file_path)
    stat = path.stat()

    birth_time = getattr(stat, "st_birthtime", None)

    return {
        "file_name": path.name,
        "file_path": str(path.resolve()),
        "file_size_bytes": stat.st_size,
        "created": (
            format_time(birth_time) if birth_time is not None else "Unavailable"
        ),
        "modified": format_time(stat.st_mtime),
        "accessed": format_time(stat.st_atime),
        "metadata_changed": format_time(stat.st_ctime),
    }


def scan_path(target):
    """Inspect one file or all files inside a directory."""
    target = Path(target)

    if not target.exists():
        raise FileNotFoundError(f"Path does not exist: {target}")

    if target.is_file():
        return [inspect_file(target)]

    if target.is_dir():
        results = []

        for file in target.rglob("*"):
            if file.is_file():
                try:
                    results.append(inspect_file(file))
                except OSError as error:
                    print(f"Could not inspect {file}: {error}")

        return results

    raise ValueError("Target must be a regular file or directory.")


def export_csv(results, output_file):
    """Export inspection results into a CSV report."""
    if not results:
        raise ValueError("No file records available to export.")

    output = Path(output_file)
    output.parent.mkdir(parents=True, exist_ok=True)

    with output.open("w", newline="", encoding="utf-8") as csv_file:
        writer = csv.DictWriter(
            csv_file,
            fieldnames=results[0].keys()
        )
        writer.writeheader()
        writer.writerows(results)

    return output
