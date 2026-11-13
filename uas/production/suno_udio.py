"""Advanced AI Music Production and Multi-Persona Prompt Engine for UAS v2.0.

Generates specialized, tailored production outputs for:
1. Suno AI (v3.5 / v4 prompt brackets and tags)
2. Udio AI (v1 / v1.5 prompt style tags)
3. Human Music Composer (Harmonic and melodic blueprint)
4. Music Studio Producer (Arrangement and tracking cheat sheet)
5. Recording Vocalist (Lyric sheet with breath marks, registers, and delivery cues)
"""

from typing import List, Dict, Any, Optional
from uas.core.models import Song, SongSection
from uas.core.enums import VocalCue, SongSectionType
from uas.music.theory import MusicTheory


class AdvancedAIPromptEngine:
    """Generates distinct, production-tailored specifications for AI music engines and human collaborators."""

    def generate_suno_package(self, song: Song, key: str = "C Major", bpm: int = 90) -> Dict[str, str]:
        """Format prompt and lyrics specifically for Suno AI generation."""
        custom_genre = song.metadata.get("custom_genre") if hasattr(song, "metadata") and song.metadata else None
        if custom_genre:
            genres = custom_genre.replace("_", " ").title()
        else:
            genres = ", ".join(g.value.capitalize() if hasattr(g, 'value') else str(g).capitalize() for g in song.genres)
        v_raw = song.vocal_arrangement.value if hasattr(song.vocal_arrangement, 'value') else str(song.vocal_arrangement)
        vocal = v_raw.replace("_", " ").title()

        # Check style context for instrumentation
        style_context = f"{genres} {song.concept} {song.central_theme}".lower()
        instruments = []
        if any(w in style_context for w in ["egypt", "arab", "maqam", "middle_east", "hijaz"]):
            instruments = ["Oud", "Darbuka (Doumbek)", "Qanun", "Ney flute", "Riq", "Warm strings"]
        elif any(w in style_context for w in ["celt", "irish", "scottish"]):
            instruments = ["Uilleann pipes", "Tin whistle", "Bodhrán", "Fiddle", "Acoustic guitar"]
        elif any(w in style_context for w in ["flamenc", "spanish", "andalusian"]):
            instruments = ["Flamenco guitar", "Cajón", "Palmas", "Upright bass"]
        elif any(w in style_context for w in ["bossa", "brazilian", "samba"]):
            instruments = ["Nylon acoustic guitar", "Surdo", "Pandeiro", "Warm Rhodes piano"]
        elif any(w in style_context for w in ["afro", "amapiano"]):
            instruments = ["Log drum 808 bass", "Congas", "African shaker", "Muted electric guitar"]
        elif any(w in style_context for w in ["country", "bluegrass"]):
            instruments = ["Acoustic guitar", "Pedal steel guitar", "Fiddle", "Banjo", "Brushed drums"]
        elif any(w in style_context for w in ["r_and_b", "rnb", "soul"]):
            instruments = ["Smooth Rhodes piano", "Warm 808 sub-bass", "Crisp snare", "Muted guitar"]
        elif any(w in style_context for w in ["hip_hop", "boom_bap", "rap"]):
            instruments = ["Boom-bap drum groove", "Vinyl chops", "Sub-bass", "Scratch cuts"]

        inst_str = f", {', '.join(instruments)}" if instruments else ""

        style_prompt = (
            f"{genres}, {song.mood}, {bpm} BPM, Key of {key}, {vocal}{inst_str}, "
            f"studio production, emotional melodic vocal, clear articulation, crisp mix"
        )

        lyrics_blocks = ["[Intro]\n[Gentle acoustic motif]"]
        for sec in song.sections:
            v_val = sec.vocal_assignment.value if hasattr(sec.vocal_assignment, 'value') else str(sec.vocal_assignment)
            v_cue = f" [{v_val}]" if v_val != "Lead Vocal" else ""
            sec_type = sec.section_type.value if hasattr(sec.section_type, 'value') else str(sec.section_type)
            header = f"[{sec_type.capitalize()}]{v_cue}"
            lines_str = "\n".join(l.text for l in sec.lines)
            lyrics_blocks.append(f"{header}\n{lines_str}")
        lyrics_blocks.append("[Outro]\n[Fade Out]\n[End]")

        return {
            "style_of_music_prompt": style_prompt,
            "lyrics_box_content": "\n\n".join(lyrics_blocks),
            "disclaimer": "Note: AI music engines like Suno follow broad style and tag directives; exact pitch and chord voicings may vary."
        }

    def generate_udio_package(self, song: Song, key: str = "C Major", bpm: int = 90) -> Dict[str, str]:
        """Format prompt and lyrics specifically for Udio AI generation."""
        custom_genre = song.metadata.get("custom_genre") if hasattr(song, "metadata") and song.metadata else None
        if custom_genre:
            genre_tags = [custom_genre.replace("_", " ").lower()]
        else:
            genre_tags = [g.value if hasattr(g, 'value') else str(g) for g in song.genres]
        v_raw = song.vocal_arrangement.value if hasattr(song.vocal_arrangement, 'value') else str(song.vocal_arrangement)
        style_context = f"{' '.join(genre_tags)} {song.concept} {song.central_theme}".lower()
        if any(w in style_context for w in ["egypt", "arab", "maqam", "middle_east", "hijaz"]):
            genre_tags.extend(["oud", "darbuka", "ney flute", "maqam"])
        elif any(w in style_context for w in ["celt", "irish", "scottish"]):
            genre_tags.extend(["celtic folk", "uilleann pipes", "bodhran"])
        elif any(w in style_context for w in ["flamenc", "spanish"]):
            genre_tags.extend(["flamenco", "spanish guitar", "palmas"])
        elif any(w in style_context for w in ["bossa", "brazilian"]):
            genre_tags.extend(["bossa nova", "nylon guitar", "brazilian percussion"])
        elif any(w in style_context for w in ["afro", "amapiano"]):
            genre_tags.extend(["afrobeats", "log drum", "african percussion"])

        tags = [
            f"{song.language_mode.display_name if hasattr(song.language_mode, 'display_name') else str(song.language_mode)}",
            f"{', '.join(genre_tags)}",
            f"{song.mood.lower()}",
            f"{bpm} bpm",
            f"{v_raw.replace('_', ' ')}",
            "expressive melodic phrasing",
            "studio quality recording"
        ]
        prompt = ", ".join(tags)

        lyrics_blocks = []
        for sec in song.sections:
            sec_type = sec.section_type.value if hasattr(sec.section_type, 'value') else str(sec.section_type)
            header = f"[{sec_type.title()}]"
            lines_str = "\n".join(l.text for l in sec.lines)
            lyrics_blocks.append(f"{header}\n{lines_str}")

        return {
            "prompt_tags": prompt,
            "lyrics_content": "\n\n".join(lyrics_blocks),
            "disclaimer": "Note: Udio uses prompt tag weights; ensure prompt string does not exceed platform character limits."
        }

    def generate_human_composer_brief(self, song: Song, key: str = "C Major", bpm: int = 90) -> str:
        """Technical composition brief for a human music composer or arranger."""
        return (
            f"COMPOSER BRIEF: {song.title}\n"
            f"==================================================\n"
            f"• Key & Tonality:     {key}\n"
            f"• Recommended BPM:    {bpm} BPM\n"
            f"• Time Signature:     {song.time_signature}\n"
            f"• Primary Emotion:    {song.mood}\n"
            f"• Concept / Theme:    {song.central_theme or song.concept}\n"
            f"• Vocal Formation:    {song.vocal_arrangement.value.replace('_', ' ').title()}\n"
            f"• Melodic Objective:  Create a high-recall chorus hook with ascending pre-chorus tension and a dynamic bridge departure.\n"
            f"• Harmonization:      Diatonic progression with poignant borrowed chords (e.g. minor iv) at emotional peaks.\n"
        )

    def generate_music_producer_sheet(self, song: Song, key: str = "C Major", bpm: int = 90) -> str:
        """Studio production and tracking blueprint for the music producer and recording engineer."""
        return (
            f"STUDIO PRODUCER CHEAT SHEET: {song.title}\n"
            f"==================================================\n"
            f"• Tracking Tempo:     {bpm} BPM (Click Track enabled)\n"
            f"• Root Key:           {key}\n"
            f"• Lead Vocal Mic:     Large Diaphragm Condenser / Dynamic SM7B with pop filter at 6–8 inches\n"
            f"• Headroom:           Preamp set for peaks between -18 dBFS and -12 dBFS\n"
            f"• Layering:           2x Double-tracked Chorus (panned hard L/R at -8 dB), Dedicated Harmony passes\n"
            f"• Mix Target:         -14 LUFS integrated, dynamic vocal riding faders into compressor\n"
        )

    def generate_vocalist_performance_sheet(self, song: Song) -> str:
        """Complete lyric sheet tailored for the vocalist with breath marks, registers, and delivery tips."""
        blocks = [f"VOCALIST PERFORMANCE SHEET: {song.title}\n=================================================="]
        for sec in song.sections:
            blocks.append(f"\n[{sec.display_title}] (Cue: {sec.vocal_assignment.value})")
            if sec.performance_notes:
                blocks.append(f"• Delivery Tip: {sec.performance_notes}")
            for l in sec.lines:
                blocks.append(f"  [BREATH] {l.text}")
        return "\n".join(blocks)
