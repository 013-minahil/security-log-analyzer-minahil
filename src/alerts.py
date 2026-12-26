from datetime import datetime


def generate_alerts(logs):
    from src.rules import detect_rules

    alerts = detect_rules(logs)

    for alert in alerts:
        alert["timestamp"] = datetime.now().isoformat()

    return alerts