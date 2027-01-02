"""Local fixture tests; no third-party network requests."""

import http.server
import pathlib
import shutil
import socket
import socketserver
import ssl
import subprocess
import sys
import tempfile
import threading
import unittest

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
import _lab_scope
import banner_bandit
import header_hooligan
import robots_raccoon
import tls_tea_spiller


class WebFixture(http.server.BaseHTTPRequestHandler):
    requests = []

    def do_HEAD(self):
        self.requests.append(("HEAD", self.path))
        self.send_response(302)
        self.send_header("Location", "https://example.invalid/")
        self.send_header("Content-Security-Policy", "default-src 'self'")
        self.send_header("Set-Cookie", "secret=example")
        self.end_headers()

    def do_GET(self):
        self.requests.append(("GET", self.path))
        self.send_response(200)
        self.end_headers()
        self.wfile.write(b"User-agent: *\nDisallow: /test-only\n# ignored\n")

    def log_message(self, *args):
        pass


class BannerFixture(socketserver.BaseRequestHandler):
    def handle(self):
        self.request.sendall(b"SSH-2.0-LabFixture\r\n")


def start(server):
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()
    return server, thread


class ReconTests(unittest.TestCase):
    def run_server(self, server):
        server, thread = start(server)
        self.addCleanup(thread.join, 2)
        self.addCleanup(server.server_close)
        self.addCleanup(server.shutdown)
        return server

    def test_scope(self):
        for valid in ("localhost", "127.0.0.1", "::1", "192.168.1.10",
                      "10.0.0.1", "172.16.0.1", "fd00::1"):
            _lab_scope.lab_address(valid)
        for invalid in ("8.8.8.8", "example.org", "169.254.169.254", "0.0.0.0",
                        "224.0.0.1", "100.64.0.1", "::ffff:8.8.8.8"):
            with self.subTest(invalid=invalid), self.assertRaises(ValueError):
                _lab_scope.lab_address(invalid)

    def test_url_validation(self):
        for invalid in ("https://example.org/", "http://127.0.0.1:0/",
                        "file:///tmp/data", "http://u:p@localhost/",
                        "http://localhost/?secret=1", "http://localhost/#fragment"):
            with self.subTest(invalid=invalid), self.assertRaises(ValueError):
                _lab_scope.lab_url(invalid)

    def test_headers_no_redirect_or_cookie(self):
        WebFixture.requests.clear()
        server = self.run_server(http.server.HTTPServer(("127.0.0.1", 0), WebFixture))
        report = header_hooligan.inspect(f"http://127.0.0.1:{server.server_port}/check")
        self.assertEqual(report["http_status"], 302)
        self.assertTrue(report["headers_present"]["content-security-policy"])
        self.assertNotIn("secret", str(report))
        self.assertEqual(WebFixture.requests, [("HEAD", "/check")])

    def test_robots_does_not_visit_paths(self):
        WebFixture.requests.clear()
        server = self.run_server(http.server.HTTPServer(("127.0.0.1", 0), WebFixture))
        report = robots_raccoon.inspect(f"http://127.0.0.1:{server.server_port}/")
        self.assertIn({"directive": "disallow", "value": "/test-only"}, report["directives"])
        self.assertEqual(WebFixture.requests, [("GET", "/robots.txt")])

    def test_banner(self):
        server = self.run_server(socketserver.TCPServer(("127.0.0.1", 0), BannerFixture))
        report = banner_bandit.inspect("127.0.0.1", server.server_address[1])
        self.assertTrue(report["tcp_connected"])
        self.assertIn("LabFixture", report["banner"])

    @unittest.skipUnless(shutil.which("openssl"), "OpenSSL CLI needed for TLS fixture")
    def test_verified_tls(self):
        with tempfile.TemporaryDirectory() as folder:
            key, cert = pathlib.Path(folder, "key.pem"), pathlib.Path(folder, "cert.pem")
            subprocess.run(["openssl", "req", "-new", "-x509", "-newkey", "rsa:2048",
                            "-nodes", "-days", "2", "-subj", "/CN=127.0.0.1",
                            "-addext", "subjectAltName=IP:127.0.0.1",
                            "-keyout", str(key), "-out", str(cert)],
                           check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
            context = ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER)
            context.load_cert_chain(str(cert), str(key))
            server = http.server.HTTPServer(("127.0.0.1", 0), WebFixture)
            server.socket = context.wrap_socket(server.socket, server_side=True)
            self.run_server(server)
            result = tls_tea_spiller.inspect("127.0.0.1", server.server_port, str(cert))
            self.assertTrue(result["verified"])
            self.assertIn(result["tls_version"], ("TLSv1.2", "TLSv1.3"))
            with self.assertRaises(ssl.SSLCertVerificationError):
                tls_tea_spiller.inspect("127.0.0.1", server.server_port)


if __name__ == "__main__":
    unittest.main()
