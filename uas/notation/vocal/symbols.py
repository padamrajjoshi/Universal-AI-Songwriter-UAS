"""Modern Vocal Performance Symbols & Bracketed Tag Parser for UAS v2.1.

Parses, formats, and validates vocal performance techniques, dynamic registers,
breath placements, vowel extensions, scoops, fall-offs, and emotional delivery tags.
"""

import re
from typing import List, Dict, Any, Optional, Tuple
from uas.notation.models import (
    NotationNote, VocalTechnique, BreathMark, Ornament
)


class VocalSymbolParser:
    """Parses and formats modern vocal performance symbols and bracketed tags."""

    # Map bracketed string to VocalTechnique
    TECHNIQUE_TAGS = {
        "[CHEST]": VocalTechnique.CHEST,
        "[MIX]": VocalTechnique.MIX,
        "[MIDDLE]": VocalTechnique.MIX,
        "[HEAD]": VocalTechnique.HEAD,
        "[FALSETTO]": VocalTechnique.FALSETTO,
        "[BELT]": VocalTechnique.BELT,
        "[WHISPER]": VocalTechnique.WHISPER,
        "[MELISMA]": VocalTechnique.MELISMA,
        "[RIFF]": VocalTechnique.RIFF,
        "[RUN]": VocalTechnique.RIFF,
        "[AD-LIB]": VocalTechnique.AD_LIB,
        "[HARMONY]": VocalTechnique.HARMONY,
        "[UNISON]": VocalTechnique.UNISON,
    }

    # Map bracketed string to BreathMark
    BREATH_TAGS = {
        "[BREATH]": BreathMark.BREATH,
        "[QUICK BREATH]": BreathMark.QUICK_BREATH,
        "[LONG BREATH]": BreathMark.LONG_BREATH,
        "[BREATH BEFORE CLIMAX]": BreathMark.BREATH_BEFORE_CLIMAX,
        "[PAUSE]": BreathMark.PAUSE,
    }

    # Map bracketed string to Ornament
    ORNAMENT_TAGS = {
        "[VIB]": Ornament.VIBRATO,
        "[VIBRATO]": Ornament.VIBRATO,
        "[MEEND]": Ornament.MEEND,
        "[SLIDE]": Ornament.MEEND,
        "[KAN]": Ornament.KAN,
        "[MURKI]": Ornament.MURKI,
        "[KHATKA]": Ornament.KHATKA,
        "[GAMAK]": Ornament.GAMAK,
        "[ANDOLAN]": Ornament.ANDOLAN,
        "[SCOOP]": Ornament.SCOOP,
        "[FALL]": Ornament.FALL_OFF,
        "[FALL-OFF]": Ornament.FALL_OFF,
    }

    # Emotional delivery markers
    EMOTIONAL_MARKERS = {
        "[TENDER]": "Tender & intimate whispered delivery",
        "[SOARING]": "Soaring, radiant, and open emotional peak",
        "[CRY]": "Vocal sob / laryngeal narrowing with poignant pathos",
        "[INTENSE]": "Urgent, driving, and passionate vocal energy",
        "[RESIGNED]": "Quiet acceptance, sorrowful falling intonation",
        "[PLAYFUL]": "Light, rhythmic staccato with smiling brightness",
    }

    @classmethod
    def parse_vocal_line(cls, line_text: str) -> Dict[str, Any]:
        """
        Extract vocal symbols, breath markers, techniques, and clean lyrical text from a line.
        e.g. "[CHEST] तिम्रो [MEEND] मायाले [BREATH] [MIX] [BELT] ब्युँझायो—"
        """
        raw = line_text.strip()
        techniques: List[VocalTechnique] = []
        breaths: List[BreathMark] = []
        ornaments: List[Ornament] = []
        emotions: List[str] = []
        custom_tags: List[str] = []

        # Find all bracketed tags: [TAG]
        bracketed_matches = re.findall(r'\[[A-Za-z0-9_\-\s:+]+\]', raw)
        clean_text = raw

        for tag in bracketed_matches:
            upper_tag = tag.upper().strip()
            handled = False

            if upper_tag in cls.TECHNIQUE_TAGS:
                techniques.append(cls.TECHNIQUE_TAGS[upper_tag])
                handled = True
            elif upper_tag in cls.BREATH_TAGS:
                breaths.append(cls.BREATH_TAGS[upper_tag])
                handled = True
            elif upper_tag in cls.ORNAMENT_TAGS:
                ornaments.append(cls.ORNAMENT_TAGS[upper_tag])
                handled = True
            elif upper_tag in cls.EMOTIONAL_MARKERS:
                emotions.append(cls.EMOTIONAL_MARKERS[upper_tag])
                handled = True
            elif upper_tag.startswith("[HARMONY:"):
                techniques.append(VocalTechnique.HARMONY)
                custom_tags.append(tag)
                handled = True

            if not handled:
                custom_tags.append(tag)

            clean_text = clean_text.replace(tag, "").strip()

        # Check inline scoop (/) and fall-off (\)
        if clean_text.startswith("/") or " /" in clean_text:
            ornaments.append(Ornament.SCOOP)
            clean_text = clean_text.replace("/", "").strip()

        if clean_text.endswith("\\") or "\\ " in clean_text:
            ornaments.append(Ornament.FALL_OFF)
            clean_text = clean_text.replace("\\", "").strip()

        # Check vowel extensions: em-dash or tilde
        has_extension = ("—" in clean_text or "--" in clean_text or "~" in clean_text)

        # Normalize whitespace in clean_text
        clean_text = re.sub(r'\s+', ' ', clean_text).strip()

        return {
            "original_line": line_text,
            "clean_lyrics": clean_text,
            "techniques": list(set(techniques)),
            "breaths": breaths,
            "ornaments": list(set(ornaments)),
            "emotions": emotions,
            "custom_tags": custom_tags,
            "has_vowel_extension": has_extension,
        }

    @classmethod
    def format_vocal_score_line(cls, note: NotationNote) -> str:
        """Format vocal performance symbols for a single note event."""
        tags = []
        for t in note.vocal_techniques:
            tags.append(f"[{t.value.upper()}]")
        for o in note.ornaments:
            tags.append(f"[{o.value.upper()}]")
        if note.breath != BreathMark.NONE:
            tags.append(f"[{note.breath.value.upper()}]")
        for ct in note.custom_tags:
            tags.append(ct)

        word = note.lyric_word or ""
        if note.lyric_extension:
            word = note.lyric_extension

        prefix = " ".join(tags) + (" " if tags else "")
        return f"{prefix}{word}"
