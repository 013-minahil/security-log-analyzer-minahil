import unittest
from src.normalizer import normalize_log


class TestNormalizer(unittest.TestCase):

    def test_username_lowercase(self):
        record = {
            "username": "ADMIN",
            "event_type": "LOGIN",
            "status": "FAILED"
        }

        result = normalize_log(record)

        self.assertEqual(result["username"], "admin")
        self.assertEqual(result["event_type"], "login")
        self.assertEqual(result["status"], "failed")

    def test_privileged_true(self):
        record = {"is_privileged": "yes"}

        result = normalize_log(record)

        self.assertTrue(result["is_privileged"])

    def test_invalid_record(self):
        with self.assertRaises(ValueError):
            normalize_log("invalid")


if __name__ == "__main__":
    unittest.main()