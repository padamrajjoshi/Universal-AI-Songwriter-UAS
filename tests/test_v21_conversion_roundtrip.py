"""Tests for Cross-Notation Conversion and Round-Trip Preservation in UAS v2.1."""

import unittest
from uas.notation.models import Octave, NotationNote
from uas.notation.converter import NotationConverter


class TestNotationConverter(unittest.TestCase):

    def test_sargam_to_western_in_c(self):
        # Key of C
        self.assertEqual(NotationConverter.sargam_to_western("Sa", "C", Octave.MADHYA), "C4")
        self.assertEqual(NotationConverter.sargam_to_western("Re", "C", Octave.MADHYA), "D4")
        self.assertEqual(NotationConverter.sargam_to_western("re", "C", Octave.MADHYA), "C#4")
        self.assertEqual(NotationConverter.sargam_to_western("ga", "C", Octave.MADHYA), "D#4")
        self.assertEqual(NotationConverter.sargam_to_western("Ga", "C", Octave.MADHYA), "E4")
        self.assertEqual(NotationConverter.sargam_to_western("Ma", "C", Octave.MADHYA), "F4")
        self.assertEqual(NotationConverter.sargam_to_western("ma'", "C", Octave.MADHYA), "F#4")
        self.assertEqual(NotationConverter.sargam_to_western("Pa", "C", Octave.MADHYA), "G4")
        self.assertEqual(NotationConverter.sargam_to_western("Sa", "C", Octave.TAAR), "C5")
        self.assertEqual(NotationConverter.sargam_to_western("Pa", "C", Octave.MANDRA), "G3")

    def test_sargam_to_western_in_d(self):
        # Key of D (Sa = D4)
        self.assertEqual(NotationConverter.sargam_to_western("Sa", "D", Octave.MADHYA), "D4")
        self.assertEqual(NotationConverter.sargam_to_western("Re", "D", Octave.MADHYA), "E4")
        self.assertEqual(NotationConverter.sargam_to_western("Ga", "D", Octave.MADHYA), "F#4")
        self.assertEqual(NotationConverter.sargam_to_western("Pa", "D", Octave.MADHYA), "A4")

    def test_western_to_sargam_in_c(self):
        sw, oct_e = NotationConverter.western_to_sargam("C4", "C")
        self.assertEqual(sw, "Sa")
        self.assertEqual(oct_e, Octave.MADHYA)

        sw2, oct_e2 = NotationConverter.western_to_sargam("G4", "C")
        self.assertEqual(sw2, "Pa")

        sw3, oct_e3 = NotationConverter.western_to_sargam("C5", "C")
        self.assertEqual(sw3, "Sa")
        self.assertEqual(oct_e3, Octave.TAAR)

    def test_midi_sargam_roundtrip(self):
        # Middle C (60)
        sw, oct_e = NotationConverter.midi_to_sargam(60, "C")
        self.assertEqual(sw, "Sa")
        self.assertEqual(oct_e, Octave.MADHYA)

        # G4 (67)
        sw2, oct_e2 = NotationConverter.midi_to_sargam(67, "C")
        self.assertEqual(sw2, "Pa")

    def test_align_lyrics_and_notes(self):
        lyrics = "तिम्रो मायाले [BREATH] मलाई ब्युँझायो"
        sargam = ["Sa", "Re", "Ga", "Ma"]
        notes = NotationConverter.align_lyrics_and_notes(lyrics, sargam, root_key="C", beat_duration=1.0)

        self.assertEqual(len(notes), 4)
        self.assertEqual(notes[0].pitch_western, "C4")
        self.assertEqual(notes[0].lyric_word, "तिम्रो")
        self.assertEqual(notes[1].pitch_western, "D4")
        self.assertEqual(notes[1].lyric_word, "मायाले")
        self.assertEqual(notes[2].lyric_word, "मलाई")
        self.assertEqual(notes[3].lyric_word, "ब्युँझायो")


if __name__ == "__main__":
    unittest.main()
