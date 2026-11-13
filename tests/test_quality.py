"""Tests for Quality Control Evaluation System."""

import unittest
from uas.quality.evaluator import QualityEvaluator
from uas.core.engine import SongwritingEngine
from uas.core.enums import LanguageMode, Genre


class TestQualityEvaluator(unittest.TestCase):
    def setUp(self):
        self.evaluator = QualityEvaluator()
        self.engine = SongwritingEngine()

    def test_complete_song_evaluation(self):
        song = self.engine.write_song("True love in Kathmandu", LanguageMode.NEPALI, Genre.ROMANTIC)
        quality = self.evaluator.evaluate_song(song)
        self.assertGreaterEqual(quality.overall_score, 80.0)
        self.assertEqual(quality.breakdown.total, quality.overall_score)
        self.assertTrue(len(quality.strengths) > 0)
        self.assertIn("A", quality.grade)


if __name__ == "__main__":
    unittest.main()
