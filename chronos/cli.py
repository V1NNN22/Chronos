
import argparse
from pathlib import Path

from .core import scan_path, export_csv


def main():
    parser = argparse.ArgumentParser(
        prog="chronos",
        description="Chronos - File Timestamp Audit Tool"
    )

    parser.add_argument(
        "path",
        help="File or folder to inspect"
    )

    parser.add_argument(
        "--export",
        help="Export results to a CSV file",
        default=None
    )

    args = parser.parse_args()

    try:
        results = scan_path(args.path)

        print("\n========== CHRONOS ==========")
        print(f"Files inspected: {len(results)}")
        print("=============================\n")

        for item in results:
            print(f"File: {item['file_name']}")
            print(f"Path: {item['file_path']}")
            print(f"Size: {item['file_size_bytes']} bytes")
            print(f"Created: {item['created']}")
            print(f"Modified: {item['modified']}")
            print(f"Accessed: {item['accessed']}")
            print(f"Metadata changed: {item['metadata_changed']}")
            print("-" * 45)

        if args.export:
            output = export_csv(results, args.export)
            print(f"\nCSV report saved: {output}")

    except (OSError, ValueError) as error:
        parser.error(str(error))


if __name__ == "__main__":
    main()
