import csv
from pathlib import Path


def save_alerts(alerts, file_path="output/alerts.csv"):
    """Save generated alerts to a CSV file."""

    path = Path(file_path)
    path.parent.mkdir(parents=True, exist_ok=True)

    if not alerts:
        fieldnames = [
            "rule", "severity", "username", "description", "timestamp"
        ]
    else:
        fieldnames = list(alerts[0].keys())

    with path.open("w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(alerts)

    return str(path)