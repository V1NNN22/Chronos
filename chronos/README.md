
# Chronos

**Chronos** is a Python-based CLI tool for
file timestamp inspection and forensic auditing.

## Features

- Inspect file metadata
- View modification timestamps
- View access timestamps
- Inspect file creation time where supported
- Scan directories recursively
- Export audit reports in CSV format
- Inspect files without modifying their contents

## Requirements

- Python 3.9 or higher
- Windows, Linux or macOS

## Installation

Clone the repository:

```bash
git clone https://github.com/V1NNN22/Chronos.git
cd Chronos
```

Install Chronos:

```bash
python -m pip install .
```

## Usage

Inspect a file:

```bash
chronos /path/to/file.txt
```

Inspect a directory:

```bash
chronos /path/to/folder
```

Export a CSV report:

```bash
chronos /path/to/folder --export reports/audit.csv
```

You can also run without installing:

```bash
python -m chronos /path/to/folder
```

## Testing

Run:

```bash
python -m unittest discover -s tests -v
```

## Important Notes

Chronos is designed for educational and
defensive file metadata auditing.

It does not modify original file timestamps.

Timestamp availability and interpretation
depend on the operating system and filesystem.

## License

GNU General Public License v3.0


# Chronos Core

This directory contains the main Chronos Python package.

## Modules

| File | Purpose |
|---|---|
| `core.py` | File metadata inspection |
| `cli.py` | Command-line interface |
| `utils.py` | Utility functions |
| `chronos.py` | Application entry point |
| `__main__.py` | Python module execution |
| `__init__.py` | Package initialization |

Chronos provides read-only file metadata inspection
and CSV audit report generation.

