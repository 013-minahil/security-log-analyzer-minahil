from datetime import datetime


def normalize_log(record):
    """
    Normalize a security log record into a consistent format.
    """

    if not isinstance(record, dict):
        raise ValueError("Log record must be a dictionary")

    normalized = {}

    # Normalize timestamp
    timestamp = record.get("timestamp")
    if timestamp:
        try:
            parsed_time = datetime.fromisoformat(
                str(timestamp).replace("Z", "+00:00")
            )
            normalized["timestamp"] = parsed_time.isoformat()
        except ValueError:
            normalized["timestamp"] = str(timestamp).strip()
    else:
        normalized["timestamp"] = None

    # Normalize common text fields
    normalized["username"] = str(
        record.get("username", "unknown")
    ).strip().lower()

    normalized["ip_address"] = str(
        record.get("ip_address", "unknown")
    ).strip()

    normalized["event_type"] = str(
        record.get("event_type", "unknown")
    ).strip().lower()

    normalized["status"] = str(
        record.get("status", "unknown")
    ).strip().lower()

    normalized["severity"] = str(
        record.get("severity", "low")
    ).strip().lower()

    # Normalize privileged account indicator
    value = record.get("is_privileged", False)
    normalized["is_privileged"] = (
        value is True or str(value).strip().lower()
        in ("true", "1", "yes")
    )

    return normalized


def normalize_logs(records):
    """Normalize multiple log records."""
    return [normalize_log(record) for record in records]