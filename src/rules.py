from collections import Counter, defaultdict


def detect_rules(logs):
    alerts = []
    failed_attempts = defaultdict(int)
    event_counts = Counter()
    r1_reported = set()
    r2_reported = set()

    for log in logs:
        username = log.get("username", "unknown")
        event_type = log.get("event_type", "").lower()
        status = log.get("status", "").lower()

        event_counts[username] += 1

        if status == "failed":
            failed_attempts[username] += 1

            # R1: Repeated failed logins
            if failed_attempts[username] >= 3 and username not in r1_reported:
                alerts.append({
                    "rule": "R1",
                    "severity": "high",
                    "username": username,
                    "description": "Three or more failed login attempts detected"
                })
                r1_reported.add(username)

        # R2: Successful login after repeated failures
        if status == "success" and failed_attempts[username] >= 3:
            if username not in r2_reported:
                alerts.append({
                    "rule": "R2",
                    "severity": "critical",
                    "username": username,
                    "description": "Successful login after repeated failures"
                })
                r2_reported.add(username)

        # R3: Privileged account changes
        if event_type in ("privilege_change", "account_change"):
            alerts.append({
                "rule": "R3",
                "severity": "high",
                "username": username,
                "description": "Privileged account change detected"
            })

    # R4: Unusual event volume
    for username, count in event_counts.items():
        if count >= 5:
            alerts.append({
                "rule": "R4",
                "severity": "medium",
                "username": username,
                "description": f"Unusual event volume: {count} events"
            })

    return alerts