"""Advanced AI Music Production and Multi-Persona Prompt Engine for UAS v2.0.

Generates specialized, tailored production outputs for:
1. Suno AI (v3.5 / v4 prompt brackets and tags)
2. Udio AI (v1 / v1.5 prompt style tags)
3. Human Music Composer (Harmonic and melodic blueprint)
4. Music Studio Producer (Arrangement and tracking cheat sheet)
5. Recording Vocalist (Lyric sheet with breath marks, registers, and delivery cues)
"""

from typing import List, Dict, Any, Optional
import re
from uas.core.models import Song, SongSection
from uas.core.enums import VocalCue, SongSectionType
from uas.music.theory import MusicTheory


def sanitize_notation_for_ai(text: str) -> str:
    """Deterministically convert raw classical notation glyphs and ornaments into Suno-native tags and clean lyrics.

    Converts:
    - Avagraha 'ऽ' into natural phonetic vowel extensions or ellipsis ('...')
    - Indian breath mark '[साँस]' into '[Breath]'
    - Grace notes '(कण)' or '(कण...)' into '[Grace Note]'
    - Meend/glide tildes '~' into '[Glide]' or natural sustain
    - Scoops '/' and falls '\\' into clean syllables or '[Scoop]' / '[Fall]'
    - Fermatas '𝄐' into '[Hold]'
    - Classical ornament tags [MURKI], [GAMAK], [KHATKA], [ANDOLAN], [MEEND] into Suno [Melisma], [Vibrato], etc.
    - Preserves structural tags like [Intro], [Verse 1], [Chorus], [Hook], [Bridge], [Outro].
    """
    if not text:
        return ""

    res = text

    # 1. Fermata
    res = res.replace("𝄐", "[Hold]")

    # 2. Breath marks
    res = re.sub(r'\[साँस[^\]]*\]', '[Breath]', res)
    res = re.sub(r'\[BREATH[^\]]*\]', '[Breath]', res, flags=re.IGNORECASE)

    # 3. Classical Indian ornaments to Suno-native vocal tags
    res = re.sub(r'\[MURKI\]', '[Melisma]', res, flags=re.IGNORECASE)
    res = re.sub(r'\[GAMAK\]', '[Vibrato]', res, flags=re.IGNORECASE)
    res = re.sub(r'\[KHATKA\]', '[Turn]', res, flags=re.IGNORECASE)
    res = re.sub(r'\[ANDOLAN\]', '[Vibrato]', res, flags=re.IGNORECASE)
    res = re.sub(r'\[MEEND\]', '[Glide]', res, flags=re.IGNORECASE)

    # 4. Grace notes (कण)
    res = re.sub(r'\([^\)]*कण[^\)]*\)', '[Grace Note]', res)

    # 5. Avagraha (ऽ) -> natural phonetic vowel extension / ellipsis
    res = re.sub(r'ऽ+', '...', res)

    # 6. Glide tildes (~)
    # [~] -> [Glide]
    res = re.sub(r'\[\s*~\s*\]', '[Glide]', res)
    # Word-attached tildes like सपना~ -> सपना...
    res = re.sub(r'([^\s~]+)~+', r'\1...', res)
    # Standalone ~ -> [Glide]
    res = re.sub(r'(?<=\s)~(?=\s)', '[Glide]', res)

    # 7. Scoops and falls (/ and \)
    res = re.sub(r'/([A-Za-z\u0900-\u097F]+)', r'[Scoop] \1', res)
    res = re.sub(r'([A-Za-z\u0900-\u097F]+)[\\\\]', r'\1 [Fall]', res)

    # 8. Clean up Komal note underlines or stray characters in lyrics (e.g. \u0952)
    res = res.replace("\u0952", "")

    # 9. Clean up multiple spaces
    res = re.sub(r'[ \t]{2,}', ' ', res)

    return res.strip()


