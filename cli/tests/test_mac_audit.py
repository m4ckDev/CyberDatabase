import io
import subprocess
import unittest

from contextlib import redirect_stdout
from unittest.mock import patch

from cyberdb.audit import run_audit
from cyberdb.mac_audit import run_macos_audit, query_status


class TestMacAudit(unittest.TestCase):

    @patch("cyberdb.audit.platform.system", return_value="Darwin")
    @patch("cyberdb.audit.run_macos_audit", return_value=0)
    def test_macos_dispatch(self, macos, system):
        with redirect_stdout(io.StringIO()):
            self.assertEqual(run_audit(), 0)

        macos.assert_called_once()

    @patch("cyberdb.mac_audit.query_status")
    def test_macos_controls(self, query):
        query.side_effect = [
            "FileVault is On.",
            "assessments enabled",
            "System Integrity Protection status: enabled.",
            "Firewall is enabled.",
        ]

        output = io.StringIO()

        with redirect_stdout(output):
            result = run_macos_audit()

        self.assertEqual(result, 0)
        self.assertIn("FileVault", output.getvalue())
        self.assertIn("Gatekeeper", output.getvalue())
        self.assertIn("System Integrity Protection", output.getvalue())
        self.assertIn("Application Firewall", output.getvalue())
        self.assertEqual(query.call_count, 4)

    @patch("cyberdb.mac_audit.subprocess.run")
    def test_successful_query(self, run):
        run.return_value = subprocess.CompletedProcess(
            args=[],
            returncode=0,
            stdout="Enabled\n",
        )

        self.assertEqual(query_status(["test"]), "Enabled")

    @patch("cyberdb.mac_audit.subprocess.run")
    def test_failed_query(self, run):
        run.return_value = subprocess.CompletedProcess(
            args=[],
            returncode=1,
            stdout="",
        )

        self.assertEqual(query_status(["test"]), "UNKNOWN")

    @patch(
        "cyberdb.mac_audit.subprocess.run",
        side_effect=FileNotFoundError,
    )
    def test_missing_command(self, run):
        self.assertEqual(query_status(["test"]), "UNKNOWN")

    @patch("cyberdb.mac_audit.subprocess.run")
    def test_timeout(self, run):
        run.side_effect = subprocess.TimeoutExpired("test", 15)

        self.assertEqual(query_status(["test"]), "UNKNOWN")

    @patch("cyberdb.mac_audit.subprocess.run")
    def test_empty_output(self, run):
        run.return_value = subprocess.CompletedProcess(
            args=[],
            returncode=0,
            stdout="",
        )

        self.assertEqual(query_status(["test"]), "UNKNOWN")


if __name__ == "__main__":
    unittest.main()
