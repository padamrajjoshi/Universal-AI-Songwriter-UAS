"""Vocal Range Analysis and Transposition Engine for Universal AI Songwriter v2.0.

Analyzes singer vocal tessitura, evaluates song pitch boundaries,
and calculates exact semitone transpositions to ensure effortless vocal safety.
"""

from typing import List, Dict, Any, Optional, Tuple
from uas.music.theory import MusicTheory


class VocalRangeAnalyzer:
    """Analyzes vocal range limits and transposes song keys to fit individual voices."""

    STANDARD_RANGES = {
        "bass": {"low_midi": 40, "high_midi": 64, "low_note": "E2", "high_note": "E4", "name": "Bass"},
        "baritone": {"low_midi": 45, "high_midi": 65, "low_note": "A2", "high_note": "F4", "name": "Baritone"},
        "tenor": {"low_midi": 48, "high_midi": 69, "low_note": "C3", "high_note": "A4", "name": "Tenor"},
        "contralto": {"low_midi": 53, "high_midi": 74, "low_note": "F3", "high_note": "D5", "name": "Contralto"},
        "mezzo_soprano": {"low_midi": 57, "high_midi": 78, "low_note": "A3", "high_note": "F#5", "name": "Mezzo-Soprano"},
        "soprano": {"low_midi": 60, "high_midi": 81, "low_note": "C4", "high_note": "A5", "name": "Soprano"},
    }

    def evaluate_song_range_compatibility(
        self,
        song_lowest_note: str,
        song_highest_note: str,
        singer_range_or_type: str = "baritone"
    ) -> Dict[str, Any]:
        """
        Check if a song's pitch range fits a singer's comfortable range.
        If not, calculate the exact semitone transposition and target key.
        """
        song_low_midi = MusicTheory.note_to_midi(song_lowest_note)
        song_high_midi = MusicTheory.note_to_midi(song_highest_note)

        # Get singer profile
        st = singer_range_or_type.lower()
        profile = self.STANDARD_RANGES.get(st, self.STANDARD_RANGES["baritone"])

        singer_low = profile["low_midi"]
        singer_high = profile["high_midi"]

        # Check fit
        fits_perfectly = (song_low_midi >= singer_low) and (song_high_midi <= singer_high)

        transposition_semitones = 0
        if not fits_perfectly:
            if song_high_midi > singer_high:
                # Transpose down
                transposition_semitones = singer_high - song_high_midi
            elif song_low_midi < singer_low:
                # Transpose up
                transposition_semitones = singer_low - song_low_midi

        transposed_low_note = MusicTheory.midi_to_note(song_low_midi + transposition_semitones)
        transposed_high_note = MusicTheory.midi_to_note(song_high_midi + transposition_semitones)

        status_msg = (
            f"Song range ({song_lowest_note} to {song_highest_note}) sits comfortably within {profile['name']} range ({profile['low_note']} to {profile['high_note']})."
            if fits_perfectly else
            f"Song extends outside comfortable {profile['name']} tessitura. Recommended transposition: {transposition_semitones:+d} semitone(s) to shift range to {transposed_low_note}–{transposed_high_note}."
        )

        return {
            "singer_type": profile["name"],
            "singer_range": f"{profile['low_note']} to {profile['high_note']}",
            "song_current_range": f"{song_lowest_note} to {song_highest_note}",
            "song_total_semitones": song_high_midi - song_low_midi,
            "fits_comfortably": fits_perfectly,
            "recommended_transposition_semitones": transposition_semitones,
            "transposed_range": f"{transposed_low_note} to {transposed_high_note}",
            "status_message": status_msg
        }
