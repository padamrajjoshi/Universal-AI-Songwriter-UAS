"""Tests for Lyric Improvement Studio (Preservation of Original Meaning)."""

import unittest
from uas.workflow.improvement import LyricImprovementStudio
from uas.core.enums import LanguageMode, ImprovementType


class TestLyricImprovement(unittest.TestCase):
    def setUp(self):
        self.studio = LyricImprovementStudio()

    def test_original_intent_preservation(self):
        raw = "म तिमीलाइ धेरै माया गर्छु\nतिम्रो साथ म कहिल्यै छोड्दिन"
        res = self.studio.improve_lyrics(
            raw,
            [ImprovementType.GRAMMAR_CORRECTION, ImprovementType.POETIC_ENHANCEMENT],
            LanguageMode.NEPALI
        )
        self.assertIn("तिमीलाई", res.improved_lyrics)
        self.assertTrue(len(res.explanations) > 0)
        self.assertIn("Preserved", res.preserved_poetic_essence)


if __name__ == "__main__":
    unittest.main()
