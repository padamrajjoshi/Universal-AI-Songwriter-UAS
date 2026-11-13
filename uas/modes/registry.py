"""Registry and Dispatcher for the 16 Advanced Creative Songwriting Modes.

Implements all 16 operational modes defined in the Universal AI Songwriter specification.
"""

from typing import List, Dict, Any, Optional
from uas.core.enums import (
    CreativeMode,
    LanguageMode,
    Genre,
    VocalArrangementType,
    SongSectionType,
    ImprovementType,
    VocalCue,
)
from uas.core.models import (
    Song,
    SongSection,
    LyricLine,
    MukhadaVariation,
    LyricImprovementResult,
    TranslationResult,
    ProductionExport,
)
from uas.languages import get_language_module
from uas.intelligence.syllables import SyllableAnalyzer
from uas.intelligence.rhymes import RhymeEngine
from uas.intelligence.pronunciation import PronunciationAnalyzer
from uas.intelligence.poetics import PoeticQualityAnalyzer
from uas.intelligence.rhythm import RhythmConsistencyEngine
from uas.workflow.concept import ConceptDeveloper
from uas.workflow.structure import StructureEngine
from uas.workflow.mukhada import MukhadaStudio
from uas.workflow.antara import AntaraWriter
from uas.workflow.bridge_hook import BridgeHookStudio
from uas.workflow.vocal import VocalArrangementEngine
from uas.workflow.improvement import LyricImprovementStudio
from uas.workflow.translation import MusicalTranslationEngine


