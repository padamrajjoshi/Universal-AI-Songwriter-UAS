"""Unit tests for UAS v2.2 Roman Engine, Advanced Prosody, Grammar Validator, and Synonyms."""

import unittest
from uas.languages.roman import RomanTransliterationEngine
from uas.languages.grammar import GrammarAgreementValidator
from uas.intelligence.prosody import AdvancedProsodyEngine
from uas.intelligence.synonyms import AlternativeWordSuggester


class TestRomanProsodyGrammar(unittest.TestCase):

    def setUp(self):
        self.roman_engine = RomanTransliterationEngine()
        self.grammar_validator = GrammarAgreementValidator()
        self.prosody_engine = AdvancedProsodyEngine()
        self.synonyms_engine = AlternativeWordSuggester()

    def test_roman_language_detection(self):
        nep_text = "mero mutu maa timro maya chha"
        hin_text = "hum aag hain raakh se uthe hain"
        self.assertEqual(self.roman_engine.detect_roman_language(nep_text), "nepali_roman")
        self.assertEqual(self.roman_engine.detect_roman_language(hin_text), "hindi_roman")

    def test_roman_syllable_count(self):
        # "me-ro mu-tu maa tim-ro ma-ya chha" = 10 syllables
        syl = self.roman_engine.count_roman_syllables("mero mutu maa timro maya chha")
        self.assertIn(syl, (9, 10, 11))

    def test_nepali_grammar_agreement_detection(self):
        bad_line = "म घर गयो र तिमी जान्छ"
        report = self.grammar_validator.validate_lyrics(bad_line, language="nepali")
        self.assertEqual(report["status"], "FAIL")
        self.assertGreaterEqual(report["error_count"], 1)
        # Should flag 1st person 'म गयो'
        self.assertTrue(any("म" in iss["description"] for iss in report["issues"]))

    def test_hindi_grammar_agreement_detection(self):
        bad_line = "रात आया और चाँद निकली"
        report = self.grammar_validator.validate_lyrics(bad_line, language="hindi")
        self.assertEqual(report["status"], "FAIL")
        self.assertGreaterEqual(report["error_count"], 2)
        # Should flag 'रात आया' and 'चाँद निकली'
        descs = [iss["description"] for iss in report["issues"]]
        self.assertTrue(any("रात" in d for d in descs))
        self.assertTrue(any("चाँद" in d for d in descs))

    def test_schwa_deletion_in_prosody(self):
        # In Hindi, 'करना' written is 3 aksharas (ka-ra-naa), spoken is 2 (kar-naa)
        res = self.prosody_engine.analyze_line_prosody("करना", language="hindi", spoken_mode=True)
        self.assertEqual(res["written_aksharas"], 3)
        self.assertEqual(res["spoken_syllables"], 2)
        self.assertEqual(res["schwa_deleted_count"], 1)

    def test_friction_index(self):
        smooth_line = "मायालु तिम्रो मीठो भाका"
        harsh_line = "दृष्टान्तको प्रस्थान र द्वन्द्वको कष्ट"
        smooth_fric = self.prosody_engine.calculate_friction_index(smooth_line)
        harsh_fric = self.prosody_engine.calculate_friction_index(harsh_line)
        self.assertLess(smooth_fric, harsh_fric)
        self.assertGreaterEqual(harsh_fric, 50.0)

    def test_alternative_word_suggestions(self):
        # Look for 2-syllable synonyms of love in Nepali
        suggs = self.synonyms_engine.suggest_alternatives("love", target_syllables=2, language="nepali")
        self.assertTrue(len(suggs) > 0)
        self.assertTrue(any(s["word"] in ("माया", "पिरती") for s in suggs))
        self.assertEqual(suggs[0]["syllables"], 2)


if __name__ == "__main__":
    unittest.main()
