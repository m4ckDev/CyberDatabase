import subprocess
import unittest


class TestCyberDB(unittest.TestCase):

    def run_command(self, *args):
        result = subprocess.run(
            ["cyberdb", *args],
            capture_output=True,
            text=True,
        )

        self.assertEqual(result.returncode, 0, result.stderr)
        return result.stdout

    def test_version(self):
        self.assertIn("0.3.0", self.run_command("version"))

    def test_doctor(self):
        self.assertIn("System Diagnostics", self.run_command("doctor"))

    def test_learn(self):
        self.assertIn("Learning Catalog", self.run_command("learn"))

    def test_tools(self):
        self.assertIn("Security Catalog", self.run_command("tools"))

    def test_labs(self):
        self.assertIn("Training Labs", self.run_command("labs"))

    def test_search(self):
        self.assertIn("Search Results", self.run_command("search", "Linux"))

    def test_help(self):
        self.assertIn("usage:", self.run_command("--help"))


if __name__ == "__main__":
    unittest.main()