"""Tests for Bilingual & Multilingual Orchestration Engine."""

import unittest
from uas.languages.bilingual import BilingualLanguageModule
from uas.core.enums import LanguageMode


class TestBilingualLinguistics(unittest.TestCase):
    def setUp(self):
        self.bi_ne_en = BilingualLanguageModule(LanguageMode.NEPALI_ENGLISH)
        self.bi_hi_en = BilingualLanguageModule(LanguageMode.HINDI_ENGLISH)
        self.tri = BilingualLanguageModule(LanguageMode.TRILINGUAL)

    def test_script_detection(self):
        self.assertEqual(self.bi_ne_en.detect_word_language("माया"), "nepali")
        self.assertEqual(self.bi_ne_en.detect_word_language("forever"), "english")
        self.assertEqual(self.bi_hi_en.detect_word_language("प्यार"), "hindi")

    def test_bilingual_syllable_count(self):
        # "मेरो माया in my heart"
        # मे (1) रो (1) मा (1) या (1) in (1) my (1) heart (1) = 7 syllables
        line = "मेरो माया in my heart"
        count = self.bi_ne_en.count_syllables(line)
        self.assertEqual(count, 7)

    def test_trilingual_syllable_count(self):
        line = "माया प्यार and forever"
        # माया (2) + प्यार (2) + and (1) + forever (3) = 8
        count = self.tri.count_syllables(line)
        self.assertEqual(count, 8)


if __name__ == "__main__":
    unittest.main()
