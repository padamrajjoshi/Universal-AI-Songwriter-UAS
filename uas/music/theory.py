"""Music Theory Core Foundations for Universal AI Songwriter v2.0.

Provides Western pitch classes, MIDI note conversions, frequencies in Hz,
Indian Classical Swara systems, intervals, and Sargam-to-Western mapping.
"""

from typing import List, Dict, Any, Optional, Tuple
import math


class MusicTheory:
    """Core mathematical and conceptual foundations for Western and Indian music theory."""

    PITCH_CLASSES = ["C", "C#", "D", "D#", "E", "F", "F#", "G", "G#", "A", "A#", "B"]
    FLAT_ENHARMONICS = {"Db": "C#", "Eb": "D#", "Gb": "F#", "Ab": "G#", "Bb": "A#"}
    SHARP_ENHARMONICS = {"C#": "Db", "D#": "Eb", "F#": "Gb", "G#": "Ab", "A#": "Bb"}

    # Indian Sargam swaras relative to the Tonic (Sa = 0 semitones)
    SWARA_SEMITONES = {
        "Sa": 0,
        "re": 1,     # Komal Re
        "Re": 2,     # Shuddha Re
        "ga": 3,     # Komal Ga
        "Ga": 4,     # Shuddha Ga
        "Ma": 5,     # Shuddha Ma
        "ma'": 6,    # Tivra Ma
        "Pa": 7,     # Pancham
        "dha": 8,    # Komal Dha
        "Dha": 9,    # Shuddha Dha
        "ni": 10,    # Komal Ni
        "Ni": 11,    # Shuddha Ni
        "Sa'": 12,   # Taar Saptak Sa
    }

    SEMITONE_TO_SWARA = {
        0: "Sa",
        1: "re (Komal)",
        2: "Re (Shuddha)",
        3: "ga (Komal)",
        4: "Ga (Shuddha)",
        5: "Ma (Shuddha)",
        6: "ma' (Tivra)",
        7: "Pa",
        8: "dha (Komal)",
        9: "Dha (Shuddha)",
        10: "ni (Komal)",
        11: "Ni (Shuddha)",
        12: "Sa' (Taar)",
    }

    INTERVAL_NAMES = {
        0: "Unison",
        1: "Minor 2nd",
        2: "Major 2nd",
        3: "Minor 3rd",
        4: "Major 3rd",
        5: "Perfect 4th",
        6: "Tritone / Augmented 4th",
        7: "Perfect 5th",
        8: "Minor 6th",
        9: "Major 6th",
        10: "Minor 7th",
        11: "Major 7th",
        12: "Octave"
    }

    @classmethod
    def normalize_pitch(cls, note: str) -> str:
        """Convert flats or mixed formatting to standard sharp pitch class."""
        n = note.strip().capitalize()
        if len(n) > 1 and n[1] == 'B':
            n = n[0] + 'b'
        return cls.FLAT_ENHARMONICS.get(n, n)

    @classmethod
    def note_to_midi(cls, note_with_octave: str) -> int:
        """Convert 'C4', 'A#3', 'Eb5' into standard MIDI note number (C4 = 60, A4 = 69)."""
        import re
        m = re.match(r'^([A-Ga-g][#b]?)(-?\d+)$', note_with_octave.strip())
        if not m:
            return 60  # Default to Middle C
        pitch, octave = m.group(1), int(m.group(2))
        norm_pitch = cls.normalize_pitch(pitch)
        if norm_pitch not in cls.PITCH_CLASSES:
            return 60
        idx = cls.PITCH_CLASSES.index(norm_pitch)
        return (octave + 1) * 12 + idx

    @classmethod
    def midi_to_note(cls, midi_num: int) -> str:
        """Convert MIDI number 60 to 'C4', 69 to 'A4'."""
        octave = (midi_num // 12) - 1
        pitch = cls.PITCH_CLASSES[midi_num % 12]
        return f"{pitch}{octave}"

    @classmethod
    def midi_to_frequency(cls, midi_num: int) -> float:
        """Standard equal temperament frequency: f = 440 * 2^((n - 69) / 12)."""
        return round(440.0 * (2.0 ** ((midi_num - 69) / 12.0)), 2)

    @classmethod
    def pitch_to_frequency(cls, note_with_octave: str) -> float:
        midi = cls.note_to_midi(note_with_octave)
        return cls.midi_to_frequency(midi)

    @classmethod
    def sargam_to_western(cls, swara: str, root_key: str = "C") -> str:
        """Convert Sargam notation ('Sa', 'Re', 'ga', 'ma'', 'Pa') to Western pitch class given root key."""
        root_norm = cls.normalize_pitch(root_key)
        root_idx = cls.PITCH_CLASSES.index(root_norm) if root_norm in cls.PITCH_CLASSES else 0

        # Clean swara
        clean_sw = swara.strip()
        semitones = cls.SWARA_SEMITONES.get(clean_sw, 0)
        target_idx = (root_idx + semitones) % 12
        return cls.PITCH_CLASSES[target_idx]
