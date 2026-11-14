"""Suno and Udio Music Generation Formatter.

Generates optimized prompt tags, structural meta-tags, and cleanly formatted lyrics
specifically tuned for AI music engines like Suno and Udio.
"""

from typing import List, Dict, Any
from uas.core.models import Song, SongSection
from uas.core.enums import SongSectionType, VocalCue
from uas.production.suno_udio import sanitize_notation_for_ai, generate_suno_custom_controls


class SunoUdioExporter:
    """Formats songs for instant copy-pasting into Suno and Udio generation prompts."""

    def generate_style_prompt(self, song: Song) -> str:
        """Create the style of music prompt for Suno / Udio text box."""
        custom_genre = song.metadata.get("custom_genre") if hasattr(song, "metadata") and song.metadata else None
        if custom_genre:
            genres_str = custom_genre.replace("_", " ").title()
        else:
            genres_str = ", ".join(g.value.capitalize() for g in song.genres)
        lang_str = song.language_mode.display_name
        vocal_str = song.vocal_arrangement.value.replace("_", " ").title()
        bpm_str = f"{song.suggested_tempo_bpm} BPM" if song.suggested_tempo_bpm else "Mid-tempo"
        key_str = song.suggested_key or "Melodic"

        # Check musical style first (cross-cultural priority)
        style_context = f"{genres_str} {song.concept} {song.central_theme}".lower()
        instruments = []
        if any(w in style_context for w in ["egypt", "arab", "maqam", "middle_east", "hijaz"]):
            instruments.extend(["Oud", "Darbuka (Doumbek)", "Qanun", "Ney flute", "Riq", "Warm strings"])
        elif any(w in style_context for w in ["celt", "irish", "scottish"]):
            instruments.extend(["Uilleann pipes", "Tin whistle", "Bodhrán", "Fiddle", "Acoustic guitar"])
        elif any(w in style_context for w in ["flamenc", "spanish", "andalusian"]):
            instruments.extend(["Flamenco nylon guitar", "Cajón", "Palmas (handclaps)", "Spanish bass"])
        elif any(w in style_context for w in ["bossa", "brazilian", "samba"]):
            instruments.extend(["Nylon acoustic guitar", "Surdo", "Pandeiro", "Warm Rhodes piano", "Upright bass"])
        elif any(w in style_context for w in ["afro", "amapiano"]):
            instruments.extend(["Log drum 808 bass", "Congas", "African shaker", "Muted electric guitar", "Warm brass"])
        elif any(w in style_context for w in ["country", "bluegrass", "americana"]):
            instruments.extend(["Acoustic guitar", "Pedal steel guitar", "Fiddle", "Banjo", "Upright bass", "Brushed drums"])
        elif any(w in style_context for w in ["r_and_b", "rnb", "soul"]):
            instruments.extend(["Smooth Rhodes piano", "Warm 808 sub-bass", "Crisp snare", "Muted guitar", "Silky vocal harmonies"])
        elif any(w in style_context for w in ["hip_hop", "boom_bap", "rap"]):
            instruments.extend(["Heavy boom-bap drums", "Vintage vinyl chops", "Warm acoustic bassline", "Clean scratch cuts"])
        elif "nepali" in song.language_mode.value or "folk" in [g.value for g in song.genres]:
            instruments.extend(["Bansuri flute", "Acoustic guitar", "Soft Madal groove", "Warm strings"])
        elif "hindi" in song.language_mode.value or "ghazal" in [g.value for g in song.genres]:
            instruments.extend(["Acoustic guitar", "Piano", "Subtle Tabla", "Soulful Sarangi", "Violin section"])
        else:
            instruments.extend(["Clean electric guitar", "Intimate piano", "Warm sub-bass", "Crisp drums"])

        instrument_str = ", ".join(instruments)

        return (
            f"{genres_str}, {song.mood}, {bpm_str}, Key of {key_str}, "
            f"{vocal_str}, {instrument_str}, emotional, studio quality, clear melodic vocal"
        )

    def generate_lyrics_with_tags(self, song: Song) -> str:
        """Format lyrics with structural AI tags recognized by Suno and Udio."""
        blocks = []

        # Intro tag
        blocks.append("[Intro]\n[Acoustic intro, gentle melody]")

        for sec in song.sections:
            tag_name = self._map_section_tag(sec.section_type)
            vocal_tag = f"[{sec.vocal_assignment.value}]" if sec.vocal_assignment != VocalCue.LEAD else ""

            header = f"[{tag_name}]"
            if vocal_tag:
                header += f" {vocal_tag}"

            lines_str = "\n".join(line.text for line in sec.lines)
            blocks.append(f"{header}\n{lines_str}")

        # Outro tag
        blocks.append("[Outro]\n[Melodic fade out, gentle acoustic chords]\n[Fade Out]\n[End]")

        raw_lyrics = "\n\n".join(blocks)
        return sanitize_notation_for_ai(raw_lyrics)

    def _map_section_tag(self, section_type: SongSectionType) -> str:
        mapping = {
            SongSectionType.INTRO: "Intro",
            SongSectionType.VERSE_1: "Verse 1",
            SongSectionType.PRE_CHORUS: "Pre-Chorus",
            SongSectionType.CHORUS: "Chorus",
            SongSectionType.VERSE_2: "Verse 2",
            SongSectionType.VERSE_3: "Verse 3",
            SongSectionType.BRIDGE: "Bridge",
            SongSectionType.POST_CHORUS: "Post-Chorus",
            SongSectionType.HOOK: "Hook",
            SongSectionType.OUTRO: "Outro",
            SongSectionType.INSTRUMENTAL_DROP: "Instrumental Break",
            SongSectionType.CUSTOM: "Section",
        }
        return mapping.get(section_type, "Verse")
