"""Chord Progression and Harmonic Architecture Engine for Universal AI Songwriter v2.0.

Provides section-by-section chord progressions (Intro, Verse, Pre-Chorus, Chorus, Bridge, Outro),
diatonic Roman numeral analysis, suspended/extended chords, borrowed chords (e.g. minor iv),
and emotional harmonic rationales.
"""

from typing import List, Dict, Any, Optional
from uas.music.theory import MusicTheory


class ChordEngine:
    """Generates emotionally aligned chord progressions across all Western keys and South Asian modes."""

    # Roman numeral diatonic structures in Major
    MAJOR_DIATONIC = {
        "I": (0, ""),       # Major
        "ii": (2, "m"),     # Minor
        "iii": (4, "m"),    # Minor
        "IV": (5, ""),      # Major
        "V": (7, ""),       # Major
        "vi": (9, "m"),     # Minor
        "vii°": (11, "dim"),# Diminished
        # Iconic borrowed chords
        "iv": (5, "m"),     # Minor iv (The iconic Bollywood/Nepali tearjerker chord)
        "bVII": (10, ""),   # Flat VII (Mixolydian rock/folk lift)
        "bVI": (8, ""),     # Flat VI (Epic cinematic swell)
        "Vsus4": (7, "sus4"),
        "Isus2": (0, "sus2"),
        "IVadd9": (5, "add9"),
        "IMaj7": (0, "Maj7"),
        "vi7": (9, "m7"),
        "V7": (7, "7")
    }

    # Roman numeral diatonic structures in Minor
    MINOR_DIATONIC = {
        "i": (0, "m"),
        "ii°": (2, "dim"),
        "bIII": (3, ""),
        "iv": (5, "m"),
        "v": (7, "m"),
        "V": (7, ""),       # Harmonic minor dominant
        "bVI": (8, ""),
        "bVII": (10, ""),
        "i7": (0, "m7"),
        "iv7": (5, "m7"),
        "V7": (7, "7")
    }

    # Curated progression templates by emotional genre
    PROGRESSIONS_BY_MOOD = {
        "romantic_uplifting": {
            "intro": ["I", "V", "vi", "IV"],
            "verse": ["I", "vi", "IV", "V"],
            "pre_chorus": ["ii", "IV", "vi", "V"],
            "chorus": ["I", "V", "vi", "IV"],
            "bridge": ["vi", "IV", "I", "V", "vi", "IV", "Vsus4", "V"],
            "outro": ["I", "IV", "I", "IV", "I"]
        },
        "heartbreak_nostalgia": {
            "intro": ["vi", "IV", "I", "V"],
            "verse": ["vi", "IV", "I", "V"],
            "pre_chorus": ["ii", "vi", "IV", "iv"],  # includes minor iv borrowed chord!
            "chorus": ["I", "V", "vi", "iv"],       # resolved with poignant minor iv
            "bridge": ["IV", "V", "iii", "vi", "ii", "iv", "Vsus4", "V"],
            "outro": ["vi", "iv", "I"]
        },
        "folk_pastoral": {
            "intro": ["I", "bVII", "IV", "I"],
            "verse": ["I", "IV", "I", "V"],
            "pre_chorus": ["bVII", "IV", "I", "V"],
            "chorus": ["I", "bVII", "IV", "I"],
            "bridge": ["vi", "IV", "bVII", "V"],
            "outro": ["I", "bVII", "I"]
        },
        "cinematic_epic": {
            "intro": ["vi", "bVI", "I", "V"],
            "verse": ["vi", "IV", "I", "V"],
            "pre_chorus": ["vi", "bVI", "bVII", "V"],
            "chorus": ["vi", "IV", "I", "V"],
            "bridge": ["bVI", "bVII", "I", "V", "bVI", "bVII", "Vsus4", "V"],
            "outro": ["bVI", "bVII", "I"]
        }
    }

    def realize_roman_numeral(self, roman: str, root_key: str = "C", is_minor: bool = False) -> str:
        """Convert a Roman numeral (e.g. 'IV', 'iv', 'vi', 'bVII') into an actual chord name in root key."""
        root_norm = MusicTheory.normalize_pitch(root_key)
        root_idx = MusicTheory.PITCH_CLASSES.index(root_norm) if root_norm in MusicTheory.PITCH_CLASSES else 0

        table = self.MINOR_DIATONIC if is_minor else self.MAJOR_DIATONIC
        if roman in table:
            semitones, suffix = table[roman]
            chord_root = MusicTheory.PITCH_CLASSES[(root_idx + semitones) % 12]
            return f"{chord_root}{suffix}"

        # Fallback
        return f"{root_norm}"

    def get_song_chord_sheet(
        self,
        root_key: str = "C",
        mood: str = "romantic_uplifting"
    ) -> Dict[str, Any]:
        """Generate comprehensive chord charts across all song sections with harmonic rationales."""
        root_norm = MusicTheory.normalize_pitch(root_key)
        is_minor = "m" in root_key.lower() or "minor" in root_key.lower()

        # Match mood template
        template_key = "romantic_uplifting"
        m_lower = mood.lower()
        if any(w in m_lower for w in ["sad", "heartbreak", "loss", "grief", "विरह", "दर्द"]):
            template_key = "heartbreak_nostalgia"
        elif any(w in m_lower for w in ["folk", "mountain", "country", "lok"]):
            template_key = "folk_pastoral"
        elif any(w in m_lower for w in ["epic", "cinematic", "rock", "dramatic"]):
            template_key = "cinematic_epic"

        prog_template = self.PROGRESSIONS_BY_MOOD[template_key]

        sections_chords = {}
        for sec, roman_list in prog_template.items():
            realized = [self.realize_roman_numeral(r, root_norm, is_minor) for r in roman_list]
            sections_chords[sec] = {
                "roman_numerals": " - ".join(roman_list),
                "chords": " - ".join(realized),
                "chord_list": realized
            }

        rationales = {
            "romantic_uplifting": "Relies on the iconic I-V-vi-IV progression delivering emotional warmth, forward momentum, and satisfying harmonic resolution.",
            "heartbreak_nostalgia": "Utilizes the borrowed minor iv chord in the Pre-Chorus and Chorus, creating a poignant teardrop effect instantly recognizable in classic Bollywood and Nepali ballads.",
            "folk_pastoral": "Leverages the Mixolydian bVII chord (e.g. Bb in C Major), imparting a grounded, rustic, modal feel characteristic of Himalayan and Celtic folk.",
            "cinematic_epic": "Employs dramatic minor shifts and chromatic mediant swells (bVI to bVII) to build colossal emotional stakes before resolving triumphantly."
        }

        return {
            "root_key": root_key,
            "harmonic_mood": template_key,
            "sections": sections_chords,
            "harmonic_rationale": rationales[template_key]
        }
