import hashlib
import tempfile
import unittest
from pathlib import Path

from cyberdb.integrity import calculate_hash, hash_file


class TestIntegrity(unittest.TestCase):

    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.file = Path(self.temp.name) / "sample.txt"
        self.content = b"CyberDB integrity test"
        self.file.write_bytes(self.content)

    def tearDown(self):
        self.temp.cleanup()

    def test_sha256(self):
        expected = hashlib.sha256(self.content).hexdigest()
        self.assertEqual(calculate_hash(self.file), expected)

    def test_sha512(self):
        expected = hashlib.sha512(self.content).hexdigest()
        self.assertEqual(
            calculate_hash(self.file, "sha512"), expected
        )

    def test_verified(self):
        expected = calculate_hash(self.file)
        self.assertEqual(hash_file(self.file, expected=expected), 0)

    def test_mismatch(self):
        self.assertEqual(hash_file(self.file, expected="0" * 64), 1)

    def test_modified_file(self):
        original = calculate_hash(self.file)
        self.file.write_bytes(b"Modified content")
        self.assertNotEqual(calculate_hash(self.file), original)

    def test_missing_file(self):
        with self.assertRaises(FileNotFoundError):
            calculate_hash(Path(self.temp.name) / "missing.txt")


if __name__ == "__main__":
    unittest.main()