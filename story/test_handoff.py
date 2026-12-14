"""Tests for the cheap hand-off amendment."""

import tempfile
import unittest
from pathlib import Path

from .handoff import build_architect, build_comic, build_sidedish, card, save


class HandoffTests(unittest.TestCase):
    def test_comic_is_small_and_cards_are_verbatim(self):
        content = build_comic()
        self.assertLessEqual(len(content), 12000)
        for name in ["NIR", "Q4", "SEEKER", "THE ARCHITECT"]:
            self.assertIn(card(name), content)
        self.assertNotIn("# SILVER TONGUE - THE BIBLE", content)
        self.assertNotIn("{{ALL PARTS}}", content)

    def test_sidedish_is_small(self):
        self.assertLessEqual(len(build_sidedish()), 5000)

    def test_architect_is_small_and_trimmed(self):
        content = build_architect()
        self.assertLessEqual(len(content), 30000)
        self.assertEqual(content.count("FULL RUN"), 1)
        self.assertIn("m0010 —", content)
        self.assertNotIn("m0011 —", content)
        self.assertNotIn("# SILVER TONGUE - THE BIBLE", content)

    def test_oversize_is_refused(self):
        with tempfile.TemporaryDirectory() as directory:
            output = Path(directory) / "too-big.txt"
            with self.assertRaises(ValueError):
                save("sidedish", "x" * 5001, output)
            self.assertFalse(output.exists())


if __name__ == "__main__":
    unittest.main()
