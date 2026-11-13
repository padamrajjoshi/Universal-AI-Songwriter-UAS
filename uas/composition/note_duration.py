"""Note Duration Intelligence for Universal AI Songwriter v2.0.

Provides musical note duration calculations across standard note values,
dotted notes, triplets, syncopations, and fermatas, mapping beats to exact milliseconds at any BPM.
"""

from typing import List, Dict, Any, Optional


class NoteDurationEngine:
    """Calculates musical durations across note values, fractions, beats, and milliseconds."""

    NOTE_VALUES = {
        "whole": {"name": "Whole Note (Semibreve)", "beats": 4.0, "description": "Held for 4 full quarter-note beats; ideal for final cadence chords."},
        "dotted_half": {"name": "Dotted Half Note", "beats": 3.0, "description": "Held for 3 beats; standard in 3/4 waltz or 4/4 sustained line endings."},
        "half": {"name": "Half Note (Minim)", "beats": 2.0, "description": "Held for 2 beats; standard lyrical breathing anchor."},
        "dotted_quarter": {"name": "Dotted Quarter Note", "beats": 1.5, "description": "Held for 1.5 beats; creates lilting syncopation."},
        "quarter": {"name": "Quarter Note (Crotchet)", "beats": 1.0, "description": "The fundamental heartbeat unit in 4/4 and 3/4 time."},
        "dotted_eighth": {"name": "Dotted Eighth Note", "beats": 0.75, "description": "Common in swing and dotted shuffle grooves."},
        "eighth": {"name": "Eighth Note (Quaver)", "beats": 0.5, "description": "Standard narrative conversational syllable speed."},
        "triplet_eighth": {"name": "Eighth-Note Triplet", "beats": 1.0 / 3.0, "description": "3 notes in the space of 2; lilting blues/ballad feel."},
        "sixteenth": {"name": "Sixteenth Note (Semiquaver)", "beats": 0.25, "description": "Rapid syllables, rapid folk or hip-hop delivery, fast ornaments."},
        "fermata": {"name": "Fermata (Unmeasured Hold)", "beats": 6.0, "description": "Held beyond normal meter at the performer's or conductor's discretion."}
    }

    def get_duration_in_seconds(self, beats: float, bpm: int = 90) -> float:
        """Convert musical beat count into exact seconds: seconds = beats * (60 / BPM)."""
        sec_per_beat = 60.0 / max(30, bpm)
        return round(beats * sec_per_beat, 3)

    def get_duration_breakdown(self, bpm: int = 90) -> Dict[str, Dict[str, Any]]:
        """Return full table of musical note durations in beats, ms, and seconds at specified BPM."""
        result = {}
        for key, info in self.NOTE_VALUES.items():
            beats = info["beats"]
            sec = self.get_duration_in_seconds(beats, bpm)
            result[key] = {
                "name": info["name"],
                "beats": beats,
                "duration_seconds": sec,
                "duration_ms": round(sec * 1000, 1),
                "description": info["description"]
            }
        return result
