import json
import tempfile
import unittest

from pathlib import Path

from cyberdb.soc import (
    load_events,
    summarize_windows,
    summarize_wazuh,
    analyze_logs,
)


class TestSOC(unittest.TestCase):

    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name)

    def tearDown(self):
        self.temp.cleanup()

    def test_json_array(self):
        path = self.root / "windows.json"
        path.write_text(
            json.dumps([{"Id": 4624}, {"Id": 4625}]),
            encoding="utf-8",
        )

        self.assertEqual(len(load_events(path)), 2)

    def test_ndjson(self):
        path = self.root / "wazuh.json"
        path.write_text(
            '{"rule":{"level":5}}\n'
            '{"rule":{"level":10}}\n',
            encoding="utf-8",
        )

        self.assertEqual(len(load_events(path)), 2)

    def test_windows_summary(self):
        events = [
            {"Id": 4624},
            {"Id": 4625},
            {"Id": 4625},
            {"Id": 4740},
            {"Id": 4634},
        ]

        summary = summarize_windows(events)

        self.assertEqual(summary["successful_logons"], 1)
        self.assertEqual(summary["failed_logons"], 2)
        self.assertEqual(summary["account_lockouts"], 1)
        self.assertEqual(summary["logoff_events"], 1)

    def test_wazuh_summary(self):
        events = [
            {"rule": {"level": 10}},
            {"rule": {"level": 5}},
            {"rule": {"level": 5}},
            {"rule": {"level": 12}},
        ]

        summary = summarize_wazuh(events)

        self.assertEqual(summary["highest_severity"], 12)
        self.assertEqual(summary["severity_breakdown"]["5"], 2)
        self.assertEqual(
            list(summary["severity_breakdown"]),
            ["5", "10", "12"],
        )

    def test_unknown_severity(self):
        events = [
            {},
            {"rule": {}},
            {"rule": {"level": "invalid"}},
        ]

        summary = summarize_wazuh(events)

        self.assertEqual(summary["unknown_severity"], 3)
        self.assertIsNone(summary["highest_severity"])

    def test_empty_log(self):
        path = self.root / "empty.json"
        path.write_text("", encoding="utf-8")

        self.assertEqual(load_events(path), [])

    def test_invalid_log(self):
        path = self.root / "invalid.json"
        path.write_text("[1, 2, 3]", encoding="utf-8")

        with self.assertRaises(ValueError):
            load_events(path)

    def test_windows_report(self):
        path = self.root / "events.json"
        report = self.root / "report.json"

        path.write_text(
            json.dumps([{"Id": 4625}]),
            encoding="utf-8",
        )

        analyze_logs(path, "windows", report)

        data = json.loads(report.read_text(encoding="utf-8"))

        self.assertEqual(data["total_events"], 1)
        self.assertEqual(data["summary"]["failed_logons"], 1)

    def test_wazuh_report(self):
        path = self.root / "events.json"
        report = self.root / "report.json"

        path.write_text(
            json.dumps([{"rule": {"level": 7}}]),
            encoding="utf-8",
        )

        analyze_logs(path, "wazuh", report)

        data = json.loads(report.read_text(encoding="utf-8"))

        self.assertEqual(data["source"], "wazuh")
        self.assertEqual(data["summary"]["highest_severity"], 7)

    def test_report_no_overwrite(self):
        path = self.root / "events.json"
        report = self.root / "report.json"

        path.write_text("[]", encoding="utf-8")

        analyze_logs(path, "windows", report)

        with self.assertRaises(FileExistsError):
            analyze_logs(path, "windows", report)


if __name__ == "__main__":
    unittest.main()