"""Western Music Notation Elements, Clefs, Accidentals & Durations for UAS v2.1."""

from typing import Dict, Tuple, List, Optional
from uas.notation.models import ClefType, AccidentalType, DurationType, DynamicMarking, Articulation


class WesternElements:
    """Foundational definitions and mappings for Western music notation."""

    # Key signatures: mapping key name to (fifths, mode)
    # fifths > 0 is sharps, < 0 is flats
    KEY_SIGNATURES: Dict[str, Tuple[int, str]] = {
        "C": (0, "major"), "Am": (0, "minor"),
        "G": (1, "major"), "Em": (1, "minor"),
        "D": (2, "major"), "Bm": (2, "minor"),
        "A": (3, "major"), "F#m": (3, "minor"),
        "E": (4, "major"), "C#m": (4, "minor"),
        "B": (5, "major"), "G#m": (5, "minor"),
        "F#": (6, "major"), "D#m": (6, "minor"),
        "C#": (7, "major"), "A#m": (7, "minor"),
        "F": (-1, "major"), "Dm": (-1, "minor"),
        "Bb": (-2, "major"), "Gm": (-2, "minor"),
        "Eb": (-3, "major"), "Cm": (-3, "minor"),
        "Ab": (-4, "major"), "Fm": (-4, "minor"),
        "Db": (-5, "major"), "Bbm": (-5, "minor"),
        "Gb": (-6, "major"), "Ebm": (-6, "minor"),
        "Cb": (-7, "major"), "Abm": (-7, "minor"),
    }

    # Clef definitions
    CLEF_SIGNS: Dict[ClefType, Tuple[str, int]] = {
        ClefType.TREBLE: ("G", 2),
        ClefType.BASS: ("F", 4),
        ClefType.ALTO: ("C", 3),
        ClefType.TENOR: ("C", 4),
    }

    CLEF_GLYPHS: Dict[ClefType, str] = {
        ClefType.TREBLE: "𝄞",
        ClefType.BASS: "𝄢",
        ClefType.ALTO: "𝄡",
        ClefType.TENOR: "𝄡",
    }

    # Note duration values relative to a whole note (1.0 = whole note)
    DURATION_VALUES: Dict[DurationType, float] = {
        DurationType.WHOLE: 4.0,
        DurationType.HALF: 2.0,
        DurationType.QUARTER: 1.0,
        DurationType.EIGHTH: 0.5,
        DurationType.SIXTEENTH: 0.25,
        DurationType.THIRTY_SECOND: 0.125,
        DurationType.DOTTED_HALF: 3.0,
        DurationType.DOTTED_QUARTER: 1.5,
        DurationType.DOTTED_EIGHTH: 0.75,
        DurationType.TRIPLET_QUARTER: 2.0 / 3.0,
        DurationType.TRIPLET_EIGHTH: 1.0 / 3.0,
    }

    MUSICXML_TYPE_NAMES: Dict[DurationType, str] = {
        DurationType.WHOLE: "whole",
        DurationType.HALF: "half",
        DurationType.QUARTER: "quarter",
        DurationType.EIGHTH: "eighth",
        DurationType.SIXTEENTH: "16th",
        DurationType.THIRTY_SECOND: "32nd",
        DurationType.DOTTED_HALF: "half",
        DurationType.DOTTED_QUARTER: "quarter",
        DurationType.DOTTED_EIGHTH: "eighth",
        DurationType.TRIPLET_QUARTER: "quarter",
        DurationType.TRIPLET_EIGHTH: "eighth",
    }

    ACCIDENTAL_ALTERS: Dict[AccidentalType, int] = {
        AccidentalType.DOUBLE_FLAT: -2,
        AccidentalType.FLAT: -1,
        AccidentalType.NATURAL: 0,
        AccidentalType.SHARP: 1,
        AccidentalType.DOUBLE_SHARP: 2,
    }

    ACCIDENTAL_SYMBOLS: Dict[AccidentalType, str] = {
        AccidentalType.DOUBLE_FLAT: "𝄫",
        AccidentalType.FLAT: "♭",
        AccidentalType.NATURAL: "♮",
        AccidentalType.SHARP: "♯",
        AccidentalType.DOUBLE_SHARP: "𝄪",
    }

    @classmethod
    def get_key_fifths(cls, key: str) -> Tuple[int, str]:
        """Return (fifths_count, mode) for a given key string."""
        clean = key.strip()
        # Normalization
        if clean in cls.KEY_SIGNATURES:
            return cls.KEY_SIGNATURES[clean]
        # Default C Major
        return (0, "major")
