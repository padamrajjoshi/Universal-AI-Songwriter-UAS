"""Tests for Music Theory, Western Scales, and Indian Ragas (v2.0)."""

import unittest
from uas.music.theory import MusicTheory
from uas.music.scales import ScaleEngine


class TestMusicTheoryAndScales(unittest.TestCase):
    def setUp(self):
        self.theory = MusicTheory()
        self.engine = ScaleEngine()

    def test_note_midi_and_frequency(self):
        # Middle C (C4) = 60
        self.assertEqual(MusicTheory.note_to_midi("C4"), 60)
        # Concert A (A4) = 69, 440 Hz
        self.assertEqual(MusicTheory.note_to_midi("A4"), 69)
        self.assertEqual(MusicTheory.midi_to_frequency(69), 440.0)
        self.assertEqual(MusicTheory.midi_to_note(60), "C4")

    def test_sargam_to_western(self):
        # In Key of C: Sa=C, Ga=E, Pa=G
        self.assertEqual(MusicTheory.sargam_to_western("Sa", "C"), "C")
        self.assertEqual(MusicTheory.sargam_to_western("Ga", "C"), "E")
        self.assertEqual(MusicTheory.sargam_to_western("Pa", "C"), "G")

    def test_scale_notes_generation(self):
        c_major = self.engine.get_scale_notes("C", "major")
        self.assertEqual(c_major, ["C", "D", "E", "F", "G", "A", "B"])

        a_minor = self.engine.get_scale_notes("A", "natural_minor")
        self.assertEqual(a_minor, ["A", "B", "C", "D", "E", "F", "G"])

    def test_raga_metadata(self):
        yaman = ScaleEngine.INDIAN_RAGAS["yaman"]
        self.assertEqual(yaman["thaat"], "Kalyan")
        self.assertEqual(yaman["vadi"], "Ga")
        self.assertEqual(yaman["samvadi"], "Ni")

    def test_scale_recommendation_for_voice(self):
        rec_male = self.engine.recommend_scale_and_key("romantic", "baritone")
        self.assertIn("Major", rec_male["recommended_key"])
        self.assertIn("Yaman", rec_male["indian_raga"]["name"])

        rec_female = self.engine.recommend_scale_and_key("heartbreak", "soprano")
        self.assertIn("G Minor", rec_female["recommended_key"])
        self.assertIn("Shivaranjani", rec_female["indian_raga"]["name"])


if __name__ == "__main__":
    unittest.main()
