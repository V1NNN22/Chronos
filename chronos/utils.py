
from datetime import datetime
from pathlib import Path


def format_timestamp(timestamp):
    """Convert timestamp into readable local date and time."""
    return datetime.fromtimestamp(timestamp).astimezone().isoformat(
        timespec="seconds"
    )


def format_bytes(size):
    """Convert file size into readable format."""
    units = ["B", "KB", "MB", "GB", "TB"]
    size = float(size)

    for unit in units:
        if size < 1024:
            return f"{size:.2f} {unit}"
        size /= 1024

    return f"{size:.2f} PB"


def validate_path(path):
    """Check whether a path exists and is a file or directory."""
    target = Path(path).expanduser()

    if not target.exists():
        raise FileNotFoundError(f"Path not found: {target}")

    if not (target.is_file() or target.is_dir()):
        raise ValueError("Invalid file or directory.")

    return target
