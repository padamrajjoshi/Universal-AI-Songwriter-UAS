"""Tests for Syllable and Matra Prosodic Intelligence."""

import unittest
from uas.intelligence.syllables import SyllableAnalyzer
from uas.core.enums import LanguageMode


class TestSyllableAnalyzer(unittest.TestCase):
    def setUp(self):
        self.analyzer = SyllableAnalyzer(LanguageMode.NEPALI)

    def test_isometric_meter_detection(self):
        # 4 balanced lines with nearly identical syllable counts
        lines = [
            "मेरो मनको बाँसुरीमा तिम्रो मीठो भाका",
            "सपनीमा आउँछ्यौ तिमी खोलेर दुई आँखा",
            "जुनेली यो रातमा तिम्रै मात्र छाया",
            "कति चोखो कति गहिरो हाम्रो यो त माया"
        ]
        res = self.analyzer.analyze_lines(lines, LanguageMode.NEPALI)
        self.assertGreater(res.rhythm_stability_score, 80.0)
        self.assertEqual(len(res.line_details), 4)

    def test_outlier_detection(self):
        lines = [
            "मेरो मनको बाँसुरीमा तिम्रो मीठो भाका",
            "तिमी",  # Extremely short outlier
            "जुनेली यो रातमा तिम्रै मात्र छाया",
        ]
        res = self.analyzer.analyze_lines(lines, LanguageMode.NEPALI)
        self.assertTrue(len(res.warnings) > 0)


if __name__ == "__main__":
    unittest.main()
