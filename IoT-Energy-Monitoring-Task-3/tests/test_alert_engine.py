"""Basic validation tests for Task 3. Run this file with Python IDLE (F5)."""
import os
import sys
import tempfile
import unittest

PROJECT_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(PROJECT_DIR, "src"))
from alert_engine import load_readings, calculate_alerts

class AlertEngineTests(unittest.TestCase):
    def test_normal_input_calculates_rolling_average_and_alert(self):
        rows = [
            {"timestamp":"2026-01-01T08:00:00Z","sensor_id":"S1","watts":"320","voltage":"9","status":"open"},
            {"timestamp":"2026-01-01T09:00:00Z","sensor_id":"S1","watts":"360","voltage":"9","status":"open"},
            {"timestamp":"2026-01-01T10:00:00Z","sensor_id":"S1","watts":"400","voltage":"9","status":"open"},
        ]
        result = calculate_alerts(rows)
        self.assertEqual(result[-1]["rolling_average_watts"], 360.0)
        self.assertEqual(result[-1]["alert_level"], "HIGH")

    def test_missing_input_file_is_reported(self):
        with self.assertRaises(FileNotFoundError):
            load_readings(os.path.join(PROJECT_DIR, "data", "file_that_does_not_exist.csv"))

    def test_negative_watts_is_rejected(self):
        rows = [
            {"timestamp":"2026-01-01T08:00:00Z","sensor_id":"S1","watts":"-5","voltage":"9","status":"open"}
        ]
        with self.assertRaisesRegex(ValueError, "cannot be negative"):
            calculate_alerts(rows)

if __name__ == "__main__":
    unittest.main(verbosity=2)
