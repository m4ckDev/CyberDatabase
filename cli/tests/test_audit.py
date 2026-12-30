import io
import unittest

from contextlib import redirect_stdout
from unittest.mock import patch

from cyberdb.audit import run_audit


class TestAudit(unittest.TestCase):

    @patch("cyberdb.audit.platform.system", return_value="Windows")
    @patch("cyberdb.audit.query_powershell")
    def test_enabled_security(self, query, system):
        query.side_effect = [
            [{"Name": "Public", "Enabled": True}],
            {
                "AntivirusEnabled": True,
                "RealTimeProtectionEnabled": True,
            },
        ]

        output = io.StringIO()

        with redirect_stdout(output):
            result = run_audit()

        self.assertEqual(result, 0)
        self.assertIn("[ENABLED] Public", output.getvalue())
        self.assertIn("AntivirusEnabled: True", output.getvalue())

    @patch("cyberdb.audit.platform.system", return_value="Windows")
    @patch("cyberdb.audit.query_powershell")
    def test_disabled_firewall(self, query, system):
        query.side_effect = [
            [{"Name": "Public", "Enabled": False}],
            {"AntivirusEnabled": True},
        ]

        output = io.StringIO()

        with redirect_stdout(output):
            run_audit()

        self.assertIn("[DISABLED] Public", output.getvalue())

    @patch("cyberdb.audit.platform.system", return_value="Windows")
    @patch("cyberdb.audit.query_powershell", return_value=None)
    def test_unavailable_status(self, query, system):
        output = io.StringIO()

        with redirect_stdout(output):
            run_audit()

        self.assertIn("[UNKNOWN]", output.getvalue())

    @patch("cyberdb.audit.platform.system", return_value="Linux")
    def test_unsupported_platform(self, system):
        with redirect_stdout(io.StringIO()):
            self.assertEqual(run_audit(), 1)


if __name__ == "__main__":
    unittest.main()