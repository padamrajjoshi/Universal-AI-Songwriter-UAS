"""Tests for Instrumentation, 30-Point Sheet, Multi-Persona Prompts, and MIDI (v2.0)."""

import unittest
import os
from uas.production.instrumentation import InstrumentationEngine
from uas.production.arrangement_sheet import MusicDirectionReportGenerator
from uas.production.suno_udio import AdvancedAIPromptEngine
from uas.audio.midi import MIDIExporter
from uas.audio.interfaces import AudioInputRequiredError
from uas.audio.pitch_detection import AudioPitchAnalyzer
from uas.core.engine import SongwritingEngine
from uas.core.enums import LanguageMode, Genre


class TestProductionAndAudio(unittest.TestCase):
    def setUp(self):
        self.engine = SongwritingEngine()
        self.inst = InstrumentationEngine()
        self.report_gen = MusicDirectionReportGenerator()
        self.prompts = AdvancedAIPromptEngine()
        self.pitch = AudioPitchAnalyzer()

    def test_instrumentation_recommendation(self):
        res = self.inst.recommend_instrumentation_lineup("nepali folk", "nepali")
        names = [i["name"] for i in res["core_instruments"]]
        self.assertTrue(any("Madal" in n for n in names))

    def test_30_point_music_direction_report(self):
        song = self.engine.write_song("Stars above Pokhara", LanguageMode.NEPALI, Genre.ROMANTIC)
        sheet = self.report_gen.generate_30_point_report(song)
        self.assertIn("1.  SONG TITLE:", sheet)
        self.assertIn("30. AI PRODUCTION PROMPT", sheet)
        self.assertIn("[EXACT DATA]", sheet)
        self.assertIn("[RECOMMENDATION]", sheet)

    def test_multi_persona_prompts(self):
        song = self.engine.write_song("Kathmandu rain", LanguageMode.NEPALI, Genre.POP)
        p = self.prompts.generate_suno_package(song)
        self.assertIn("style_of_music_prompt", p)
        self.assertIn("lyrics_box_content", p)

    def test_pure_python_midi_generation(self):
        out_path = "/tmp/test_uas_v2_chords.mid"
        path = MIDIExporter.export_chords_to_file(["C", "G", "Am", "F"], out_path, 100)
        self.assertTrue(os.path.exists(path))
        self.assertGreater(os.path.getsize(path), 50)

    def test_audio_interface_integrity(self):
        # Calling audio analysis on non-existent file must raise AudioInputRequiredError
        with self.assertRaises(AudioInputRequiredError):
            self.pitch.detect_pitch_and_tessitura("non_existent_recording.wav")


if __name__ == "__main__":
    unittest.main()
