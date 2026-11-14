"""Universal AI Songwriter (UAS) v2.0 - Master Composition and Vocal Intelligence Engine.

Provides unified API connecting linguistic models, musical composition,
vocal technique, 30-point music direction reports, MIDI generation, and Suno/Udio prompts.
"""

from typing import List, Dict, Any, Optional, Tuple
from uas.core.enums import (
    LanguageMode,
    Genre,
    SongSectionType,
    VocalArrangementType,
    CreativeMode,
    ImprovementType,
    UserExperienceMode,
)
from uas.core.models import (
    Song,
    SongSection,
    LyricLine,
    MukhadaVariation,
    LyricImprovementResult,
    TranslationResult,
    ProductionExport,
    SongQualityScore,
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
from uas.quality.evaluator import QualityEvaluator
from uas.export.formatter import ProductionFormatter
from uas.modes.registry import CreativeModeRegistry

# UAS v2.0 New Subsystems
from uas.music import (
    GenreIntelligenceEngine,
    GenreRecommendation,
    MusicTheory,
    ScaleEngine,
    ChordEngine,
    TempoEngine,
    TaalEngine,
    MelodyEngine,
    ArrangementEngine,
)
from uas.vocal import (
    VocalRegisterEngine,
    VocalResonanceEngine,
    BreathControlEngine,
    VocalDynamicsEngine,
    OrnamentationEngine,
    VocalRangeAnalyzer,
    EmotionalPerformanceEngine,
    VocalArticulationEngine,
)
from uas.composition import (
    NoteDurationEngine,
    WordStretchingEngine,
    WordLevelMelodyMapper,
    LineMelodyPlan,
    EmotionalCurveEngine,
    NotationEngine,
)
from uas.production import (
    InstrumentationEngine,
    VocalRecordingEngine,
    VocalMixingEngine,
    AdvancedAIPromptEngine,
    MusicDirectionReportGenerator,
)
from uas.audio import (
    MIDIExporter,
    AudioPitchAnalyzer,
    AudioReferenceAnalyzer,
    AudioInputRequiredError,
    PurePythonAudioSynth,
    MelodyPreviewManager,
)
from uas.notation import (
    NotationScore,
    NotationMeasure,
    NotationNote,
    UnifiedSymbolDictionary,
    ScoreOrchestrator,
    NotationValidator,
    NotationConverter,
    BhatkhandeEngine,
    PaluskarEngine,
    ModernSargamEngine,
    TaalGridEngine,
    StaffVisualizer,
    MusicXMLExporter,
    VocalSymbolParser,
)
from uas.vocal import (
    SingerVoiceProfile,
    SingerProfileManager,
    VocalSafetyAnalyzer,
)

# UAS v2.2 Professional Language, Prosody & Rap Subsystems
from uas.languages.ratio import LanguageRatioValidator, RatioMethod
from uas.languages.roman import RomanTransliterationEngine
from uas.languages.grammar import GrammarAgreementValidator
from uas.intelligence.prosody import AdvancedProsodyEngine
from uas.intelligence.synonyms import AlternativeWordSuggester
from uas.rap import (
    RapFlowAnalyzer,
    MultisyllabicRapRhymeEngine,
    RapPerformanceDirector,
    get_rap_genre_profile,
    RAP_GENRES,
)
from uas.workflow.meaning import MeaningPreservationEngine, EditingLevel
from uas.vocal.singability import VocalSingabilityEngine, VocalPersona
from uas.quality.qc_engine import UnifiedQualityControlEngine, QCStatus


class SongwritingEngine:
    """Master songwriting platform combining linguistic science with complete musical composition & vocal intelligence."""

    def __init__(self, default_language: LanguageMode = LanguageMode.NEPALI):
        self.default_language = default_language
        self.registry = CreativeModeRegistry()
        self.quality_evaluator = QualityEvaluator()
        self.formatter = ProductionFormatter()

        # v2.0 Music, Composition, Vocal, and Audio engines
        self.genre_engine = GenreIntelligenceEngine()
        self.scale_engine = ScaleEngine()
        self.chord_engine = ChordEngine()
        self.tempo_engine = TempoEngine()
        self.taal_engine = TaalEngine()
        self.melody_engine = MelodyEngine()
        self.arrangement_engine = ArrangementEngine()

        self.register_engine = VocalRegisterEngine()
        self.resonance_engine = VocalResonanceEngine()
        self.breath_engine = BreathControlEngine()
        self.dynamics_engine = VocalDynamicsEngine()
        self.ornament_engine = OrnamentationEngine()
        self.range_analyzer = VocalRangeAnalyzer()
        self.performance_engine = EmotionalPerformanceEngine()
        self.articulation_engine = VocalArticulationEngine()

        self.duration_engine = NoteDurationEngine()
        self.stretching_engine = WordStretchingEngine()
        self.melody_mapper = WordLevelMelodyMapper()
        self.curve_engine = EmotionalCurveEngine()
        self.notation_engine = NotationEngine()

        self.instrumentation_engine = InstrumentationEngine()
        self.recording_engine = VocalRecordingEngine()
        self.mixing_engine = VocalMixingEngine()
        self.ai_prompt_engine = AdvancedAIPromptEngine()
        self.report_generator = MusicDirectionReportGenerator()
        self.midi_exporter = MIDIExporter()
        self.pitch_analyzer = AudioPitchAnalyzer()

        # v2.1 Universal Music Notation, Symbol Intelligence, Singer Profiles & Safety
        self.symbol_dictionary = UnifiedSymbolDictionary()
        self.score_orchestrator = ScoreOrchestrator()
        self.notation_validator = NotationValidator()
        self.notation_converter = NotationConverter()
        self.singer_profile_manager = SingerProfileManager()
        self.vocal_safety_analyzer = VocalSafetyAnalyzer()
        self.audio_synth = PurePythonAudioSynth()
        self.melody_preview_manager = MelodyPreviewManager()

        # v2.2 Professional Language, Prosody, Rap & Vocal Intelligence
        self.ratio_validator = LanguageRatioValidator()
        self.roman_engine = RomanTransliterationEngine()
        self.grammar_validator = GrammarAgreementValidator()
        self.advanced_prosody_engine = AdvancedProsodyEngine()
        self.word_suggester = AlternativeWordSuggester()
        self.rap_flow_analyzer = RapFlowAnalyzer()
        self.rap_rhyme_engine = MultisyllabicRapRhymeEngine()
        self.rap_performance_director = RapPerformanceDirector()
        self.meaning_engine = MeaningPreservationEngine()
        self.singability_engine = VocalSingabilityEngine()
        self.unified_qc_engine = UnifiedQualityControlEngine()

    # --- v1.0 Core Methods (Preserved with 100% Backward Compatibility) ---

    def write_song(
        self,
        idea: str,
        language_mode: Optional[LanguageMode] = None,
        genre: Genre = Genre.ROMANTIC,
        vocal_arrangement: VocalArrangementType = VocalArrangementType.MALE_SOLO,
        user_experience: UserExperienceMode = UserExperienceMode.PROFESSIONAL,
    ) -> Song:
        """Create a complete original song from a seed idea."""
        lang = language_mode or self.default_language
        song = self.registry.mode_1_complete_original_song(
            idea=idea,
            language_mode=lang,
            genre=genre,
            vocal_arrangement=vocal_arrangement,
        )

        # Dynamically derive musical specifications based on genre, style, and idea
        custom_genre = song.metadata.get("custom_genre", "")
        genre_str = custom_genre or (genre.value if hasattr(genre, 'value') else str(genre))
        style_context = f"{genre_str} {idea}".lower()

        tempo_info = self.tempo_engine.recommend_tempo_and_meter(genre_str, song.mood)
        taal_info = self.taal_engine.get_taal_for_genre(genre_str, tempo_info["time_signature"])
        scale_info = self.scale_engine.recommend_scale_and_key(song.mood, "baritone", style=style_context)

        # Calibrate song with dynamically derived tempo, key, and rhythm if at factory defaults
        if song.suggested_tempo_bpm == 90 and tempo_info.get("suggested_bpm"):
            song.suggested_tempo_bpm = tempo_info["suggested_bpm"]
        if (song.suggested_key == "C Major / A Minor" or not song.suggested_key) and scale_info.get("recommended_key"):
            song.suggested_key = scale_info["recommended_key"]
        if "Keharwa" in song.time_signature and taal_info.get("name") and taal_info.get("name") != "Keharwa Taal (कहरवा ताल)":
            song.time_signature = f"{tempo_info['time_signature']} ({taal_info['name']})"

        return song

    def create_mukhada_variations(
        self,
        concept: str,
        language_mode: Optional[LanguageMode] = None,
        genre: Genre = Genre.ROMANTIC,
    ) -> List[MukhadaVariation]:
        """Generate 4 distinct, production-quality Mukhada variations."""
        lang = language_mode or self.default_language
        return self.registry.mode_2_multiple_mukhada_variations(
            concept=concept, language_mode=lang, genre=genre
        )

    def improve_lyrics(
        self,
        raw_lyrics: str,
        improvement_types: Optional[List[ImprovementType]] = None,
        language_mode: Optional[LanguageMode] = None,
        genre: Genre = Genre.ROMANTIC,
    ) -> LyricImprovementResult:
        """Enhance existing lyrics while strictly preserving original poetic intent."""
        lang = language_mode or self.default_language
        return self.registry.mode_4_improve_existing_lyrics(
            lyrics=raw_lyrics,
            improvement_types=improvement_types,
            language_mode=lang,
            genre=genre,
        )

    def translate_poetically(
        self,
        lyrics: str,
        source_language: str,
        target_language: str,
    ) -> TranslationResult:
        """Musically translate lyrics, preserving meter, rhyme, and emotional resonance."""
        return self.registry.mode_5_translate_lyrics_poetically(
            lyrics=lyrics,
            source_language=source_language,
            target_language=target_language,
        )

    def evaluate_song(self, song: Song) -> SongQualityScore:
        """Evaluate a song using the transparent 100-point quality framework."""
        return self.quality_evaluator.evaluate_song(song)

    def export_production_package(self, song: Song) -> ProductionExport:
        """Generate studio sheets, clean lyrics, and Suno/Udio generation formats."""
        return self.formatter.format_for_production(song)

    def execute_creative_mode(self, mode: CreativeMode, **kwargs) -> Any:
        """Execute any of the 16 specialized creative songwriting modes."""
        return self.registry.run_mode(mode, **kwargs)

    # --- v2.0 Advanced Music & Vocal Intelligence Methods ---

    def recommend_genres_for_concept(
        self,
        lyrics_or_idea: str,
        language_mode: Optional[LanguageMode] = None,
        vocal_preference: str = "any"
    ) -> GenreRecommendation:
        """Analyze text and recommend 5 ranked genres, primary, fusion, and incompatible genres."""
        lang = language_mode or self.default_language
        return self.genre_engine.recommend_genres(lyrics_or_idea, lang, vocal_preference)

    def map_word_level_melody(
        self,
        line: str,
        root_key: str = "C",
        scale_type: str = "major",
        bpm: int = 90,
        section_type: str = "chorus"
    ) -> LineMelodyPlan:
        """Map every single word of a lyrical line to explicit melody direction, duration, and performance notes."""
        if scale_type in ("auto", "default", None):
            line_ctx = f"{line} {root_key}".lower()
            if any(w in line_ctx for w in ["hijaz", "maqam", "egypt", "arab"]):
                scale_type = "hijaz"
            elif any(w in line_ctx for w in ["celt", "irish"]):
                scale_type = "celtic"
            elif any(w in line_ctx for w in ["flamenc", "spanish"]):
                scale_type = "flamenco"
            else:
                scale_type = "major"
        return self.melody_mapper.map_line_melody(line, root_key, scale_type, bpm, section_type)

    def generate_music_direction_sheet(
        self,
        song: Song,
        singer_voice_type: str = "baritone"
    ) -> str:
        """Generate exhaustive 30-point Complete Music Direction Report."""
        return self.report_generator.generate_30_point_report(song, singer_voice_type)

    def plan_breath_management(
        self,
        lines: List[str],
        language_mode: Optional[LanguageMode] = None,
        tempo_bpm: int = 90
    ) -> List[Dict[str, Any]]:
        """Inject diaphragmatic breath markers into lyrical lines and flag breath shortages."""
        lang = language_mode or self.default_language
        return self.breath_engine.plan_breathing_for_lines(lines, lang, tempo_bpm)

    def evaluate_singer_range_and_transpose(
        self,
        lowest_note: str,
        highest_note: str,
        singer_type: str = "baritone"
    ) -> Dict[str, Any]:
        """Verify vocal range compatibility and calculate exact semitone transpositions."""
        return self.range_analyzer.evaluate_song_range_compatibility(lowest_note, highest_note, singer_type)

    def export_midi_melody(
        self,
        melody_notes: List[tuple],
        output_file_path: str,
        bpm: int = 90
    ) -> str:
        """Export guide melody notes to a valid Standard MIDI File (.mid)."""
        return self.midi_exporter.export_melody_to_file(melody_notes, output_file_path, bpm)

    def export_midi_chords(
        self,
        chord_names: List[str],
        output_file_path: str,
        bpm: int = 90,
        beats_per_chord: float = 4.0
    ) -> str:
        """Export chord progression block chords to a valid Standard MIDI File (.mid)."""
        return self.midi_exporter.export_chords_to_file(chord_names, output_file_path, bpm, beats_per_chord)

    def export_multitrack_midi(
        self,
        melody_notes: List[Tuple[str, float, Optional[str]]],
        chord_names: List[str],
        output_file_path: str,
        bpm: int = 90,
        time_signature: Tuple[int, int] = (4, 4)
    ) -> str:
        """Export a 3-track SMF Type 1 MIDI file (Track 1: Melody+Lyrics, Track 2: Chords, Track 3: Bass)."""
        return self.midi_exporter.export_full_arrangement(
            melody=melody_notes,
            chords=chord_names,
            file_path=output_file_path,
            bpm=bpm,
            time_sig=time_signature
        )

    def generate_multi_persona_prompts(
        self,
        song: Song,
        key: Optional[str] = None,
        bpm: Optional[int] = None
    ) -> Dict[str, Any]:
        """Generate specialized prompts for Suno, Udio, Human Composer, Producer, and Vocalist."""
        resolved_key = key or song.suggested_key or "C Major"
        resolved_bpm = bpm or song.suggested_tempo_bpm or 90
        return {
            "suno": self.ai_prompt_engine.generate_suno_package(song, resolved_key, resolved_bpm),
            "udio": self.ai_prompt_engine.generate_udio_package(song, resolved_key, resolved_bpm),
            "composer_brief": self.ai_prompt_engine.generate_human_composer_brief(song, resolved_key, resolved_bpm),
            "producer_sheet": self.ai_prompt_engine.generate_music_producer_sheet(song, resolved_key, resolved_bpm),
            "vocalist_sheet": self.ai_prompt_engine.generate_vocalist_performance_sheet(song),
        }

    # --- Module 15: The 10 Interactive Workflows (Mode A to Mode J) ---

    def execute_interactive_workflow(
        self,
        workflow_code: str,
        **kwargs
    ) -> Dict[str, Any]:
        """
        Execute any of the 10 dedicated Interactive Music Workflows:
        MODE A: Lyrics Only
        MODE B: Lyrics + Genre Recommendation
        MODE C: Lyrics + Melody Direction
        MODE D: Lyrics + Chord Progression
        MODE E: Lyrics + Complete Vocal Direction
        MODE F: Complete Song Composition
        MODE G: Professional Music Production Sheet (30-Point)
        MODE H: Vocal Training and Performance Guidance
        MODE I: Existing Song Analysis
        MODE J: Suno/Udio Music Generation Preparation
        """
        code = workflow_code.upper().strip()

        # Normalize language_mode and genre if passed as strings
        raw_lang = kwargs.get("language_mode", kwargs.get("lang", self.default_language))
        if isinstance(raw_lang, str):
            try:
                lang = LanguageMode(raw_lang)
            except ValueError:
                lang = self.default_language
        else:
            lang = raw_lang

        raw_genre = kwargs.get("genre", Genre.ROMANTIC)
        if isinstance(raw_genre, str):
            try:
                genre = Genre(raw_genre)
            except ValueError:
                genre = Genre.ROMANTIC
        else:
            genre = raw_genre

        if code in ("A", "MODE_A", "MODE A", "LYRICS_ONLY"):
            idea = kwargs.get("idea", "A romantic song")
            song = self.write_song(idea, lang, genre)
            return {"workflow": "MODE A: Lyrics Only", "song": song, "lyrics": song.get_clean_lyrics()}

        elif code in ("B", "MODE_B", "MODE B", "LYRICS_GENRE"):
            idea = kwargs.get("idea", kwargs.get("lyrics", "A romantic song"))
            rec = self.recommend_genres_for_concept(idea, lang)
            return {"workflow": "MODE B: Lyrics + Genre Recommendation", "genre_recommendation": rec}

        elif code in ("C", "MODE_C", "MODE C", "LYRICS_MELODY"):
            line = kwargs.get("line", kwargs.get("lyrics", "तिमी नै मेरो माया"))
            key = kwargs.get("key", "C")
            scale = kwargs.get("scale", "major")
            bpm = kwargs.get("bpm", 90)
            plan = self.map_word_level_melody(line, key, scale, bpm)
            return {"workflow": "MODE C: Lyrics + Melody Direction", "melody_plan": plan}

        elif code in ("D", "MODE_D", "MODE D", "LYRICS_CHORDS"):
            key = kwargs.get("key", "C")
            mood = kwargs.get("mood", "romantic_uplifting")
            chords = self.chord_engine.get_song_chord_sheet(key, mood)
            return {"workflow": "MODE D: Lyrics + Chord Progression", "chord_sheet": chords}

        elif code in ("E", "MODE_E", "MODE E", "LYRICS_VOCAL"):
            lyrics = kwargs.get("lyrics", "तिमी नै मेरो माया\nमेरो मनको बाँसुरीमा तिम्रो मीठो भाका")
            lines = [l.strip() for l in lyrics.split("\n") if l.strip()]
            breath_plan = self.plan_breath_management(lines)
            registers = self.register_engine.get_register_map_for_song()
            ornaments = self.ornament_engine.recommend_ornaments_for_section("Chorus", "romantic")
            return {
                "workflow": "MODE E: Lyrics + Complete Vocal Direction",
                "breath_management": breath_plan,
                "vocal_registers": registers,
                "recommended_ornaments": ornaments,
            }

        elif code in ("F", "MODE_F", "MODE F", "COMPLETE_COMPOSITION"):
            idea = kwargs.get("idea", "Mountain love under the stars")
            voice = kwargs.get("singer_voice_type", "baritone")
            song = self.write_song(idea, lang, genre)
            scale = self.scale_engine.recommend_scale_and_key(song.mood, voice)
            chords = self.chord_engine.get_song_chord_sheet(scale["root_pitch"], song.mood)
            melody = self.melody_engine.plan_section_melody("Chorus", scale["root_pitch"])
            return {
                "workflow": "MODE F: Complete Song Composition",
                "song": song,
                "scale_and_key": scale,
                "chord_progressions": chords,
                "chorus_melody_contour": melody,
            }

        elif code in ("G", "MODE_G", "MODE G", "MUSIC_PRODUCTION_SHEET"):
            idea = kwargs.get("idea", "Love across mountain trails")
            lang = kwargs.get("language_mode", self.default_language)
            genre = kwargs.get("genre", Genre.FOLK)
            voice = kwargs.get("singer_voice_type", "baritone")
            song = self.write_song(idea, lang, genre)
            sheet = self.generate_music_direction_sheet(song, voice)
            return {"workflow": "MODE G: Professional Music Production Sheet", "music_direction_sheet": sheet}

        elif code in ("H", "MODE_H", "MODE H", "VOCAL_TRAINING"):
            voice = kwargs.get("singer_voice_type", "baritone")
            lang = kwargs.get("language", "nepali")
            warmup = self.recording_engine.get_recording_checklist()["vocal_warmup"]
            vowels = self.resonance_engine.get_vowel_modification_tips()
            diction = self.articulation_engine.get_articulation_guidance(lang)
            return {
                "workflow": "MODE H: Vocal Training and Performance Guidance",
                "voice_type": voice,
                "warmup_exercises": warmup,
                "vowel_modifications": vowels,
                "diction_rules": diction,
            }

        elif code in ("I", "MODE_I", "MODE I", "SONG_ANALYSIS"):
            lyrics = kwargs.get("lyrics", "मेरो मनको बाँसुरीमा तिम्रो मीठो भाका")
            lang = kwargs.get("language_mode", self.default_language)
            analysis = self.execute_creative_mode(CreativeMode.LYRIC_ANALYZER, lyrics=lyrics, language_mode=lang)
            return {"workflow": "MODE I: Existing Song Analysis", "analysis": analysis}

        elif code in ("J", "MODE_J", "MODE J", "SUNO_UDIO_PREP"):
            idea = kwargs.get("idea", "Epic cinematic adventure")
            lang = kwargs.get("language_mode", self.default_language)
            genre = kwargs.get("genre", Genre.CINEMATIC)
            song = self.write_song(idea, lang, genre)
            prompts = self.generate_multi_persona_prompts(song)
            return {"workflow": "MODE J: Suno/Udio Music Generation Preparation", "prompts": prompts}

        else:
            raise ValueError(f"Unknown interactive workflow mode: {workflow_code}")

    # --- v2.1 Universal Music Notation, Score Orchestration & Audio Preview ---

    def create_notation_score(
        self,
        title: str,
        lyric_line: str,
        sargam_tokens: List[str],
        root_key: str = "C",
        scale_or_raga: str = "Major",
        bpm: int = 90,
        taal_name: str = "Keharwa",
        time_signature: Tuple[int, int] = (4, 4),
        beats_per_note: float = 1.0
    ) -> NotationScore:
        """Construct a structured NotationScore from lyrical line and sargam notes."""
        notes = self.notation_converter.align_lyrics_and_notes(
            lyric_line=lyric_line,
            sargam_tokens=sargam_tokens,
            root_key=root_key,
            beat_duration=beats_per_note
        )

        # Chunk notes into measures according to time signature
        measure_len = float(time_signature[0])
        measures: List[NotationMeasure] = []
        cur_notes: List[NotationNote] = []
        cur_beats = 0.0
        m_num = 1

        for n in notes:
            cur_notes.append(n)
            cur_beats += n.beats
            if cur_beats >= measure_len:
                measures.append(NotationMeasure(
                    measure_number=m_num,
                    time_signature=time_signature,
                    notes=cur_notes
                ))
                cur_notes = []
                cur_beats = 0.0
                m_num += 1

        if cur_notes:
            measures.append(NotationMeasure(
                measure_number=m_num,
                time_signature=time_signature,
                notes=cur_notes
            ))

        return NotationScore(
            title=title,
            root_key=root_key,
            scale_or_raga=scale_or_raga,
            bpm=bpm,
            time_signature=time_signature,
            taal_name=taal_name,
            measures=measures
        )

    def generate_complete_score(
        self,
        score: NotationScore
    ) -> Dict[str, Any]:
        """Generate all 8 notation sheets, MusicXML, and validation diagnostics."""
        return self.score_orchestrator.generate_complete_score_package(score)

    def export_score_musicxml(self, score: NotationScore, output_path: Optional[str] = None) -> str:
        """Export a NotationScore to MusicXML 3.1."""
        return self.score_orchestrator.export_musicxml(score, output_path)

    def generate_melody_and_audio_preview(
        self,
        melody_notes: List[Tuple[str, float]],
        output_base_path: str,
        chords: Optional[List[str]] = None,
        lyrics: Optional[List[str]] = None,
        bpm: int = 90
    ) -> Dict[str, Any]:
        """Generate both multi-track MIDI and pure-Python synthesized WAV audio preview."""
        return self.melody_preview_manager.generate_preview_package(
            melody_notes=melody_notes,
            output_base_path=output_base_path,
            chords=chords,
            lyrics=lyrics,
            bpm=bpm
        )

    def check_vocal_safety(
        self,
        notes: List[NotationNote],
        singer_id: Optional[str] = None,
        bpm: int = 90
    ) -> Dict[str, Any]:
        """Evaluate a sequence of musical notes for physiological vocal safety."""
        profile = self.singer_profile_manager.get_profile(singer_id) if singer_id else None
        return self.vocal_safety_analyzer.evaluate_vocal_safety(notes, singer_profile=profile, bpm=bpm)

    # --- v2.2 Professional Language, Prosody, Rap & Vocal Intelligence Methods ---

    def validate_language_ratio(
        self,
        lyrics: str,
        method: str = "word"
    ) -> Dict[str, Any]:
        """Validate multilingual language distribution across word, line, bar, or section methods."""
        m_enum = RatioMethod.WORD
        if method.lower() == "line":
            m_enum = RatioMethod.LINE
        elif method.lower() == "bar":
            m_enum = RatioMethod.BAR
        elif method.lower() == "section":
            m_enum = RatioMethod.SECTION
        return self.ratio_validator.validate_ratio(lyrics, method=m_enum)

    def analyze_prosody(
        self,
        line: str,
        language: str = "nepali",
        spoken_mode: bool = True
    ) -> Dict[str, Any]:
        """Phonetic prosody, spoken vs written syllables, and consonant cluster friction."""
        return self.advanced_prosody_engine.analyze_line_prosody(line, language=language, spoken_mode=spoken_mode)

    def analyze_rap_flow(
        self,
        bars: List[str],
        bpm: int = 92,
        genre_key: str = "boom_bap",
        language: str = "nepali"
    ) -> Dict[str, Any]:
        """Analyze rap flow, syllables per beat/bar, cadence pocket, and breath balance."""
        return self.rap_flow_analyzer.analyze_verse_flow(bars, bpm=bpm, genre_key=genre_key, language=language)

    def analyze_rap_rhymes(
        self,
        lines: List[str]
    ) -> Dict[str, Any]:
        """Discover multisyllabic rhyme schemes, compound rhymes, and internal rhyme chains."""
        return self.rap_rhyme_engine.analyze_rap_rhymes(lines)

    def generate_rap_performance_sheet(
        self,
        bars: List[str],
        default_intensity: str = "Aggressive Chest Voice",
        language: str = "nepali"
    ) -> List[Dict[str, Any]]:
        """Generate performance tags, delivery cues, ad-libs, and breath markers for rap verses."""
        return self.rap_performance_director.generate_performance_sheet(bars, default_intensity=default_intensity, language=language)

    def improve_lyrics_tiered(
        self,
        lyrics: str,
        level: str = "professional_refinement",
        language_mode: LanguageMode = LanguageMode.NEPALI
    ) -> Dict[str, Any]:
        """Multi-tier lyric editing (Light Polish, Professional Refinement, Creative Rewrite) with meaning preservation."""
        lvl_enum = EditingLevel.PROFESSIONAL_REFINEMENT
        if level.lower() in ("light", "light_polish"):
            lvl_enum = EditingLevel.LIGHT_POLISH
        elif level.lower() in ("creative", "creative_rewrite"):
            lvl_enum = EditingLevel.CREATIVE_REWRITE
        return self.meaning_engine.process_lyrics(lyrics, level=lvl_enum, language_mode=language_mode)

    def evaluate_vocal_singability(
        self,
        lyrics: str,
        persona: str = "rap_vocalist",
        tempo_bpm: int = 90,
        singer_id: Optional[str] = None
    ) -> Dict[str, Any]:
        """Assess vocal articulation friction, tongue-twisters, and persona-specific tracking direction."""
        p_enum = VocalPersona.RAP_VOCALIST
        if persona.lower() == "male_solo":
            p_enum = VocalPersona.MALE_SOLO
        elif persona.lower() == "female_solo":
            p_enum = VocalPersona.FEMALE_SOLO
        elif persona.lower() == "duet":
            p_enum = VocalPersona.DUET
        elif persona.lower() == "choir_backing":
            p_enum = VocalPersona.CHOIR_BACKING
        profile = self.singer_profile_manager.get_profile(singer_id) if singer_id else None
        return self.singability_engine.evaluate_singability(lyrics, persona=p_enum, tempo_bpm=tempo_bpm, singer_profile=profile)

    def audit_song_quality(
        self,
        lyrics: str,
        language: str = "nepali",
        bpm: int = 92,
        genre_key: str = "boom_bap"
    ) -> Dict[str, Any]:
        """Run complete 11-category quality control audit with explicit PASS/WARNING/FAIL statuses."""
        return self.unified_qc_engine.audit_song(lyrics, language=language, bpm=bpm, genre_key=genre_key)

    def suggest_alternative_words(
        self,
        target_concept: str,
        target_syllables: int,
        language: str = "nepali"
    ) -> List[Dict[str, Any]]:
        """Suggest meaning-preserving synonyms matching an exact syllable count."""
        return self.word_suggester.suggest_alternatives(target_concept, target_syllables, language=language)

    def transliterate_roman(
        self,
        text: str
    ) -> Dict[str, Any]:
        """Phonetically count syllables and approximate Devanagari from Roman script."""
        detected = self.roman_engine.detect_roman_language(text)
        syl = self.roman_engine.count_roman_syllables(text)
        approx = " ".join(self.roman_engine.roman_to_devanagari_approx(w) for w in text.split())
        return {
            "text": text,
            "detected_language": detected,
            "syllable_count": syl,
            "devanagari_approx": approx
        }

    def audit_semantic_intent(
        self,
        original_lyrics: str,
        revised_lyrics: str
    ) -> Dict[str, Any]:
        """Audit semantic invariance, polarity, and metaphors between original and revised lyrics (v2.4)."""
        from uas.workflow.meaning import SemanticIntentAuditor
        auditor = SemanticIntentAuditor()
        return auditor.audit_semantic_intent(original_lyrics, revised_lyrics)

    def generate_validation_package(
        self,
        framework: str = "native_speaker",
        candidates: Optional[List[str]] = None,
        export_format: str = "json"
    ) -> str:
        """Generate validation templates or package reports across v2.4 validation frameworks."""
        import json
        candidates = candidates or []
        export_format = export_format.lower()
        if framework == "native_speaker":
            from uas.validation.native_speaker import NativeSpeakerValidationFramework
            ns = NativeSpeakerValidationFramework()
            if candidates:
                item_list = [{"id": f"cand_{i+1}", "text": text} for i, text in enumerate(candidates)]
                pkg = ns.generate_blind_review_package(item_list)
                return json.dumps(pkg, ensure_ascii=False, indent=2)
            elif export_format == "csv":
                return ns.generate_csv_template()
            elif export_format == "json":
                return ns.generate_json_template()
            else:
                return json.dumps(ns.compute_validation_report(), ensure_ascii=False, indent=2)

        elif framework == "real_beat":
            from uas.validation.real_beat import RealBeatValidationFramework
            rb = RealBeatValidationFramework()
            if export_format == "csv":
                return rb.generate_csv_template()
            elif export_format == "json":
                return rb.generate_json_template()
            else:
                return json.dumps(rb.evaluate_beat_compatibility(), ensure_ascii=False, indent=2)

        elif framework == "human_creativity":
            from uas.validation.human_creativity import HumanCreativityEvaluationFramework
            hc = HumanCreativityEvaluationFramework()
            if candidates:
                item_list = [{"id": f"song_{i+1}", "text": text} for i, text in enumerate(candidates)]
                pkg = hc.generate_blind_creativity_package(item_list)
                return json.dumps(pkg, ensure_ascii=False, indent=2)
            elif export_format == "csv":
                return hc.generate_csv_template()
            elif export_format == "json":
                return hc.generate_json_template()
            else:
                return json.dumps(hc.compute_creativity_report(), ensure_ascii=False, indent=2)

        elif framework == "unified_dashboard":
            from uas.validation.dashboard import UnifiedValidationDashboard
            dash = UnifiedValidationDashboard()
            if export_format == "markdown":
                return dash.to_markdown()
            elif export_format == "csv":
                return dash.to_csv()
            else:
                return dash.to_json()
        else:
            return json.dumps({"error": f"Unsupported framework: {framework}"})
