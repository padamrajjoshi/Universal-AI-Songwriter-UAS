"""Tests for the 10 Interactive Music Creation Workflows (Mode A to Mode J) in UAS v2.0."""

import unittest
from uas.core.engine import SongwritingEngine


class TestInteractiveWorkflows(unittest.TestCase):
    def setUp(self):
        self.engine = SongwritingEngine()

    def test_workflow_mode_a_lyrics_only(self):
        res = self.engine.execute_interactive_workflow("MODE A", idea="Summer breeze")
        self.assertEqual(res["workflow"], "MODE A: Lyrics Only")
        self.assertIn("song", res)

    def test_workflow_mode_b_genre_recommendation(self):
        res = self.engine.execute_interactive_workflow("MODE B", idea="Deep spiritual prayer at dawn")
        self.assertEqual(res["workflow"], "MODE B: Lyrics + Genre Recommendation")
        self.assertIn("Devotional", res["genre_recommendation"].primary_genre)

    def test_workflow_mode_c_melody_direction(self):
        res = self.engine.execute_interactive_workflow("MODE C", line="तिमी नै मेरो जीवन हौ")
        self.assertEqual(res["workflow"], "MODE C: Lyrics + Melody Direction")
        self.assertTrue(len(res["melody_plan"].units) > 0)

    def test_workflow_mode_d_chord_progression(self):
        res = self.engine.execute_interactive_workflow("MODE D", key="G", mood="heartbreak")
        self.assertEqual(res["workflow"], "MODE D: Lyrics + Chord Progression")
        self.assertIn("sections", res["chord_sheet"])

    def test_workflow_mode_e_vocal_direction(self):
        res = self.engine.execute_interactive_workflow("MODE E", lyrics="Line 1\nLine 2")
        self.assertEqual(res["workflow"], "MODE E: Lyrics + Complete Vocal Direction")
        self.assertIn("breath_management", res)

    def test_workflow_mode_f_complete_composition(self):
        res = self.engine.execute_interactive_workflow("MODE F", idea="Himalayan love")
        self.assertEqual(res["workflow"], "MODE F: Complete Song Composition")
        self.assertIn("scale_and_key", res)

    def test_workflow_mode_g_music_production_sheet(self):
        res = self.engine.execute_interactive_workflow("MODE G", idea="Mountain festival")
        self.assertEqual(res["workflow"], "MODE G: Professional Music Production Sheet")
        self.assertIn("30. AI PRODUCTION PROMPT", res["music_direction_sheet"])

    def test_workflow_mode_h_vocal_training(self):
        res = self.engine.execute_interactive_workflow("MODE H", singer_voice_type="tenor")
        self.assertEqual(res["workflow"], "MODE H: Vocal Training and Performance Guidance")
        self.assertIn("warmup_exercises", res)

    def test_workflow_mode_i_song_analysis(self):
        res = self.engine.execute_interactive_workflow("MODE I", lyrics="Line one\nLine two")
        self.assertEqual(res["workflow"], "MODE I: Existing Song Analysis")
        self.assertIn("syllable_analysis", res["analysis"])

    def test_workflow_mode_j_suno_udio_prep(self):
        res = self.engine.execute_interactive_workflow("MODE J", idea="Neon city lights")
        self.assertEqual(res["workflow"], "MODE J: Suno/Udio Music Generation Preparation")
        self.assertIn("suno", res["prompts"])


if __name__ == "__main__":
    unittest.main()