def generate_suno_custom_controls(
    genre: str,
    vocal: str,
    is_fusion: bool = False,
    tempo_bpm: int = 90
) -> Dict[str, Any]:
    """Generate dynamically calibrated Suno AI Custom Mode & Advanced Parameter settings."""
    genre_lower = (genre or "").lower()
    vocal_lower = (vocal or "").lower()

    # 1. Negative Prompt / Exclude Styles
    if any(w in genre_lower for w in ["acoustic", "folk", "ghazal", "classical", "sugam", "traditional", "ballad", "mountain"]):
        exclude = "autotune, edm drops, heavy synth, distorted bass, trap hi-hats, heavy metal screaming, muddy mix, spoken monologue, synthetic brass"
    elif any(w in genre_lower for w in ["hip_hop", "hip hop", "rap", "boom_bap", "trap", "drill", "r_and_b", "rnb", "soul"]):
        exclude = "off-beat drums, chipmunk vocals, muddy low-end, harsh sibilance, distorted 808 clipping, acoustic folk strumming, operatic singing, unsolicited spoken dialogue"
    else:
        exclude = "lo-fi hiss, muffled vocals, robotic vocoder, discordant strings, chaotic tempo shifts, abrupt ending, spoken monologue"

    # 2. Vocal Gender
    if "female" in vocal_lower:
        vocal_gender = "Female"
    elif any(w in vocal_lower for w in ["duet", "male_female", "male and female", "both"]):
        vocal_gender = "Duet (Male & Female)"
    else:
        vocal_gender = "Male"

    # 3. Target Duration
    if tempo_bpm >= 105 and not any(w in genre_lower for w in ["ghazal", "ballad", "classical"]):
        target_duration = "2:45 – 3:30"
    elif any(w in genre_lower for w in ["ballad", "ghazal", "classical", "sugam", "story", "epic"]):
        target_duration = "3:30 – 4:30"
    else:
        target_duration = "3:00 – 3:45"

    # 4. Toggles
    max_mode = True
    personalize = False

    # 5. Precision Sliders
    if is_fusion or any(w in genre_lower for w in ["fusion", "maqam", "experimental", "cross", "hybrid"]):
        weirdness_pct = 35
    elif any(w in genre_lower for w in ["pop", "commercial", "radio", "ballad"]):
        weirdness_pct = 20
    else:
        weirdness_pct = 25

    style_influence_pct = 75
    audio_influence_pct = "N/A (Text-to-Audio)"

    if is_fusion or any(w in genre_lower for w in ["fusion", "progressive", "maqam", "cinematic", "epic"]):
        variety_pct = 45
    elif any(w in genre_lower for w in ["pop", "dance", "electronic", "trap"]):
        variety_pct = 25
    else:
        variety_pct = 35

    return {
        "exclude_styles": exclude,
        "vocal_gender": vocal_gender,
        "target_duration": target_duration,
        "max_mode": max_mode,
        "personalize": personalize,
        "weirdness_pct": weirdness_pct,
        "style_influence_pct": style_influence_pct,
        "audio_influence_pct": audio_influence_pct,
        "variety_pct": variety_pct
    }


class AdvancedAIPromptEngine:
    """Generates distinct, production-tailored specifications for AI music engines and human collaborators."""

    def generate_suno_package(self, song: Song, key: str = "C Major", bpm: int = 90) -> Dict[str, Any]:
        """Format prompt and lyrics specifically for Suno AI generation with Custom Mode controls."""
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

        raw_lyrics = "\n\n".join(lyrics_blocks)
        sanitized_lyrics = sanitize_notation_for_ai(raw_lyrics)

        is_fusion = "fusion" in genres.lower() or any(w in style_context for w in ["maqam", "egypt", "celt", "flamenc", "cross"])
        custom_controls = generate_suno_custom_controls(
            genre=genres,
            vocal=v_raw,
            is_fusion=is_fusion,
            tempo_bpm=bpm
        )

        return {
            "style_of_music_prompt": style_prompt,
            "lyrics_box_content": raw_lyrics,
            "sanitized_lyrics": sanitized_lyrics,
            "exclude_styles": custom_controls["exclude_styles"],
            "vocal_gender": custom_controls["vocal_gender"],
            "target_duration": custom_controls["target_duration"],
            "max_mode": custom_controls["max_mode"],
            "personalize": custom_controls["personalize"],
            "weirdness_pct": custom_controls["weirdness_pct"],
            "style_influence_pct": custom_controls["style_influence_pct"],
            "audio_influence_pct": custom_controls["audio_influence_pct"],
            "variety_pct": custom_controls["variety_pct"],
            "custom_controls": custom_controls,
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
