"""Tests for Indian Classical Notation (Bhatkhande, Paluskar, Modern, TaalGrid) in UAS v2.1."""

import unittest
from uas.notation.models import NotationNote, NotationMeasure, Octave
from uas.notation.indian.bhatkhande import BhatkhandeEngine
from uas.notation.indian.paluskar import PaluskarEngine
from uas.notation.indian.modern import ModernSargamEngine
from uas.notation.indian.taal_grid import TaalGridEngine


class TestIndianNotationEngines(unittest.TestCase):

    def test_bhatkhande_token_parsing(self):
        # Shuddha
        n1 = BhatkhandeEngine.parse_token("सा")
        self.assertEqual(n1.pitch_sargam, "Sa")
        self.assertEqual(n1.midi_number, 60)

        # Komal Re
        n2 = BhatkhandeEngine.parse_token("रे॒")
        self.assertEqual(n2.pitch_sargam, "re")
        self.assertEqual(n2.midi_number, 61)

        # Tivra Ma
        n3 = BhatkhandeEngine.parse_token("म॑")
        self.assertEqual(n3.pitch_sargam, "ma'")
        self.assertEqual(n3.midi_number, 66)

        # Taar Sa
        n4 = BhatkhandeEngine.parse_token("सा॑")
        self.assertEqual(n4.octave, Octave.TAAR)
        self.assertEqual(n4.midi_number, 72)

        # Mandra Pa
        n5 = BhatkhandeEngine.parse_token(".P")
        self.assertEqual(n5.octave, Octave.MANDRA)
        self.assertEqual(n5.midi_number, 55)

        # Avagraha
        n6 = BhatkhandeEngine.parse_token("ऽ")
        self.assertTrue(n6.is_rest)

    def test_bhatkhande_score_rendering(self):
        m1 = NotationMeasure(
            measure_number=1,
            taal_marker="X",
            bol="धा गे ना ती",
            notes=[
                NotationNote(pitch_sargam="Sa", lyric_word="तिमी"),
                NotationNote(pitch_sargam="Re", lyric_word="नै"),
                NotationNote(pitch_sargam="Ga", lyric_word="मेरो"),
                NotationNote(pitch_sargam="Ma", lyric_word="माया"),
            ]
        )
        rendered = BhatkhandeEngine.render_bhatkhande_score([m1], taal_name="Keharwa", use_devanagari=True)
        self.assertIn("Keharwa", rendered)
        self.assertIn("सा", rendered)
        self.assertIn("तिमी", rendered)
        self.assertIn("धा गे ना ती", rendered)

    def test_paluskar_token_parsing_and_rendering(self):
        # Paluskar Komal Ga
        p1 = PaluskarEngine.parse_token("\\G")
        self.assertEqual(p1.pitch_sargam, "ga")

        # Paluskar Tivra Ma Taar
        p2 = PaluskarEngine.parse_token("/M|")
        self.assertEqual(p2.pitch_sargam, "ma'")
        self.assertEqual(p2.octave, Octave.TAAR)

        # Paluskar quarter matra
        p3 = PaluskarEngine.parse_token("S+")
        self.assertEqual(p3.beats, 0.25)

        # Rendering
        rend = PaluskarEngine.render_swara("re", Octave.MADHYA, beats=0.5)
        self.assertEqual(rend, "\\Re⌒")

    def test_modern_sargam_roundtrip(self):
        sargam_str = "Sa Re Ga Ma Pa Dha Ni Sa'"
        notes = ModernSargamEngine.parse_sargam_string(sargam_str)
        self.assertEqual(len(notes), 8)
        self.assertEqual(notes[0].pitch_sargam, "Sa")
        self.assertEqual(notes[-1].octave, Octave.TAAR)

        dev_rendered = ModernSargamEngine.render_devanagari("re", Octave.MADHYA)
        self.assertEqual(dev_rendered, "रे॒")

    def test_taal_grid_generation(self):
        m1 = NotationMeasure(
            measure_number=1,
            notes=[
                NotationNote(pitch_sargam="Sa", lyric_word="तिमी"),
                NotationNote(pitch_sargam="Re", lyric_word="नै"),
                NotationNote(pitch_sargam="Ga", lyric_word="मेरो"),
                NotationNote(pitch_sargam="Ma", lyric_word="माया"),
                NotationNote(pitch_sargam="Pa", lyric_word="हो"),
                NotationNote(pitch_sargam="Dha", lyric_word="संसार"),
                NotationNote(pitch_sargam="Ni", lyric_word="भरी"),
                NotationNote(pitch_sargam="Sa", octave=Octave.TAAR, lyric_word="को"),
            ]
        )
        grid = TaalGridEngine.generate_taal_sheet("Keharwa", [m1])
        self.assertIn("Keharwa", grid)
        self.assertIn("मात्रा", grid)
        self.assertIn("चिह्न", grid)
        self.assertIn("ठेका बोल", grid)
        self.assertIn("धा", grid)


if __name__ == "__main__":
    unittest.main()
