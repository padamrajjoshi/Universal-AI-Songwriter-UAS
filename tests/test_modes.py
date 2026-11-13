"""Tests for All 16 Creative Songwriting Modes."""

import unittest
from uas.core.engine import SongwritingEngine
from uas.core.enums import CreativeMode, LanguageMode, Genre, VocalArrangementType


class TestAll16CreativeModes(unittest.TestCase):
    def setUp(self):
        self.engine = SongwritingEngine()

    def test_all_16_modes_execute(self):
        # Mode 1: Complete Original Song
        m1 = self.engine.execute_creative_mode(
            CreativeMode.COMPLETE_SONG, idea="Hope in winter", language_mode=LanguageMode.NEPALI
        )
        self.assertIsNotNone(m1.title)

        # Mode 2: Multiple Mukhada Variations
        m2 = self.engine.execute_creative_mode(
            CreativeMode.MUKHADA_STUDIO, concept="Heartbreak", language_mode=LanguageMode.HINDI
        )
        self.assertEqual(len(m2), 4)

        # Mode 3: Lyrics from Single Idea
        m3 = self.engine.execute_creative_mode(
            CreativeMode.IDEA_TO_LYRICS, idea="First snowfall", language_mode=LanguageMode.ENGLISH
        )
        self.assertGreater(len(m3.sections), 0)

        # Mode 4: Improve Existing Lyrics
        m4 = self.engine.execute_creative_mode(
            CreativeMode.IMPROVE_LYRICS, lyrics="My heart is sad\nI feel so bad", language_mode=LanguageMode.ENGLISH
        )
        self.assertIsNotNone(m4.improved_lyrics)

        # Mode 5: Translate Lyrics Poetically
        m5 = self.engine.execute_creative_mode(
            CreativeMode.POETIC_TRANSLATION,
            lyrics="मेरो मनको बाँसुरीमा तिम्रो मीठो भाका",
            source_language="nepali",
            target_language="english"
        )
        self.assertIsNotNone(m5.poetic_translation)

        # Mode 6: Bilingual Song
        m6 = self.engine.execute_creative_mode(
            CreativeMode.BILINGUAL_SONG, idea="City love", bilingual_mode=LanguageMode.NEPALI_ENGLISH
        )
        self.assertEqual(m6.language_mode, LanguageMode.NEPALI_ENGLISH)

        # Mode 7: Multilingual Song
        m7 = self.engine.execute_creative_mode(
            CreativeMode.MULTILINGUAL_SONG, idea="Unity anthem"
        )
        self.assertEqual(m7.language_mode, LanguageMode.TRILINGUAL)

        # Mode 8: Poem to Song
        m8 = self.engine.execute_creative_mode(
            CreativeMode.POEM_TO_SONG, poem_text="हावा चल्यो सुस्तरी\nमन रोयो यसरी\nसम्झना आयो तिम्रो\nआँसु बग्यो खहरेझैं", language_mode=LanguageMode.NEPALI
        )
        self.assertGreater(len(m8.sections), 0)

        # Mode 9: Hook Generator
        m9 = self.engine.execute_creative_mode(
            CreativeMode.HOOK_GENERATOR, concept="Summer memories", language_mode=LanguageMode.ENGLISH
        )
        self.assertGreater(len(m9), 0)

        # Mode 10: Duet Creator
        m10 = self.engine.execute_creative_mode(
            CreativeMode.DUET_CREATOR, idea="Conversation in the rain", language_mode=LanguageMode.NEPALI
        )
        self.assertEqual(m10.vocal_arrangement, VocalArrangementType.DUET_ALTERNATING)

        # Mode 11: Lyric Analyzer
        m11 = self.engine.execute_creative_mode(
            CreativeMode.LYRIC_ANALYZER, lyrics="Line one here\nLine two right here", language_mode=LanguageMode.ENGLISH
        )
        self.assertIn("syllable_analysis", m11)

        # Mode 12: Syllable Rhythm Matcher
        m12 = self.engine.execute_creative_mode(
            CreativeMode.SYLLABLE_RHYTHM_MATCHER, lines=["Short line", "A much longer second line here"], language_mode=LanguageMode.ENGLISH
        )
        self.assertIn("analysis", m12)

        # Mode 13: Rhyme Finder
        m13 = self.engine.execute_creative_mode(
            CreativeMode.RHYME_FINDER, word="night", language_mode=LanguageMode.ENGLISH
        )
        self.assertTrue(len(m13) > 0)

        # Mode 14: Production Ready Exporter
        m14 = self.engine.execute_creative_mode(
            CreativeMode.PRODUCTION_READY_EXPORTER, song=m1
        )
        self.assertIsNotNone(m14.clean_lyrics)

        # Mode 15: Genre Rewrite
        m15 = self.engine.execute_creative_mode(
            CreativeMode.GENRE_REWRITE, lyrics="Original acoustic line", target_genre=Genre.ROCK
        )
        self.assertEqual(m15.genres[0], Genre.ROCK)

        # Mode 16: Alternative Versions
        m16 = self.engine.execute_creative_mode(
            CreativeMode.ALTERNATIVE_VERSIONS, idea="Love in autumn", language_mode=LanguageMode.NEPALI
        )
        self.assertEqual(len(m16), 3)


if __name__ == "__main__":
    unittest.main()
