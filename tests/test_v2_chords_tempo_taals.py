"""Tests for Chord Progressions, Tempo Calculation, and South Asian Taals (v2.0)."""

import unittest
from uas.music.chords import ChordEngine
from uas.music.tempo import TempoEngine
from uas.music.taals import TaalEngine


class TestChordsTempoTaals(unittest.TestCase):
    def setUp(self):
        self.chords = ChordEngine()
        self.tempo = TempoEngine()
        self.taals = TaalEngine()

    def test_roman_numeral_realization(self):
        # In C Major: I = C, IV = F, V = G, vi = Am, iv = Fm (borrowed)
        self.assertEqual(self.chords.realize_roman_numeral("I", "C"), "C")
        self.assertEqual(self.chords.realize_roman_numeral("IV", "C"), "F")
        self.assertEqual(self.chords.realize_roman_numeral("V", "C"), "G")
        self.assertEqual(self.chords.realize_roman_numeral("vi", "C"), "Am")
        self.assertEqual(self.chords.realize_roman_numeral("iv", "C"), "Fm")

    def test_chord_sheet_generation(self):
        sheet = self.chords.get_song_chord_sheet("C", "heartbreak_nostalgia")
        self.assertIn("Fm", sheet["sections"]["chorus"]["chords"])
        self.assertIn("Bollywood", sheet["harmonic_rationale"])

    def test_tempo_and_ms_durations(self):
        durs = self.tempo.calculate_note_durations_ms(60) # 60 BPM = 1 beat per second
        self.assertEqual(durs["quarter_note_ms"], 1000.0)
        self.assertEqual(durs["half_note_ms"], 2000.0)
        self.assertEqual(durs["eighth_note_ms"], 500.0)

    def test_taal_matching(self):
        keharwa = self.taals.get_taal_for_genre("bollywood romantic", "4/4")
        self.assertEqual(keharwa["matras"], 8)
        self.assertIn("धा गे ना ती", keharwa["theka"])

        rupak = self.taals.get_taal_for_genre("ghazal", "7/8")
        self.assertEqual(rupak["matras"], 7)
        self.assertEqual(rupak["khali"], [1])


if __name__ == "__main__":
    unittest.main()
