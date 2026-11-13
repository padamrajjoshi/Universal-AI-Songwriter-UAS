"""Tests for Nepali Linguistic & Prosodic Engine."""

import unittest
from uas.languages.nepali import NepaliLanguageModule
from uas.core.enums import Genre


class TestNepaliLinguistics(unittest.TestCase):
    def setUp(self):
        self.mod = NepaliLanguageModule()

    def test_nepali_syllable_count(self):
        # "माया" = मा (1) या (1) = 2 syllables
        self.assertEqual(self.mod.count_syllables("माया"), 2)

        # "मन" = म (1) न (1) = 2 syllables
        self.assertEqual(self.mod.count_syllables("मन"), 2)

        # Line: "मेरो मनको बाँसुरीमा तिम्रो मीठो भाका"
        count = self.mod.count_syllables("मेरो मनको बाँसुरीमा तिम्रो मीठो भाका")
        self.assertGreaterEqual(count, 14)
        self.assertLessEqual(count, 16)

    def test_nepali_matra_calculation(self):
        # "माया" = मा (2) + या (2) = 4 matras
        self.assertEqual(self.mod.calculate_matras("माया"), 4)

        # "मन" = म (1) + न (1) = 2 matras
        self.assertEqual(self.mod.calculate_matras("मन"), 2)

    def test_nepali_tukbandi_rhymes(self):
        # Perfect Tukbandi
        res = self.mod.check_rhyme("माया", "छाया")
        self.assertTrue(res["is_rhyme"])
        self.assertIn(res["type"], ("perfect_tukbandi", "vowel_assonance"))

        # Non-rhyme
        res2 = self.mod.check_rhyme("माया", "घर")
        self.assertFalse(res2["is_rhyme"])

    def test_hindi_intrusion_detection(self):
        # Should flag "दिल" in pure Nepali mode
        issues = self.mod.analyze_pronunciation("मेरो दिल रोयो आज")
        self.assertTrue(any(i.phrase == "दिल" for i in issues))


if __name__ == "__main__":
    unittest.main()
