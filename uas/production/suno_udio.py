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
        genres = ", ".join(g.value.capitalize() if hasattr(g, 'value') else str(g).capitalize() for g in song.genres)
        v_raw = song.vocal_arrangement.value if hasattr(song.vocal_arrangement, 'value') else str(song.vocal_arrangement)
        vocal = v_raw.replace("_", " ").title()

        style_prompt = (
            f"{genres}, {song.mood}, {bpm} BPM, Key of {key}, {vocal}, "
            f"studio production, emotional melodic vocal, clear articulation, crisp acoustic mix"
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
        genre_tags = [g.value if hasattr(g, 'value') else str(g) for g in song.genres]
        v_raw = song.vocal_arrangement.value if hasattr(song.vocal_arrangement, 'value') else str(song.vocal_arrangement)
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
