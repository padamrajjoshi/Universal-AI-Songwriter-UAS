"""Tests for Hindi Linguistic, Bollywood & Ghazal Engine."""

import unittest
from uas.languages.hindi import HindiLanguageModule


class TestHindiLinguistics(unittest.TestCase):
    def setUp(self):
        self.mod = HindiLanguageModule()

    def test_hindi_syllable_count(self):
        # "दीवाना" = दी (1) + वा (1) + ना (1) = 3 syllables
        self.assertEqual(self.mod.count_syllables("दीवाना"), 3)

        # "धड़कन" = ध (1) + ड़ (1) + क (1) + न (1) = 4 syllables
        self.assertEqual(self.mod.count_syllables("धड़कन"), 4)

    def test_hindi_matra_calculation(self):
        # "दीवाना" = दी (2) + वा (2) + ना (2) = 6 matras
        self.assertEqual(self.mod.calculate_matras("दीवाना"), 6)

    def test_hindi_tukbandi_rhymes(self):
        res = self.mod.check_rhyme("दीवाना", "फ़साना")
        self.assertTrue(res["is_rhyme"])
        self.assertEqual(res["type"], "perfect_tukbandi_qafiya")

    def test_qafiya_and_radeef_extraction(self):
        line1 = "दिल से जो बात निकलती है असर रखती है"
        line2 = "पर नहीं ताक़त-ए-परवाज़ मगर रखती है"
        qafiya, radeef = self.mod.extract_qafiya_and_radeef(line1, line2)
        self.assertIn("रखती है", radeef)
        self.assertIn("असर", qafiya)
        self.assertIn("मगर", qafiya)


if __name__ == "__main__":
    unittest.main()
