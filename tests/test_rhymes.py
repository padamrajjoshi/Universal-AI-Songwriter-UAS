"""Tests for Rhyme Scheme and Tukbandi Engine."""

import unittest
from uas.intelligence.rhymes import RhymeEngine
from uas.core.enums import LanguageMode


class TestRhymeEngine(unittest.TestCase):
    def setUp(self):
        self.engine = RhymeEngine(LanguageMode.ENGLISH)

    def test_aabb_scheme_detection(self):
        lines = [
            "We walked together through the night",
            "Underneath the pale moonlight",
            "The wind was blowing through the trees",
            "Dancing softly in the breeze"
        ]
        res = self.engine.analyze_stanza_rhymes(lines, LanguageMode.ENGLISH)
        self.assertEqual(res.detected_scheme, "AABB")
        self.assertEqual(len(res.rhyme_pairs), 2)

    def test_nepali_rhyme_family_lookup(self):
        rhyme_engine_ne = RhymeEngine(LanguageMode.NEPALI)
        rhymes = rhyme_engine_ne.find_rhymes_for_word("माया", LanguageMode.NEPALI)
        self.assertTrue(len(rhymes) > 0)
        self.assertIn("छाया (Chhaya)", rhymes)


if __name__ == "__main__":
    unittest.main()
