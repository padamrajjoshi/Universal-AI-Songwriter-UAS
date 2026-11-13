"""Tests for MusicXML 3.1 & Multi-Track MIDI Generation in UAS v2.1."""

import unittest
import xml.etree.ElementTree as ET
import os
from uas.notation.models import (
    NotationScore, NotationMeasure, NotationNote,
    DynamicMarking, Articulation, BreathMark
)
from uas.notation.western.musicxml import MusicXMLExporter
from uas.audio.midi import MIDIExporter


class TestMusicXMLAndMIDI(unittest.TestCase):

    def test_musicxml_generation_and_validity(self):
        score = NotationScore(
            title="Himalayan Morning",
            composer="Universal AI Songwriter",
            lyricist="Laxmi Prasad Devkota",
            root_key="C",
            bpm=85,
            measures=[
                NotationMeasure(
                    measure_number=1,
                    time_signature=(4, 4),
                    notes=[
                        NotationNote(pitch_western="C4", beats=1.0, lyric_word="हिमाल", dynamic=DynamicMarking.MF),
                        NotationNote(pitch_western="E4", beats=1.0, lyric_word="हाँस्यो", articulation=Articulation.STACCATO),
                        NotationNote(pitch_western="G4", beats=1.0, lyric_word="उज्यालो"),
                        NotationNote(pitch_western="C5", beats=1.0, lyric_word="भयो", breath=BreathMark.BREATH),
                    ]
                )
            ]
        )

        xml_str = MusicXMLExporter.score_to_musicxml(score)
        self.assertIn("score-partwise", xml_str)
        self.assertIn("Himalayan Morning", xml_str)
        self.assertIn("हिमाल", xml_str)
        self.assertIn("<staccato", xml_str)
        self.assertIn("<breath-mark", xml_str)

        # Parse string with ElementTree to verify syntactically valid XML
        # Strip doctype for standard ET parser
        clean_xml = "\n".join(line for line in xml_str.split("\n") if not line.startswith("<!DOCTYPE"))
        root = ET.fromstring(clean_xml)
        self.assertEqual(root.tag, "score-partwise")
        self.assertEqual(root.attrib["version"], "3.1")

    def test_multitrack_midi_generation(self):
        melody = [
            ("C4", 1.0, "Word1"),
            ("E4", 1.0, "Word2"),
            ("G4", 2.0, "Word3")
        ]
        chords = ["C", "G"]
        out_mid = "/tmp/test_v21_multitrack.mid"

        path = MIDIExporter.export_full_arrangement(
            melody=melody,
            chords=chords,
            file_path=out_mid,
            bpm=90
        )
        self.assertTrue(os.path.exists(path))
        self.assertGreater(os.path.getsize(path), 100)

        # Verify SMF Header (Format 1, 3 tracks)
        with open(path, "rb") as f:
            header_chunk = f.read(14)
            self.assertEqual(header_chunk[:4], b'MThd')
            # Format 1 (bytes 8-9) = 1
            fmt = int.from_bytes(header_chunk[8:10], "big")
            tracks = int.from_bytes(header_chunk[10:12], "big")
            self.assertEqual(fmt, 1)
            self.assertEqual(tracks, 3)

        os.remove(path)


if __name__ == "__main__":
    unittest.main()
