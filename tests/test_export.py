"""Tests for Music Production & Suno/Udio Exporter."""

import unittest
from uas.core.engine import SongwritingEngine
from uas.export.formatter import ProductionFormatter
from uas.core.enums import LanguageMode, Genre


class TestProductionExport(unittest.TestCase):
    def setUp(self):
        self.engine = SongwritingEngine()
        self.formatter = ProductionFormatter()

    def test_suno_udio_export(self):
        song = self.engine.write_song("Stars above the Himalayas", LanguageMode.NEPALI, Genre.ROMANTIC)
        export = self.formatter.format_for_production(song)

        self.assertIn("[Chorus]", export.suno_udio_lyrics)
        self.assertIn("[Verse 1]", export.suno_udio_lyrics)
        self.assertIn("BPM", export.suno_udio_prompt)
        self.assertIn("Clean Lyrics", self.formatter.export_to_markdown(export))


if __name__ == "__main__":
    unittest.main()
