import unittest
import tempfile
from pathlib import Path

from src.parser import parse_logs


class TestParser(unittest.TestCase):

    def test_valid_csv(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            file_path = Path(temp_dir) / "logs.csv"
            file_path.write_text(
                "username,event_type\nadmin,login\n",
                encoding="utf-8"
            )

            result = parse_logs(file_path)

            self.assertEqual(len(result), 1)
            self.assertEqual(result[0]["username"], "admin")

    def test_missing_file(self):
        with self.assertRaises(FileNotFoundError):
            parse_logs("missing_file.csv")

    def test_empty_csv(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            file_path = Path(temp_dir) / "empty.csv"
            file_path.write_text("", encoding="utf-8")

            with self.assertRaises(ValueError):
                parse_logs(file_path)

    def test_csv_headers_only(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            file_path = Path(temp_dir) / "headers.csv"
            file_path.write_text(
                "username,event_type\n",
                encoding="utf-8"
            )

            result = parse_logs(file_path)
            self.assertEqual(result, [])


if __name__ == "__main__":
    unittest.main()