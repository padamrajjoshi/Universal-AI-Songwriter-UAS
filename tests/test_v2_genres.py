"""Tests for Advanced Genre Intelligence and Recommendation Engine (v2.0)."""

import unittest
from uas.music.genres import GenreIntelligenceEngine
from uas.core.enums import LanguageMode


class TestGenreIntelligence(unittest.TestCase):
    def setUp(self):
        self.engine = GenreIntelligenceEngine()

    def test_sad_heartbreak_recommendation_nepali(self):
        idea = "आँसुको बगरमा एक्लो मन र विरहको पीडा"
        rec = self.engine.recommend_genres(idea, LanguageMode.NEPALI)
        self.assertIn("Adhunik Nepali", rec.primary_genre)
        self.assertEqual(len(rec.top_five_genres), 5)
        self.assertIsNotNone(rec.recommended_fusion)
        self.assertTrue(len(rec.incompatible_genres) > 0)
        self.assertIn("EDM", rec.incompatible_genres[0]["genre"])

    def test_devotional_recommendation_hindi(self):
        idea = "प्रभु के चरणों में प्रार्थना और भक्ति"
        rec = self.engine.recommend_genres(idea, LanguageMode.HINDI)
        self.assertIn("Devotional", rec.primary_genre)

    def test_folk_mountain_recommendation(self):
        idea = "डाँडाकाँडा र देउरालीको छहारीमा मादलको ताल"
        rec = self.engine.recommend_genres(idea, LanguageMode.NEPALI)
        self.assertIn("Folk", rec.primary_genre)
        self.assertIn("Folk", rec.recommended_fusion)


if __name__ == "__main__":
    unittest.main()