class CreativeModeRegistry:
    """Central orchestration hub executing any of the 16 creative songwriting modes."""

    def __init__(self):
        self.concept_dev = ConceptDeveloper()
        self.structure_eng = StructureEngine()
        self.mukhada_studio = MukhadaStudio()
        self.antara_writer = AntaraWriter()
        self.bridge_hook = BridgeHookStudio()
        self.vocal_engine = VocalArrangementEngine()
        self.improvement_studio = LyricImprovementStudio()
        self.translation_engine = MusicalTranslationEngine()

    def run_mode(self, mode: CreativeMode, **kwargs) -> Any:
        """Route request to the corresponding mode handler."""
        handlers = {
            CreativeMode.COMPLETE_SONG: self.mode_1_complete_original_song,
            CreativeMode.MUKHADA_STUDIO: self.mode_2_multiple_mukhada_variations,
            CreativeMode.IDEA_TO_LYRICS: self.mode_3_lyrics_from_single_idea,
            CreativeMode.IMPROVE_LYRICS: self.mode_4_improve_existing_lyrics,
            CreativeMode.POETIC_TRANSLATION: self.mode_5_translate_lyrics_poetically,
            CreativeMode.BILINGUAL_SONG: self.mode_6_create_bilingual_song,
            CreativeMode.MULTILINGUAL_SONG: self.mode_7_create_multilingual_song,
            CreativeMode.POEM_TO_SONG: self.mode_8_convert_poem_to_song,
            CreativeMode.HOOK_GENERATOR: self.mode_9_generate_hooks_catchphrases,
            CreativeMode.DUET_CREATOR: self.mode_10_create_duet,
            CreativeMode.LYRIC_ANALYZER: self.mode_11_analyze_song_lyrics,
            CreativeMode.SYLLABLE_RHYTHM_MATCHER: self.mode_12_match_syllables_and_rhythm,
            CreativeMode.RHYME_FINDER: self.mode_13_find_better_rhyming_words,
            CreativeMode.PRODUCTION_READY_EXPORTER: self.mode_14_create_production_ready_lyrics,
            CreativeMode.GENRE_REWRITE: self.mode_15_rewrite_in_different_genre,
            CreativeMode.ALTERNATIVE_VERSIONS: self.mode_16_create_alternative_versions,
        }
        handler = handlers.get(mode)
        if not handler:
            raise ValueError(f"Unknown creative mode: {mode}")
        return handler(**kwargs)

    # 1. Write a Complete Original Song
    def mode_1_complete_original_song(
        self,
        idea: str = "A heartfelt story of love and hope",
        language_mode: LanguageMode = LanguageMode.NEPALI,
        genre: Genre = Genre.ROMANTIC,
        vocal_arrangement: VocalArrangementType = VocalArrangementType.MALE_SOLO,
        **kwargs
    ) -> Song:
        concept_data = self.concept_dev.develop_concept(idea, language_mode, genre)
        titles = concept_data["suggested_titles"]
        title = titles[0] if titles else "Original Song"

        song = Song(
            title=title,
            language_mode=language_mode,
            genres=[genre],
            concept=concept_data["raw_idea"],
            central_theme=concept_data["central_theme"],
            vocal_arrangement=vocal_arrangement,
        )

        # Mukhada
        mukhadas = self.mukhada_studio.generate_variations(idea, language_mode, genre)
        chosen_mukhada = mukhadas[0]
        mukhada_module = get_language_module(language_mode)

        chorus_lines = [
            LyricLine(
                text=l,
                language=language_mode.value,
                vocal_cue=VocalCue.LEAD,
                syllable_count=mukhada_module.count_syllables(l),
                matra_count=mukhada_module.calculate_matras(l)
            )
            for l in chosen_mukhada.lines
        ]

        chorus_sec = SongSection(
            section_type=SongSectionType.CHORUS,
            custom_title="Chorus / मुखडा",
            lines=chorus_lines,
            performance_notes=chosen_mukhada.vocal_tip
        )

        # Antara 1
        antara1 = self.antara_writer.generate_antara(
            chosen_mukhada.lines, verse_number=1, language_mode=language_mode, genre=genre
        )
        # Antara 2
        antara2 = self.antara_writer.generate_antara(
            chosen_mukhada.lines, verse_number=2, language_mode=language_mode, genre=genre
        )
        # Bridge
        bridge = self.bridge_hook.generate_bridge(language_mode=language_mode, genre=genre)

        song.add_section(chorus_sec)
        song.add_section(antara1)
        song.add_section(chorus_sec)
        song.add_section(antara2)
        song.add_section(bridge)
        song.add_section(chorus_sec)

        return self.vocal_engine.apply_vocal_arrangement(song, vocal_arrangement)

    # 2. Generate Multiple Mukhada Variations
    def mode_2_multiple_mukhada_variations(
        self,
        concept: str = "Unconditional love across mountains",
        language_mode: LanguageMode = LanguageMode.NEPALI,
        genre: Genre = Genre.ROMANTIC,
        **kwargs
    ) -> List[MukhadaVariation]:
        return self.mukhada_studio.generate_variations(concept, language_mode, genre)

    # 3. Write Lyrics from a Single Idea
    def mode_3_lyrics_from_single_idea(
        self,
        idea: str,
        language_mode: LanguageMode = LanguageMode.NEPALI,
        genre: Genre = Genre.ROMANTIC,
        **kwargs
    ) -> Song:
        return self.mode_1_complete_original_song(idea=idea, language_mode=language_mode, genre=genre, **kwargs)

    # 4. Improve Existing Lyrics
    def mode_4_improve_existing_lyrics(
        self,
        lyrics: str,
        improvement_types: Optional[List[ImprovementType]] = None,
        language_mode: LanguageMode = LanguageMode.NEPALI,
        genre: Genre = Genre.ROMANTIC,
        **kwargs
    ) -> LyricImprovementResult:
        types = improvement_types or [
            ImprovementType.GRAMMAR_CORRECTION,
            ImprovementType.VOCABULARY_IMPROVEMENT,
            ImprovementType.POETIC_ENHANCEMENT,
            ImprovementType.RHYMING_IMPROVEMENT
        ]
        return self.improvement_studio.improve_lyrics(lyrics, types, language_mode, genre)

    # 5. Translate Lyrics Poetically
    def mode_5_translate_lyrics_poetically(
        self,
        lyrics: str,
        source_language: str = "nepali",
        target_language: str = "english",
        **kwargs
    ) -> TranslationResult:
        return self.translation_engine.translate_lyrics(lyrics, source_language, target_language)

    # 6. Create Bilingual Songs
    def mode_6_create_bilingual_song(
        self,
        idea: str = "Bilingual romance in the city",
        bilingual_mode: LanguageMode = LanguageMode.NEPALI_ENGLISH,
        genre: Genre = Genre.POP,
        vocal_arrangement: VocalArrangementType = VocalArrangementType.DUET_ALTERNATING,
        **kwargs
    ) -> Song:
        return self.mode_1_complete_original_song(
            idea=idea, language_mode=bilingual_mode, genre=genre, vocal_arrangement=vocal_arrangement, **kwargs
        )

    # 7. Create Multilingual Songs
    def mode_7_create_multilingual_song(
        self,
        idea: str = "Pan-Himalayan trilingual anthem",
        genre: Genre = Genre.CINEMATIC,
        **kwargs
    ) -> Song:
        return self.mode_1_complete_original_song(
            idea=idea, language_mode=LanguageMode.TRILINGUAL, genre=genre, **kwargs
        )

    # 8. Convert a Poem into a Song
    def mode_8_convert_poem_to_song(
        self,
        poem_text: str,
        language_mode: LanguageMode = LanguageMode.NEPALI,
        genre: Genre = Genre.ACOUSTIC,
        **kwargs
    ) -> Song:
        lines = [l.strip() for l in poem_text.strip().split("\n") if l.strip()]
        # Select first 2-4 lines as Mukhada/Refrain
        mukhada_lines = lines[:2] if len(lines) >= 2 else ["मेरो जीवन तिम्रो छाया"]
        module = get_language_module(language_mode)

        song = Song(
            title="कविताबाट गीत (Poem to Song)",
            language_mode=language_mode,
            genres=[genre],
            concept="Musical adaptation of poetic stanzas into singable verses with dedicated chorus refrain.",
        )

        chorus = SongSection(
            section_type=SongSectionType.CHORUS,
            custom_title="Chorus / मुख्य स्थायी (From Poem Core)",
            lines=[
                LyricLine(text=l, language=language_mode.value, syllable_count=module.count_syllables(l))
                for l in mukhada_lines
            ]
        )
        song.add_section(chorus)

        # Remaining lines form Antara 1
        rem_lines = lines[2:6] if len(lines) > 2 else lines
        v1 = SongSection(
            section_type=SongSectionType.VERSE_1,
            custom_title="Verse 1 / अंतरा",
            lines=[
                LyricLine(text=l, language=language_mode.value, syllable_count=module.count_syllables(l))
                for l in rem_lines
            ]
        )
        song.add_section(v1)
        song.add_section(chorus)
        return song

    # 9. Generate Hooks and Catchphrases
    def mode_9_generate_hooks_catchphrases(
        self,
        concept: str,
        language_mode: LanguageMode = LanguageMode.NEPALI,
        **kwargs
    ) -> List[Dict[str, str]]:
        return self.bridge_hook.generate_hooks(concept, language_mode)

    # 10. Create a Duet
    def mode_10_create_duet(
        self,
        idea: str = "Romantic conversation between lovers",
        language_mode: LanguageMode = LanguageMode.NEPALI,
        genre: Genre = Genre.ROMANTIC,
        **kwargs
    ) -> Song:
        return self.mode_1_complete_original_song(
            idea=idea,
            language_mode=language_mode,
            genre=genre,
            vocal_arrangement=VocalArrangementType.DUET_ALTERNATING,
            **kwargs
        )

    # 11. Analyze Song Lyrics
    def mode_11_analyze_song_lyrics(
        self,
        lyrics: str,
        language_mode: LanguageMode = LanguageMode.NEPALI,
        **kwargs
    ) -> Dict[str, Any]:
        lines = [l.strip() for l in lyrics.strip().split("\n") if l.strip()]
        syl_res = SyllableAnalyzer(language_mode).analyze_lines(lines, language_mode)
        rhyme_res = RhymeEngine(language_mode).analyze_stanza_rhymes(lines, language_mode)
        pron_res = PronunciationAnalyzer(language_mode).analyze_singability(lines, language_mode)
        poet_res = PoeticQualityAnalyzer(language_mode).evaluate_poetics(lines, language_mode)
        rhythm_res = RhythmConsistencyEngine(language_mode).check_rhythmic_balance(lines, language_mode)

        return {
            "syllable_analysis": syl_res.to_dict(),
            "rhyme_analysis": rhyme_res.to_dict(),
            "singability_analysis": pron_res.to_dict(),
            "poetic_quality": poet_res,
            "rhythm_consistency": rhythm_res,
        }

    # 12. Match Syllables and Rhythm
    def mode_12_match_syllables_and_rhythm(
        self,
        lines: List[str],
        language_mode: LanguageMode = LanguageMode.NEPALI,
        **kwargs
    ) -> Dict[str, Any]:
        analyzer = SyllableAnalyzer(language_mode)
        res = analyzer.analyze_lines(lines, language_mode)
        rhythm = RhythmConsistencyEngine(language_mode).check_rhythmic_balance(lines, language_mode)
        return {
            "analysis": res.to_dict(),
            "rhythm_balance": rhythm,
            "suggestions": res.suggestions
        }

    # 13. Find Better Rhyming Words
    def mode_13_find_better_rhyming_words(
        self,
        word: str,
        language_mode: LanguageMode = LanguageMode.NEPALI,
        **kwargs
    ) -> List[str]:
        return RhymeEngine(language_mode).find_rhymes_for_word(word, language_mode)

    # 14. Create Music Production Ready Lyrics
    def mode_14_create_production_ready_lyrics(
        self,
        song: Song,
        **kwargs
    ) -> ProductionExport:
        from uas.export.formatter import ProductionFormatter
        return ProductionFormatter().format_for_production(song)

    # 15. Rewrite Lyrics in a Different Genre
    def mode_15_rewrite_in_different_genre(
        self,
        lyrics: str,
        target_genre: Genre,
        language_mode: LanguageMode = LanguageMode.NEPALI,
        **kwargs
    ) -> Song:
        lines = [l.strip() for l in lyrics.strip().split("\n") if l.strip()]
        # Adapts tone, tempo, and style to match target genre
        return self.mode_1_complete_original_song(
            idea=f"Genre adaptation ({target_genre.value}): {lines[0] if lines else 'Love'}",
            language_mode=language_mode,
            genre=target_genre,
            **kwargs
        )

    # 16. Create Alternative Versions of a Song
    def mode_16_create_alternative_versions(
        self,
        idea: str,
        language_mode: LanguageMode = LanguageMode.NEPALI,
        **kwargs
    ) -> Dict[str, Song]:
        v1 = self.mode_1_complete_original_song(idea, language_mode, Genre.ROMANTIC, **kwargs)
        v2 = self.mode_1_complete_original_song(idea, language_mode, Genre.ACOUSTIC, **kwargs)
        v3 = self.mode_1_complete_original_song(idea, language_mode, Genre.POP, **kwargs)
        return {
            "romantic_ballad": v1,
            "acoustic_intimate": v2,
            "modern_pop": v3,
        }
