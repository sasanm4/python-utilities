"""Synthetic sample tests — no real user data."""
import sys
import unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from text_tools import slugify, extract_emails, dedupe_lines
from date_tools import normalize_date

class TestUtilities(unittest.TestCase):
    def test_slugify(self):
        self.assertEqual(slugify("Hello, World! 2026"), "hello-world-2026")
    def test_emails(self):
        self.assertEqual(extract_emails("Mail a@example.com or a@example.com"), ["a@example.com"])
    def test_dedupe(self):
        self.assertEqual(dedupe_lines("One\none\nTwo"), ["One", "Two"])
    def test_dates(self):
        self.assertEqual(normalize_date("26/12/2026"), "2026-12-26")
        self.assertEqual(normalize_date("Dec 26, 2026"), "2026-12-26")
    def test_bad_date(self):
        with self.assertRaises(ValueError):
            normalize_date("not a date")

if __name__ == "__main__":
    unittest.main()
