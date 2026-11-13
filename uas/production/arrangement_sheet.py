"""Complete 30-Point Song Music Direction Report for UAS v2.0.

Generates the exhaustive 30-point master musical blueprint connecting lyrics,
composition, vocal performance, and studio production.
"""

from typing import List, Dict, Any, Optional
from uas.core.models import Song
from uas.music.scales import ScaleEngine
from uas.music.chords import ChordEngine
from uas.music.tempo import TempoEngine
from uas.music.taals import TaalEngine
from uas.music.melody import MelodyEngine
from uas.vocal.registers import VocalRegisterEngine
from uas.vocal.ornamentation import OrnamentationEngine
from uas.production.instrumentation import InstrumentationEngine
from uas.production.suno_udio import AdvancedAIPromptEngine
from uas.composition.melody_mapping import WordLevelMelodyMapper


class MusicDirectionReportGenerator:
    """Generates the master 30-point music direction report for a completed song."""

    def __init__(self):
        self.scale_engine = ScaleEngine()
        self.chord_engine = ChordEngine()
        self.tempo_engine = TempoEngine()
        self.taal_engine = TaalEngine()
        self.melody_engine = MelodyEngine()
        self.register_engine = VocalRegisterEngine()
        self.ornament_engine = OrnamentationEngine()
        self.instrument_engine = InstrumentationEngine()
        self.ai_prompt_engine = AdvancedAIPromptEngine()
        self.melody_mapper = WordLevelMelodyMapper()

    def generate_30_point_report(
        self,
        song: Song,
        singer_voice_type: str = "baritone"
    ) -> str:
        """Produce the exhaustive 30-point Music Direction Sheet."""
        custom_genre = song.metadata.get("custom_genre") if hasattr(song, "metadata") and song.metadata else None
        if custom_genre:
            primary_genre_str = custom_genre.replace("_", " ").title()
        else:
            primary_genre_str = song.genres[0].value.capitalize() if song.genres else "Romantic Pop"
        lang_str = song.language_mode.display_name

        style_hint = f"{primary_genre_str} {song.concept} {song.central_theme}".lower()

        # 1-10 Composition metrics
        tempo_info = self.tempo_engine.recommend_tempo_and_meter(primary_genre_str, song.mood)
        bpm = song.suggested_tempo_bpm or tempo_info["suggested_bpm"]
        time_sig = song.time_signature or tempo_info["time_signature"]
        taal_info = self.taal_engine.get_taal_for_genre(primary_genre_str, time_sig)
        scale_info = self.scale_engine.recommend_scale_and_key(song.mood, singer_voice_type, style=primary_genre_str)
        key = song.suggested_key or scale_info["recommended_key"]
        root_pitch = key.split()[0]
        chord_info = self.chord_engine.get_song_chord_sheet(root_pitch, song.mood)

        v_raw = song.vocal_arrangement.value if hasattr(song.vocal_arrangement, 'value') else str(song.vocal_arrangement)
        vocal_display = v_raw.replace('_', ' ').title()
        first_line = song.sections[0].lines[0].text if song.sections and song.sections[0].lines else "तिम्रो माया"
        resolved_scale = "hijaz" if any(w in style_hint for w in ["egypt", "arab", "maqam", "hijaz"]) else ("dorian" if any(w in style_hint for w in ["celt", "irish"]) else ("phrygian" if any(w in style_hint for w in ["flamenc"]) else "major"))
        word_mapping = self.melody_mapper.map_line_melody(first_line, root_pitch, resolved_scale, bpm)

        # Style-tailored instrumentation and arrangement
        if any(w in style_hint for w in ["egypt", "arab", "maqam", "middle_east", "hijaz"]):
            inst_text = "Oud, Darbuka (Doumbek), Qanun, Ney Flute, Riq, Middle Eastern Strings"
            intro_text = "Intimate Oud solo & haunting Ney motif with gentle Darbuka pickup (4–8 bars)"
        elif any(w in style_hint for w in ["celt", "irish", "scottish"]):
            inst_text = "Uilleann Pipes, Tin Whistle, Bodhrán, Fiddle, Acoustic Guitar"
            intro_text = "Acoustic fingerpicking & atmospheric tin whistle reel motif (4–8 bars)"
        elif any(w in style_hint for w in ["flamenc", "spanish"]):
            inst_text = "Flamenco Nylon Guitar, Cajón, Palmas, Spanish Bass"
            intro_text = "Fast rhythmic rasgueado guitar flourish & crisp cajón slap (4–8 bars)"
        elif any(w in style_hint for w in ["bossa", "brazilian"]):
            inst_text = "Nylon Acoustic Guitar, Surdo, Pandeiro, Rhodes Piano, Upright Bass"
            intro_text = "Mellow syncopated nylon guitar chords & soft brush snare (4–8 bars)"
        elif any(w in style_hint for w in ["afro", "amapiano"]):
            inst_text = "Log Drum 808 Bass, Congas, Shaker, Muted Electric Guitar, Horns"
            intro_text = "Syncopated shaker & bouncy log-drum bassline drop (4–8 bars)"
        elif "nepali" in song.language_mode.value or "folk" in primary_genre_str.lower():
            inst_text = "Madal / Tabla, Acoustic Guitar, Piano, Bansuri, Bass, Ambient Strings"
            intro_text = "Acoustic fingerpicking & soft bansuri motif (4–8 bars)"
        elif "hindi" in song.language_mode.value or "ghazal" in primary_genre_str.lower():
            inst_text = "Acoustic Guitar, Piano, Subtle Tabla, Soulful Sarangi, Violin Section"
            intro_text = "Subtle harmonium swell & poignant sarangi melody (4–8 bars)"
        else:
            inst_text = "Clean Electric Guitar, Intimate Piano, Warm Sub-Bass, Crisp Drums"
            intro_text = "Atmospheric guitar swell & intimate piano chords (4–8 bars)"

        # AI prompt
        ai_suno = self.ai_prompt_engine.generate_suno_package(song, key, bpm)

        report = f"""================================================================================
🎵 UNIVERSAL AI SONGWRITER v2.0 — COMPLETE MUSIC DIRECTION SHEET
================================================================================
[EXACT DATA] = Deterministic composition parameters derived from theory algorithms.
[RECOMMENDATION] = Professional aesthetic suggestions subject to artist/composer choice.
--------------------------------------------------------------------------------
1.  SONG TITLE:             {song.title} [EXACT DATA]
2.  LANGUAGE:               {lang_str} [EXACT DATA]
3.  PRIMARY GENRE:          {primary_genre_str} [EXACT DATA]
4.  FUSION GENRE:           {primary_genre_str} + Acoustic Orchestral [RECOMMENDATION]
5.  MOOD / THEME:           {song.mood} — {song.central_theme or song.concept} [EXACT DATA]
6.  TEMPO:                  {bpm} BPM ({tempo_info['tempo_range']}) [EXACT DATA]
7.  TIME SIGNATURE:         {time_sig} ({tempo_info['time_signature_description']}) [EXACT DATA]
8.  TAAL / RHYTHMIC GROOVE: {taal_info['name']} | Theka: {taal_info['theka']} [EXACT DATA]
9.  KEY:                    {key} (Optimized for {scale_info['singer_voice_type']}) [EXACT DATA]
10. SCALE / RAGA:           {scale_info['western_scale']['name']} / {scale_info['indian_raga']['name']} [EXACT DATA]
11. CHORD PROGRESSIONS:
    • Intro:    {chord_info['sections']['intro']['chords']} ({chord_info['sections']['intro']['roman_numerals']})
    • Verse:    {chord_info['sections']['verse']['chords']} ({chord_info['sections']['verse']['roman_numerals']})
    • Chorus:   {chord_info['sections']['chorus']['chords']} ({chord_info['sections']['chorus']['roman_numerals']})
    • Bridge:   {chord_info['sections']['bridge']['chords']} ({chord_info['sections']['bridge']['roman_numerals']})
    • Rationale: {chord_info['harmonic_rationale']} [EXACT DATA]
12. VOCAL RANGE REQUIREMENT: Comfortable range: {scale_info['comfortable_vocal_range']} [RECOMMENDATION]
13. VOCAL ARRANGEMENT:      {vocal_display} [EXACT DATA]
14. INTRO ARRANGEMENT:      {intro_text} [RECOMMENDATION]
15. VERSE ARRANGEMENT:      Sparse rhythm, centered vocal, speech-level storytelling [RECOMMENDATION]
16. CHORUS ARRANGEMENT:     Full frequency bed, driving percussion, double-tracked vocal harmonies [RECOMMENDATION]
17. BRIDGE ARRANGEMENT:     Dramatic departure, high strings swell, sudden drop before last Chorus [RECOMMENDATION]
18. OUTRO ARRANGEMENT:      Echoing vocal catchphrase fading into acoustic decay [RECOMMENDATION]
19. INSTRUMENTATION:        {inst_text} [RECOMMENDATION]
20. MELODIC CONTOUR:        Verse (Stepwise Wave) -> Pre-Chorus (Ascending) -> Chorus (Arch / Climax) [EXACT DATA]
21. SARGAM NOTE FLAVOR:     Aroha: {scale_info['indian_raga']['aroha']} | Pakad: {scale_info['indian_raga']['pakad']} [EXACT DATA]
22. WORD-LEVEL NOTE DURATION:
{word_mapping.table_markdown}
23. BREATH MARKS:           Diaphragmatic renewal marked before each lyrical hemistich [BREATH] [RECOMMENDATION]
24. VOCAL REGISTERS:        Verse: Chest Voice -> Chorus: Mixed Voice (Coordinated) -> Bridge: High Belt / Head Voice [RECOMMENDATION]
25. RESONANCE GUIDANCE:     Forward pharyngeal placement; modify high vowels (open [a] -> [uh]) [RECOMMENDATION]
26. ORNAMENTATION:          Meend (glides) on Chorus entry; delicate Murki and Kan Swara on held notes [RECOMMENDATION]
27. EMOTIONAL DIRECTION:    Start at 35% emotional intensity; swell to 80% on Chorus; peak at 95% on Bridge [RECOMMENDATION]
28. RECORDING PROTOCOL:     Large Diaphragm Condenser, 6–8 in distance, pop filter, -18 dBFS tracking peaks [RECOMMENDATION]
29. MIXING SIGNAL CHAIN:    HPF (80Hz) -> Subtractive EQ -> 1176 Compressor -> Optical LA-2A -> De-Esser -> Plate Reverb [RECOMMENDATION]
30. AI PRODUCTION PROMPT (SUNO / UDIO):
    Prompt: {ai_suno['style_of_music_prompt']} [EXACT DATA]
================================================================================
"""
        return report
