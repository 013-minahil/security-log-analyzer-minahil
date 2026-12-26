import unittest
import tempfile
import csv
from pathlib import Path

from src.parser import parse_logs
from src.normalizer import normalize_logs
from src.alerts import generate_alerts
from src.storage import save_alerts


class TestIntegration(unittest.TestCase):

    def test_complete_log_analysis_pipeline(self):
        logs = parse_logs("data/sample_logs.csv")

        self.assertGreater(len(logs), 0)

        normalized_logs = normalize_logs(logs)

        self.assertEqual(len(normalized_logs), len(logs))

        alerts = generate_alerts(normalized_logs)

        self.assertGreater(len(alerts), 0)

        with tempfile.TemporaryDirectory() as temp_dir:
            output_path = Path(temp_dir) / "alerts.csv"

            saved_path = save_alerts(alerts, str(output_path))

            self.assertTrue(Path(saved_path).exists())

            with open(saved_path, newline="", encoding="utf-8") as file:
                saved_alerts = list(csv.DictReader(file))

            self.assertEqual(len(saved_alerts), len(alerts))


if __name__ == "__main__":
    unittest.main()