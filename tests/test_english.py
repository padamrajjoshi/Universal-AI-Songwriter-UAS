"""Tests for English Linguistic & Rhyming Engine."""

import unittest
from uas.languages.english import EnglishLanguageModule


class TestEnglishLinguistics(unittest.TestCase):
    def setUp(self):
        self.mod = EnglishLanguageModule()

    def test_english_syllable_count(self):
        # Silent e
        self.assertEqual(self.mod.count_syllables("make"), 1)
        self.assertEqual(self.mod.count_syllables("hope"), 1)

        # -le ending
        self.assertEqual(self.mod.count_syllables("table"), 2)

        # -ed ending
        self.assertEqual(self.mod.count_syllables("walked"), 1)
        self.assertEqual(self.mod.count_syllables("wanted"), 2)

        # Full line
        line = "Standing in the dark watching shadows disappear"
        self.assertEqual(self.mod.count_syllables(line), 12)

    def test_english_rhymes(self):
        # Perfect Rhyme
        res = self.mod.check_rhyme("night", "bright")
        self.assertTrue(res["is_rhyme"])
        self.assertEqual(res["type"], "perfect_rhyme")

        # Slant Rhyme
        res_slant = self.mod.check_rhyme("time", "shine")
        self.assertTrue(res_slant["is_rhyme"])
        self.assertEqual(res_slant["type"], "slant_rhyme")


if __name__ == "__main__":
    unittest.main()
