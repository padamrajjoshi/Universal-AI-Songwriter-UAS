"""Tests for Word-Level Melody Mapping, Duration, and Word Stretching (v2.0)."""

import unittest
from uas.composition.melody_mapping import WordLevelMelodyMapper
from uas.composition.note_duration import NoteDurationEngine
from uas.composition.word_stretching import WordStretchingEngine


class TestCompositionAndMelody(unittest.TestCase):
    def setUp(self):
        self.mapper = WordLevelMelodyMapper()
        self.duration = NoteDurationEngine()
        self.stretching = WordStretchingEngine()

    def test_word_level_melody_table(self):
        line = "तिमी नै मेरो जीवन हौ"
        plan = self.mapper.map_line_melody(line, "C", "major", 90, "chorus")
        self.assertEqual(len(plan.units), 5)
        self.assertIn("Word / Phrase", plan.table_markdown)
        self.assertIn("Sa–Re–Ga", plan.table_markdown)
        self.assertGreater(plan.total_beats, 5.0)

    def test_word_stretching_vowels(self):
        # "माया" has long vowel आ (aa)
        stretch_maya = self.stretching.analyze_word_stretchability("माया")
        self.assertTrue(stretch_maya["can_stretch"])
        self.assertEqual(stretch_maya["recommended_stretch"], "मा— या")

        # English stretching
        stretch_night = self.stretching.analyze_word_stretchability("night")
        self.assertTrue(stretch_night["can_stretch"])


if __name__ == "__main__":
    unittest.main()
