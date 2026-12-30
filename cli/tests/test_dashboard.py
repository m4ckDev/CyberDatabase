import io
import unittest

from contextlib import redirect_stdout
from unittest.mock import patch

from cyberdb.dashboard import run_dashboard


class TestDashboard(unittest.TestCase):

    def run_menu(self, selections):
        with patch("builtins.input", side_effect=selections):
            with redirect_stdout(io.StringIO()) as output:
                result = run_dashboard()

        self.assertEqual(result, 0)
        return output.getvalue()

    def test_exit(self):
        output = self.run_menu(["0"])
        self.assertIn("Closing CyberDB console", output)

    def test_menu_display(self):
        output = self.run_menu(["0"])
        self.assertIn("SECURITY OPERATIONS CONSOLE", output)
        self.assertIn("INTEGRITY MANAGEMENT", output)

    def test_invalid_selection(self):
        output = self.run_menu(["99", "0"])
        self.assertIn("Invalid selection", output)

    @patch("cyberdb.dashboard.search_documents")
    def test_search(self, search):
        self.run_menu(["4", "Linux", "0"])
        search.assert_called_once_with("Linux")

    @patch("cyberdb.dashboard.hash_file")
    def test_hash(self, hash_file):
        self.run_menu(["6", "sample.txt", "sha512", "", "0"])
        hash_file.assert_called_once_with(
            "sample.txt", "sha512", None
        )

    @patch("cyberdb.dashboard.create_baseline")
    def test_create_baseline(self, create):
        self.run_menu(["10", "documents", "baseline.json", "0"])
        create.assert_called_once_with(
            "documents", "baseline.json"
        )

    @patch("cyberdb.dashboard.check_baseline")
    def test_check_baseline(self, check):
        self.run_menu([
            "11", "documents", "baseline.json", "report.json", "0"
        ])

        check.assert_called_once_with(
            "documents", "baseline.json", "report.json"
        )

    @patch("cyberdb.dashboard.analyze_logs")
    def test_wazuh_report(self, analyze):
        self.run_menu(["9", "alerts.json", "report.json", "0"])

        analyze.assert_called_once_with(
            "alerts.json", "wazuh", "report.json"
        )

    def test_eof(self):
        output = self.run_menu([EOFError()])
        self.assertIn("Closing CyberDB console", output)


if __name__ == "__main__":
    unittest.main()