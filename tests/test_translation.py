"""Tests for Musical and Poetic Translation Engine."""

import unittest
from uas.workflow.translation import MusicalTranslationEngine


class TestMusicalTranslation(unittest.TestCase):
    def setUp(self):
        self.engine = MusicalTranslationEngine()

    def test_nepali_to_english_musical_adaptation(self):
        text = "मेरो मनको बाँसुरीमा तिम्रो मीठो भाका\nजुनेली यो रातमा"
        res = self.engine.translate_lyrics(text, "nepali", "english")
        self.assertIn("flute", res.poetic_translation.lower())
        self.assertGreaterEqual(res.rhythm_preservation_score, 70.0)


if __name__ == "__main__":
    unittest.main()
