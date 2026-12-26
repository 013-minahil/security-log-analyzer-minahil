    
import unittest
from src.rules import detect_rules


class TestDetectionRules(unittest.TestCase):

    def test_repeated_failed_logins(self):
        logs = [
            {"username": "admin", "status": "failed", "event_type": "login"},
            {"username": "admin", "status": "failed", "event_type": "login"},
            {"username": "admin", "status": "failed", "event_type": "login"}
        ]
        alerts = detect_rules(logs)
        self.assertTrue(any(a["rule"] == "R1" for a in alerts))

    def test_success_after_failures(self):
        logs = [
            {"username": "admin", "status": "failed", "event_type": "login"},
            {"username": "admin", "status": "failed", "event_type": "login"},
            {"username": "admin", "status": "failed", "event_type": "login"},
            {"username": "admin", "status": "success", "event_type": "login"}
        ]
        alerts = detect_rules(logs)
        self.assertTrue(any(a["rule"] == "R2" for a in alerts))

    def test_privileged_change(self):
        logs = [
            {"username": "admin", "status": "success",
             "event_type": "privilege_change"}
        ]
        alerts = detect_rules(logs)
        self.assertTrue(any(a["rule"] == "R3" for a in alerts))

    def test_unusual_event_volume(self):
        logs = [
            {"username": "admin", "status": "success", "event_type": "login"}
            for _ in range(5)
        ]
        alerts = detect_rules(logs)
        self.assertTrue(any(a["rule"] == "R4" for a in alerts))

    def test_alerts_include_supporting_evidence(self):
        logs = [
            {"username": "admin", "status": "failed", "event_type": "login"},
            {"username": "admin", "status": "failed", "event_type": "login"},
            {"username": "admin", "status": "failed", "event_type": "login"},
            {"username": "admin", "status": "success", "event_type": "login"},
            {"username": "admin", "status": "success",
             "event_type": "privilege_change"}
        ]

        alerts = detect_rules(logs)

        self.assertTrue(len(alerts) >= 4)

        for alert in alerts:
            self.assertIn("evidence", alert)
            self.assertTrue(alert["evidence"])

    def test_normal_activity(self):
        logs = [
            {"username": "user1", "status": "success", "event_type": "login"}
        ]
        alerts = detect_rules(logs)
        self.assertEqual(alerts, [])


if __name__ == "__main__":
    unittest.main()
