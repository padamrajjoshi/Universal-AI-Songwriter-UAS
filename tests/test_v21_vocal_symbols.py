"""Tests for Modern Vocal Symbols & Bracketed Tags in UAS v2.1."""

import unittest
from uas.notation.models import VocalTechnique, BreathMark, Ornament, NotationNote
from uas.notation.vocal.symbols import VocalSymbolParser


class TestVocalSymbols(unittest.TestCase):

    def test_bracketed_tag_parsing(self):
        line = "[CHEST] तिम्रो [MEEND] मायाले [BREATH] [MIX] [BELT] ब्युँझायो—"
        parsed = VocalSymbolParser.parse_vocal_line(line)

        self.assertIn(VocalTechnique.CHEST, parsed["techniques"])
        self.assertIn(VocalTechnique.MIX, parsed["techniques"])
        self.assertIn(VocalTechnique.BELT, parsed["techniques"])
        self.assertIn(Ornament.MEEND, parsed["ornaments"])
        self.assertIn(BreathMark.BREATH, parsed["breaths"])
        self.assertTrue(parsed["has_vowel_extension"])
        self.assertEqual(parsed["clean_lyrics"], "तिम्रो मायाले ब्युँझायो—")

    def test_inline_scoop_and_fall(self):
        line = "/soaring high\\"
        parsed = VocalSymbolParser.parse_vocal_line(line)
        self.assertIn(Ornament.SCOOP, parsed["ornaments"])
        self.assertIn(Ornament.FALL_OFF, parsed["ornaments"])
        self.assertEqual(parsed["clean_lyrics"], "soaring high")

    def test_format_vocal_score_line(self):
        note = NotationNote(
            pitch_western="A4",
            lyric_word="Shine",
            vocal_techniques=[VocalTechnique.BELT],
            ornaments=[Ornament.VIBRATO],
            breath=BreathMark.QUICK_BREATH
        )
        formatted = VocalSymbolParser.format_vocal_score_line(note)
        self.assertIn("[BELT]", formatted)
        self.assertIn("[VIBRATO]", formatted)
        self.assertIn("[QUICK_BREATH]", formatted)
        self.assertIn("Shine", formatted)


if __name__ == "__main__":
    unittest.main()
