import tempfile
import unittest
from pathlib import Path

from cyberdb.baseline import create_baseline, check_baseline


class TestBaseline(unittest.TestCase):

    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name)
        self.sample = self.root / "sample.txt"
        self.baseline = self.root / "baseline.json"

        self.sample.write_text("Original content", encoding="utf-8")
        create_baseline(self.root, self.baseline)

    def tearDown(self):
        self.temp.cleanup()

    def test_baseline_created(self):
        self.assertTrue(self.baseline.is_file())

    def test_unchanged(self):
        self.assertEqual(
            check_baseline(self.root, self.baseline), 0
        )

    def test_modified(self):
        self.sample.write_text("Modified content", encoding="utf-8")
        self.assertEqual(
            check_baseline(self.root, self.baseline), 1
        )

    def test_added(self):
        (self.root / "new.txt").write_text(
            "New content", encoding="utf-8"
        )
        self.assertEqual(
            check_baseline(self.root, self.baseline), 1
        )

    def test_deleted(self):
        self.sample.unlink()
        self.assertEqual(
            check_baseline(self.root, self.baseline), 1
        )

    def test_no_overwrite(self):
        with self.assertRaises(FileExistsError):
            create_baseline(self.root, self.baseline)


if __name__ == "__main__":
    unittest.main()