import json
import tempfile
import unittest
from pathlib import Path

from cyberdb.baseline import create_baseline, check_baseline


class TestReports(unittest.TestCase):

    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name)

        self.monitored = self.root / "monitored"
        self.monitored.mkdir()

        self.sample = self.monitored / "sample.txt"
        self.sample.write_text("Original", encoding="utf-8")

        self.baseline = self.root / "baseline.json"
        self.report = self.root / "report.json"

        create_baseline(self.monitored, self.baseline)

    def tearDown(self):
        self.temp.cleanup()

    def test_report_created(self):
        check_baseline(
            self.monitored, self.baseline, self.report
        )
        self.assertTrue(self.report.is_file())

    def test_verified_report(self):
        check_baseline(
            self.monitored, self.baseline, self.report
        )

        data = json.loads(self.report.read_text(encoding="utf-8"))

        self.assertEqual(data["status"], "verified")
        self.assertEqual(data["summary"]["modified"], 0)

    def test_changes_report(self):
        self.sample.write_text("Modified", encoding="utf-8")

        check_baseline(
            self.monitored, self.baseline, self.report
        )

        data = json.loads(self.report.read_text(encoding="utf-8"))

        self.assertEqual(data["status"], "changes_detected")
        self.assertEqual(data["summary"]["modified"], 1)
        self.assertIn("sample.txt", data["changes"]["modified"])

    def test_no_overwrite(self):
        check_baseline(
            self.monitored, self.baseline, self.report
        )

        with self.assertRaises(FileExistsError):
            check_baseline(
                self.monitored, self.baseline, self.report
            )

    def test_reject_internal_report(self):
        with self.assertRaises(ValueError):
            check_baseline(
                self.monitored,
                self.baseline,
                self.monitored / "report.json",
            )


if __name__ == "__main__":
    unittest.main()