"""Tests for Edge Cases, Malformed Inputs, and Fault Tolerance."""

import unittest
from uas.core.engine import SongwritingEngine
from uas.languages import get_language_module
from uas.core.enums import LanguageMode, Genre, ImprovementType


class TestEdgeCases(unittest.TestCase):
    def setUp(self):
        self.engine = SongwritingEngine()

    def test_empty_string_syllables(self):
        ne = get_language_module(LanguageMode.NEPALI)
        self.assertEqual(ne.count_syllables(""), 0)
        self.assertEqual(ne.calculate_matras(""), 0)

    def test_punctuation_only(self):
        en = get_language_module(LanguageMode.ENGLISH)
        self.assertEqual(en.count_syllables("... ,,, ??? !!!"), 0)

    def test_extreme_line_length(self):
        long_line = "माया " * 100
        ne = get_language_module(LanguageMode.NEPALI)
        count = ne.count_syllables(long_line)
        self.assertEqual(count, 200)

    def test_empty_lyrics_improvement(self):
        res = self.engine.improve_lyrics("", [ImprovementType.GRAMMAR_CORRECTION])
        self.assertEqual(res.original_lyrics, "")

    def test_empty_translation(self):
        res = self.engine.translate_poetically("", "nepali", "english")
        self.assertEqual(res.original_text, "")


if __name__ == "__main__":
    unittest.main()
