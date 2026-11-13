"""Tests for Vocal Arrangement and Gender Grammar Adaptations."""

import unittest
from uas.workflow.vocal import VocalArrangementEngine
from uas.core.enums import VocalArrangementType, VocalCue, LanguageMode
from uas.core.models import Song, SongSection, LyricLine, SongSectionType


class TestVocalArrangement(unittest.TestCase):
    def setUp(self):
        self.engine = VocalArrangementEngine()

    def test_duet_alternating_assignment(self):
        song = Song(
            title="Test Duet",
            language_mode=LanguageMode.NEPALI,
            sections=[
                SongSection(section_type=SongSectionType.CHORUS, lines=[LyricLine(text="Chorus line")]),
                SongSection(section_type=SongSectionType.VERSE_1, lines=[LyricLine(text="Verse 1 line")]),
                SongSection(section_type=SongSectionType.VERSE_2, lines=[LyricLine(text="Verse 2 line")]),
            ]
        )
        duet_song = self.engine.apply_vocal_arrangement(song, VocalArrangementType.DUET_ALTERNATING)
        self.assertEqual(duet_song.sections[0].vocal_assignment, VocalCue.BOTH)
        self.assertEqual(duet_song.sections[1].vocal_assignment, VocalCue.MALE)
        self.assertEqual(duet_song.sections[2].vocal_assignment, VocalCue.FEMALE)

    def test_male_and_female_solo(self):
        song = Song(
            title="Solo Song",
            language_mode=LanguageMode.NEPALI,
            sections=[
                SongSection(section_type=SongSectionType.CHORUS, lines=[LyricLine(text="Chorus line")]),
            ]
        )
        male_song = self.engine.apply_vocal_arrangement(song, VocalArrangementType.MALE_SOLO)
        self.assertEqual(male_song.sections[0].vocal_assignment, VocalCue.MALE)

        female_song = self.engine.apply_vocal_arrangement(song, VocalArrangementType.FEMALE_SOLO)
        self.assertEqual(female_song.sections[0].vocal_assignment, VocalCue.FEMALE)

    def test_call_and_response_assignment(self):
        song = Song(
            title="Call & Response",
            language_mode=LanguageMode.HINDI,
            sections=[
                SongSection(section_type=SongSectionType.CHORUS, lines=[
                    LyricLine(text="Call line"),
                    LyricLine(text="Response line")
                ]),
            ]
        )
        cr_song = self.engine.apply_vocal_arrangement(song, VocalArrangementType.DUET_CALL_RESPONSE)
        self.assertEqual(cr_song.sections[0].lines[0].vocal_cue, VocalCue.MALE)
        self.assertEqual(cr_song.sections[0].lines[1].vocal_cue, VocalCue.FEMALE)

    def test_hindi_gender_grammar_adaptation(self):
        # Male to Female
        male_line = "मैं तुझपे मरता हूँ और दीवाना हूँ"
        female_line = self.engine.adapt_gender_agreement(male_line, VocalCue.FEMALE, LanguageMode.HINDI)
        self.assertIn("दीवानी", female_line)


if __name__ == "__main__":
    unittest.main()
