"""UAS v2.3 Pillar 2: Musical Accuracy Benchmark Suite.

Validates:
1. Tempo, BPM, and beat-subdivision grid alignment (8, 12, 14, 16, 18 syl/bar).
2. Breath and phrase-duration validation.
3. Pronunciation friction with geminate nasal whitelist and tempo awareness.
4. Theoretical vs real audio validation boundary enforcement.
5. Standard MIDI timing guide export for DAW arrangement.
"""

import unittest
import os
import tempfile

from uas.intelligence.prosody import AdvancedProsodyEngine
from uas.rap.flow import RapFlowAnalyzer
from uas.vocal.singability import VocalSingabilityEngine, VocalPersona
from uas.audio.interfaces import AudioAnalysisInterface, AudioInputRequiredError
from uas.audio.midi import MIDIExporter


class TestMusicalAccuracyV23(unittest.TestCase):

    def setUp(self):
        self.prosody = AdvancedProsodyEngine()
        self.rap_flow = RapFlowAnalyzer()
        self.vocal = VocalSingabilityEngine()
        self.midi_exporter = MIDIExporter()

    def test_beat_grid_timing_and_subdivisions(self):
        """Validate theoretical 92 BPM 4/4 grid subdivisions."""
        bpm = 92
        sec_per_beat = 60.0 / bpm
        sec_per_bar = sec_per_beat * 4.0
        # 1 bar = 2.6087 seconds (2608.7 ms)
        self.assertAlmostEqual(sec_per_bar, 2.6087, places=3)
        # 16th-note subdivision = 163.0 ms
        sec_16th = sec_per_beat / 4.0
        self.assertAlmostEqual(sec_16th, 0.1630, places=3)

        # Evaluate bars with different syllable densities
        bars = [
            "खाली पेट चिसो भुइँ",  # 6 syl (Slow half-time)
            "खाली पेट चिसो भुइँ कोठाभित्र धुवाँ",  # 11 syl (Laid-back)
            "खाली पेट चिसो भुइँ कोठाभित्र निसासिएको धुवाँ",  # 14 syl (Ideal Boom Bap)
            "खाली पेट चिसो भुइँ कोठाभित्र निसासिएको कालो धुवाँ यहाँ"  # 18 syl (Technical burst)
        ]
        res = self.rap_flow.analyze_verse_flow(bars, bpm=bpm, genre_key="boom_bap")
        self.assertEqual(res["total_bars"], 4)
        self.assertIn("bar_analyses", res)

    def test_breath_and_phrase_duration_validation(self):
        """Ensure extended phrases without breath gap trigger respiratory warnings."""
        short_line = "मेरो मनको धुन"
        long_line = "काठमाडौँको चिसो सडकमा हिँड्दै गर्दा सम्झिएँ मैले मेरा ती पुराना दिनहरू जब हामी सँगै थियौं र हाँस्थ्यौं"

        rep_short = self.vocal.evaluate_singability(short_line, persona=VocalPersona.SOLO)
        self.assertEqual(rep_short["breath_hazard_lines_count"], 0)

        rep_long = self.vocal.evaluate_singability(long_line, persona=VocalPersona.SOLO)
        self.assertGreaterEqual(rep_long["breath_hazard_lines_count"], 1)
        self.assertTrue(any("Extended phrase" in w for w in rep_long["warnings"]))

    def test_geminate_nasal_and_liquid_friction_whitelist(self):
        """Ensure geminate nasals (न्न) and liquid glides do not trigger false friction alarms."""
        geminate_line = "गर्दिनँ, खान्नँ, हुन्न नि त"
        harsh_line = "दृष्टान्तको प्रस्थान र द्वन्द्वको कष्ट"

        fric_gem = self.prosody.calculate_friction_index(geminate_line)
        fric_harsh = self.prosody.calculate_friction_index(harsh_line)

        # Geminates must have low-to-moderate friction (< 55), while harsh obstruents reach 100
        self.assertLess(fric_gem, 55.0)
        self.assertGreaterEqual(fric_harsh, 85.0)

    def test_audio_hardware_boundary_enforcement(self):
        """Verify that audio analysis raises AudioInputRequiredError when audio is missing."""
        # Universal AI Songwriter must never pretend to analyze audio without an actual file
        with self.assertRaises(AudioInputRequiredError):
            AudioAnalysisInterface.validate_audio_file("/nonexistent/studio/vocal_recording.wav")

    def test_midi_timing_guide_generation(self):
        """Verify pure-Python generation of DAW-compatible MIDI timing guide."""
        melody = [
            ("C4", 1.0),
            ("D4", 1.0),
            ("E4", 1.0),
            ("C4", 1.0)
        ]
        with tempfile.TemporaryDirectory() as tmpdir:
            out_file = os.path.join(tmpdir, "daw_guide.mid")
            path = self.midi_exporter.export_melody_to_file(melody, out_file, bpm=92)
            self.assertTrue(os.path.exists(path))
            self.assertGreater(os.path.getsize(path), 50)
            with open(path, "rb") as f:
                header = f.read(4)
                self.assertEqual(header, b"MThd")


if __name__ == "__main__":
    unittest.main()
