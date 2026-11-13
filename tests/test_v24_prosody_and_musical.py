"""Unit and regression tests for UAS v2.4 Prosody, Musical Calculations, and MIDI Validation.

Tests:
1. AdvancedProsodyEngine enriched line analysis (syllable estimate, pronunciation risk, breath requirement, suggested articulation, alternatives).
2. Exact musical math audit:
   - At 92 BPM 4/4: 1 beat = 0.6522s, 1 bar = 2.6087s, 6 bars = 15.652s, 4 seconds = ~1.53 bars (correction of previous error).
3. BreathControlEngine configurable max_continuous_seconds for beginner vs master vocalists.
4. Binary MIDI structural validation (SMF Format 0/1, PPQ 480, Lyric Meta 0x05, DAW notice).
5. BridgeHookStudio 5 Hook Archetypes across language modes.
"""

import unittest
import tempfile
import os

from uas.intelligence.prosody import AdvancedProsodyEngine
from uas.vocal.breathing import BreathControlEngine
from uas.audio.midi import MIDIExporter
from uas.workflow.bridge_hook import BridgeHookStudio
from uas.core.enums import LanguageMode


class TestV24ProsodyAndMusical(unittest.TestCase):

    def setUp(self):
        self.prosody = AdvancedProsodyEngine()
        self.breathing = BreathControlEngine()
        self.midi = MIDIExporter()
        self.hook_studio = BridgeHookStudio()

    def test_enriched_line_prosody_analysis(self):
        """Line analysis must include syllable_estimate, pronunciation_risk, breath_requirement, articulation, and alternatives."""
        line = "मायालु तिम्रो मीठो भाका"
        res = self.prosody.analyze_line_prosody(line, language="nepali", bpm=92)

        self.assertIn("syllable_estimate", res)
        self.assertIn("pronunciation_risk", res)
        self.assertIn("breath_requirement", res)
        self.assertIn("suggested_articulation", res)
        self.assertIn("alternative_words", res)

        # Smooth line should have LOW_RISK pronunciation risk
        self.assertEqual(res["pronunciation_risk"], "LOW_RISK")
        self.assertTrue(any(term in res["suggested_articulation"] for term in ("Legato", "Balanced")))
        self.assertGreater(len(res["alternative_words"]), 0)

    def test_harsh_consonant_pronunciation_risk(self):
        """Harsh consonant clusters must trigger GENUINE_DIFFICULTY risk and Staccato articulation."""
        harsh = "दृष्टान्तको प्रस्थान र द्वन्द्वको कष्ट"
        res = self.prosody.analyze_line_prosody(harsh, language="nepali", bpm=92)
        self.assertEqual(res["pronunciation_risk"], "GENUINE_DIFFICULTY")
        self.assertIn("Staccato", res["suggested_articulation"])

    def test_critical_musical_calculation_audit_92_bpm(self):
        """
        Critical Calculation Verification at 92 BPM in 4/4:
        - 1 beat = 60 / 92 = ~0.6522 seconds
        - 1 bar = 4 * (60 / 92) = ~2.6087 seconds
        - 6 bars = 6 * 2.6087 = ~15.6522 seconds
        - 4.0 seconds = 4.0 / 2.6087 = ~1.533 bars (NOT 6 bars!)
        """
        bpm = 92.0
        # From duration in seconds
        calc_from_sec = BreathControlEngine.calculate_exact_duration_and_bars(bpm, beats_per_bar=4, duration_sec=4.0)
        self.assertAlmostEqual(calc_from_sec["sec_per_beat"], 0.6522, places=3)
        self.assertAlmostEqual(calc_from_sec["sec_per_bar"], 2.6087, places=3)
        self.assertAlmostEqual(calc_from_sec["bars"], 1.53, places=2)

        # From bars
        calc_from_bars = BreathControlEngine.calculate_exact_duration_and_bars(bpm, beats_per_bar=4, bars=6.0)
        self.assertAlmostEqual(calc_from_bars["duration_sec"], 15.652, places=2)

        # Confirm 4.0s is NOT 6 bars
        self.assertNotEqual(calc_from_sec["bars"], 6.0)

    def test_configurable_continuous_phonation_limits(self):
        """Vocal hazard limits must be configurable based on singer training."""
        line = ["काठमाडौँको चिसो सडकमा हिँड्दै गर्दा सम्झिएँ पुराना दिनहरू"] # 25 syl, ~8.2s

        # Strict limit (4.0s) -> triggers hazard
        plan_default = self.breathing.plan_breathing_for_lines(line, tempo_bpm=92, max_continuous_seconds=4.0)
        self.assertIsNotNone(plan_default[0]["breath_hazard"])

        # Master singer limit (10.0s) -> duration is ~8.2s, which is well within 10.0s
        plan_pro = self.breathing.plan_breathing_for_lines(line, tempo_bpm=92, max_continuous_seconds=10.0)
        self.assertAlmostEqual(plan_pro[0]["approx_duration_sec"], 8.2, places=1)
        self.assertAlmostEqual(plan_pro[0]["approx_bars"], 3.13, places=1)

    def test_binary_midi_structural_validation(self):
        """Export a multi-track MIDI file and validate its binary structure with MIDIExporter."""
        melody = [("C4", 1.0, "माया"), ("D4", 1.0, "तिम्रो"), ("E4", 2.0, "छ")]
        chords = ["C", "Am", "F", "G"]

        with tempfile.TemporaryDirectory() as tmpdir:
            mid_file = os.path.join(tmpdir, "test_v24_full.mid")
            self.midi.export_full_arrangement(melody, chords, mid_file, bpm=92)
            self.assertTrue(os.path.exists(mid_file))

            val_res = self.midi.validate_midi_file(mid_file)
            self.assertEqual(val_res["status"], "PASS")
            self.assertEqual(val_res["format"], 1)
            self.assertEqual(val_res["tracks_count"], 3)
            self.assertEqual(val_res["ppq"], 480)
            self.assertAlmostEqual(val_res["tempo_bpm"], 92.0, delta=1.0)
            self.assertEqual(val_res["time_signature"], "4/4")
            self.assertGreater(val_res["total_notes"], 0)
            self.assertGreater(val_res["total_lyrics"], 0)
            self.assertEqual(
                val_res["daw_compatibility_status"],
                "MIDI STRUCTURE VALIDATED — EXTERNAL DAW IMPORT NOT VERIFIED"
            )

    def test_five_hook_archetypes_generation(self):
        """BridgeHookStudio must generate 5 distinct hook archetypes across language modes."""
        for mode in (LanguageMode.NEPALI, LanguageMode.HINDI, LanguageMode.ENGLISH, LanguageMode.NEPALI_HINDI):
            hooks = self.hook_studio.generate_hooks(concept="freedom", language_mode=mode)
            self.assertEqual(len(hooks), 5)
            archetype_names = [h.get("archetype") for h in hooks]
            self.assertIn("Melodic Anthem Hook", archetype_names)
            self.assertIn("Rhythmic Staccato Hook", archetype_names)
            self.assertIn("Conversational Raw Hook", archetype_names)
            self.assertIn("Call-and-Response Hook", archetype_names)
            self.assertIn("Minimalist Hypnotic Hook", archetype_names)


if __name__ == "__main__":
    unittest.main()
