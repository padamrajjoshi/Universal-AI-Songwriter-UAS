"""Unit tests for UAS v2.2 Language Ratio Validator."""

import unittest
from uas.languages.ratio import LanguageRatioValidator, RatioMethod


class TestLanguageRatioValidator(unittest.TestCase):

    def setUp(self):
        self.validator = LanguageRatioValidator(primary_preference="nepali")

    def test_word_based_ratio_pure_nepali(self):
        lyrics = "खाली पेट चिसो भुइँ कोठाभित्र निसासिएको धुवाँ\nखल्ती रित्तो आँखा रातो आँसुको बगेन यहाँ कुवा"
        res = self.validator.validate_ratio(lyrics, method=RatioMethod.WORD)
        self.assertEqual(res["method"], "word")
        self.assertGreaterEqual(res["nepali_percentage"], 90.0)
        self.assertEqual(res["hindi_percentage"], 0.0)
        self.assertIn("word tokens", res["explanation"])

    def test_word_based_ratio_bilingual_nepali_hindi(self):
        lyrics = (
            "खाली पेट चिसो भुइँ कोठाभित्र निसासिएको धुवाँ\n"
            "मतलब की बस्ती थी हर चेहरा यहाँ नक़ाब ओढ़े था"
        )
        res = self.validator.validate_ratio(lyrics, method=RatioMethod.WORD)
        self.assertGreater(res["nepali_percentage"], 30.0)
        self.assertGreater(res["hindi_percentage"], 30.0)
        self.assertGreaterEqual(res["code_switch_points"], 1)

    def test_line_based_ratio(self):
        lyrics = (
            "खाली पेट चिसो भुइँ कोठाभित्र धुवाँ\n"
            "खल्ती रित्तो आँखा रातो आँसुको कुवा\n"
            "मतलब की बस्ती थी नक़ाब ओढ़े था\n"
            "पीठ में खंजर घोपा था"
        )
        res = self.validator.validate_ratio(lyrics, method=RatioMethod.LINE)
        self.assertEqual(res["method"], "line")
        self.assertEqual(res["total_lines"], 4)
        self.assertEqual(res["line_counts"]["nepali"], 2)
        self.assertEqual(res["line_counts"]["hindi"], 2)
        self.assertEqual(res["nepali_percentage"], 50.0)
        self.assertEqual(res["hindi_percentage"], 50.0)

    def test_bar_based_ratio(self):
        lyrics = (
            "Bar 1 line nepali\n"
            "Bar 2 line nepali\n"
            "Bar 3 line hindi\n"
            "Bar 4 line hindi"
        )
        # Using Nepali and Hindi words to verify
        lyrics = (
            "मेरो माया मुटुमा छ\n"
            "तिम्रो माया छातीमा छ\n"
            "दिल में दर्द होता है\n"
            "राख से उठे हैं हम"
        )
        res = self.validator.validate_ratio(lyrics, method=RatioMethod.BAR, lines_per_bar=1.0)
        self.assertEqual(res["method"], "bar")
        self.assertEqual(res["nepali_percentage"], 50.0)
        self.assertEqual(res["hindi_percentage"], 50.0)

    def test_ambiguous_word_reporting(self):
        lyrics = "सपना रात आँसु दिन"
        res = self.validator.validate_ratio(lyrics, method=RatioMethod.WORD)
        self.assertGreater(res["ambiguous_tokens_count"], 0)
        self.assertTrue(len(res["sample_ambiguous"]) > 0)


if __name__ == "__main__":
    unittest.main()
