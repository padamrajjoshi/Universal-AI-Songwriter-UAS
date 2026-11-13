"""Tests for Vocal Registers, Resonance, Breathing, Dynamics, and Range Analysis (v2.0)."""

import unittest
from uas.vocal.registers import VocalRegisterEngine
from uas.vocal.resonance import VocalResonanceEngine
from uas.vocal.breathing import BreathControlEngine
from uas.vocal.dynamics import VocalDynamicsEngine
from uas.vocal.ornamentation import OrnamentationEngine
from uas.vocal.range_analysis import VocalRangeAnalyzer


class TestVocalIntelligence(unittest.TestCase):
    def setUp(self):
        self.registers = VocalRegisterEngine()
        self.resonance = VocalResonanceEngine()
        self.breathing = BreathControlEngine()
        self.dynamics = VocalDynamicsEngine()
        self.ornaments = OrnamentationEngine()
        self.range_analyzer = VocalRangeAnalyzer()

    def test_register_section_mapping(self):
        reg_map = self.registers.get_register_map_for_song()
        self.assertIn("Mixed Voice", reg_map["Chorus"]["recommended_register"])
        self.assertIn("Chest Voice", reg_map["Verse 1"]["recommended_register"])

    def test_vowel_modification(self):
        tips = self.resonance.get_vowel_modification_tips()
        self.assertIn("vocal folds", tips["pedagogical_rule"])
        self.assertIn("A (आ / aa)", tips["vowel_modifications"])

    def test_breath_management_planning(self):
        lines = [
            "मेरो मनको बाँसुरीमा तिम्रो मीठो भाका",
            "तिमी नै मेरो जीवन हौ तिमी नै मेरो मायाको संसार सारा अधुरो यो यात्राको बाटोमा"
        ]
        res = self.breathing.plan_breathing_for_lines(lines)
        self.assertEqual(len(res), 2)
        self.assertIn("[LONG BREATH]", res[0]["tagged_line"])
        # Second line is long (>16 syllables) so it should trigger a breath warning
        self.assertIsNotNone(res[1]["breath_hazard"])

    def test_vocal_range_transposition(self):
        # A song from C3 to G5 for a Baritone (max comfort ~F4)
        eval_res = self.range_analyzer.evaluate_song_range_compatibility("C3", "G5", "baritone")
        self.assertFalse(eval_res["fits_comfortably"])
        self.assertLess(eval_res["recommended_transposition_semitones"], 0)


if __name__ == "__main__":
    unittest.main()
