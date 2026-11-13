"""Tests for Western Music Notation & Staff Visualizer in UAS v2.1."""

import unittest
from uas.notation.models import NotationNote, NotationMeasure, ClefType, DynamicMarking
from uas.notation.western.elements import WesternElements
from uas.notation.western.staff import StaffVisualizer


class TestWesternNotation(unittest.TestCase):

    def test_key_signatures(self):
        c_fifths, c_mode = WesternElements.get_key_fifths("C")
        self.assertEqual(c_fifths, 0)
        self.assertEqual(c_mode, "major")

        g_fifths, g_mode = WesternElements.get_key_fifths("G")
        self.assertEqual(g_fifths, 1)

        f_fifths, f_mode = WesternElements.get_key_fifths("F")
        self.assertEqual(f_fifths, -1)

        d_fifths, d_mode = WesternElements.get_key_fifths("D")
        self.assertEqual(d_fifths, 2)

    def test_clefs_and_glyphs(self):
        self.assertEqual(WesternElements.CLEF_GLYPHS[ClefType.TREBLE], "𝄞")
        self.assertEqual(WesternElements.CLEF_GLYPHS[ClefType.BASS], "𝄢")

    def test_ascii_staff_rendering(self):
        m1 = NotationMeasure(
            measure_number=1,
            notes=[
                NotationNote(pitch_western="C4", beats=1.0, lyric_word="Hear", dynamic=DynamicMarking.MF),
                NotationNote(pitch_western="E4", beats=1.0, lyric_word="the"),
                NotationNote(pitch_western="G4", beats=1.0, lyric_word="wind"),
                NotationNote(pitch_western="C5", beats=1.0, lyric_word="call"),
            ]
        )
        staff = StaffVisualizer.render_ascii_staff([m1], clef=ClefType.TREBLE, key="C", time_sig="4/4")
        self.assertIn("𝄞", staff)
        self.assertIn("C4", staff)
        self.assertIn("G4", staff)
        self.assertIn("Hear", staff)

    def test_abc_export(self):
        m1 = NotationMeasure(
            measure_number=1,
            notes=[
                NotationNote(pitch_western="C4", beats=1.0, lyric_word="Come"),
                NotationNote(pitch_western="E4", beats=1.0, lyric_word="with"),
                NotationNote(pitch_western="G4", beats=2.0, lyric_word="me"),
            ]
        )
        abc = StaffVisualizer.export_to_abc([m1], title="Mountain Call", key="C")
        self.assertIn("T:Mountain Call", abc)
        self.assertIn("K:C", abc)
        self.assertIn("C E G2", abc)
        self.assertIn("Come with me", abc)


if __name__ == "__main__":
    unittest.main()
