import csv
from pathlib import Path


def parse_logs(file_path):
    """Read security logs from a CSV file."""
    path = Path(file_path)

    if not path.exists():
        raise FileNotFoundError(f"Log file not found: {file_path}")

    with path.open("r", newline="", encoding="utf-8-sig") as file:
        reader = csv.DictReader(file)

        if not reader.fieldnames:
            raise ValueError("CSV file is empty or has no headers")

        return [dict(row) for row in reader]