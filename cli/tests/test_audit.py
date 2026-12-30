import io
import unittest

from contextlib import redirect_stdout
from unittest.mock import patch

from cyberdb.audit import (
    run_audit,
    run_linux_audit,
    read_setting,
    service_status,
)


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

    @patch("cyberdb.audit.platform.system", return_value="FreeBSD")
    def test_unsupported_platform(self, system):
        with redirect_stdout(io.StringIO()):
            self.assertEqual(run_audit(), 1)

    @patch("cyberdb.audit.platform.system", return_value="Linux")
    @patch("cyberdb.audit.run_linux_audit", return_value=0)
    def test_linux_dispatch(self, linux, system):
        with redirect_stdout(io.StringIO()):
            self.assertEqual(run_audit(), 0)

        linux.assert_called_once()

    @patch("cyberdb.audit.Path.exists", return_value=True)
    @patch("cyberdb.audit.read_setting")
    @patch("cyberdb.audit.service_status")
    def test_linux_container(self, service, read, exists):
        read.side_effect = [
            "2",
            "1",
            "1",
            "NoNewPrivs:\t1\nSeccomp:\t2",
        ]

        output = io.StringIO()

        with redirect_stdout(output):
            result = run_linux_audit()

        self.assertEqual(result, 0)
        self.assertIn("ASLR: 2", output.getvalue())
        self.assertIn("NoNewPrivs: 1", output.getvalue())
        self.assertIn("Seccomp: 2", output.getvalue())
        self.assertIn("Container detected", output.getvalue())
        service.assert_not_called()

    @patch("cyberdb.audit.Path.exists", return_value=False)
    @patch("cyberdb.audit.read_setting", return_value="UNKNOWN")
    @patch("cyberdb.audit.service_status", return_value="inactive")
    def test_linux_host(self, service, read, exists):
        output = io.StringIO()

        with redirect_stdout(output):
            result = run_linux_audit()

        self.assertEqual(result, 0)
        self.assertIn("ufw: inactive", output.getvalue())
        self.assertIn("firewalld: inactive", output.getvalue())
        self.assertEqual(service.call_count, 3)

    @patch("cyberdb.audit.Path.exists", return_value=True)
    @patch("cyberdb.audit.read_setting", return_value="UNKNOWN")
    def test_unknown_process_flags(self, read, exists):
        output = io.StringIO()

        with redirect_stdout(output):
            run_linux_audit()

        self.assertIn("Seccomp: UNKNOWN", output.getvalue())
        self.assertIn("NoNewPrivs: UNKNOWN", output.getvalue())

    @patch("cyberdb.audit.Path.read_text", side_effect=PermissionError)
    def test_read_setting_error(self, read):
        self.assertEqual(
            read_setting("/unavailable"), "UNKNOWN"
        )

    @patch("cyberdb.audit.shutil.which", return_value=None)
    def test_service_unavailable(self, which):
        self.assertEqual(
            service_status("ufw"), "UNKNOWN"
        )


if __name__ == "__main__":
    unittest.main()