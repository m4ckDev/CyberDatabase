import io
import json
import tempfile
import unittest

from pathlib import Path
from contextlib import redirect_stdout
from unittest.mock import patch

from cyberdb.soc import (
    iter_events,
    summarize_windows,
    analyze_logs,
)


class TestStreaming(unittest.TestCase):

    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name)

    def tearDown(self):
        self.temp.cleanup()

    def test_lazy_ndjson(self):
        path = self.root / "events.json"

        path.write_text(
            '{"rule":{"level":5}}\n'
            '{"rule":{"level":7}}\n'
            'invalid-json\n',
            encoding="utf-8",
        )

        events = iter_events(path)

        self.assertEqual(next(events)["rule"]["level"], 5)
        self.assertEqual(next(events)["rule"]["level"], 7)

        with self.assertRaisesRegex(ValueError, "line 3"):
            next(events)

    def test_blank_lines(self):
        path = self.root / "events.json"

        path.write_text(
            '\n{"Id":4624}\n\n{"Id":4625}\n',
            encoding="utf-8",
        )

        self.assertEqual(len(list(iter_events(path))), 2)

    def test_json_array(self):
        path = self.root / "array.json"

        path.write_text(
            json.dumps([{"Id": 4624}, {"Id": 4625}]),
            encoding="utf-8",
        )

        self.assertEqual(len(list(iter_events(path))), 2)

    def test_multiline_object(self):
        path = self.root / "object.json"

        path.write_text(
            json.dumps({"rule": {"level": 5}}, indent=4),
            encoding="utf-8",
        )

        events = list(iter_events(path))

        self.assertEqual(len(events), 1)
        self.assertEqual(events[0]["rule"]["level"], 5)

    @patch(
        "cyberdb.soc.load_events",
        side_effect=AssertionError("Full-file loader used"),
    )
    def test_large_streaming_report(self, loader):
        path = self.root / "large.json"
        report = self.root / "report.json"

        with path.open("w", encoding="utf-8") as stream:
            for _ in range(10000):
                stream.write('{"rule":{"level":5}}\n')

        with redirect_stdout(io.StringIO()):
            analyze_logs(path, "wazuh", report)

        data = json.loads(report.read_text(encoding="utf-8"))

        self.assertEqual(data["total_events"], 10000)
        self.assertEqual(
            data["summary"]["severity_breakdown"]["5"],
            10000,
        )

        loader.assert_not_called()

    def test_windows_iterator(self):
        events = iter([
            {"Id": 4624},
            {"Id": 4625},
            {"Id": 4625},
            {"Id": 9999},
        ])

        summary = summarize_windows(events)

        self.assertEqual(summary["successful_logons"], 1)
        self.assertEqual(summary["failed_logons"], 2)
        self.assertEqual(summary["other_events"], 1)

    def test_no_partial_report(self):
        path = self.root / "invalid.json"
        report = self.root / "report.json"

        path.write_text(
            '{"rule":{"level":5}}\ninvalid\n',
            encoding="utf-8",
        )

        with self.assertRaises(ValueError):
            analyze_logs(path, "wazuh", report)

        self.assertFalse(report.exists())


if __name__ == "__main__":
    unittest.main()