"""Tempo, Time Signature, and Rhythmic Subdivision Engine for Universal AI Songwriter v2.0.

Translates musical genre, lyrical pacing, and emotional character into
exact BPM recommendations, time signature assignments, and rhythmic feels.
"""

from typing import List, Dict, Any, Optional


class TempoEngine:
    """Calculates musical tempo (BPM), note durations in milliseconds, and rhythmic feels."""

    GENRE_TEMPO_RANGES = {
        "pop": (95, 128, "4/4", "Straight upbeat groove with syncopated 16th-note hi-hats"),
        "pop_ballad": (68, 86, "4/4", "Spacious, tender quarter-note pulse with expressive vocal room"),
        "rock": (115, 145, "4/4", "Driving eighth-note guitar rhythm with powerful backbeat on 2 and 4"),
        "acoustic": (75, 96, "4/4", "Organic fingerpicked groove, subtle rubato and breathing room"),
        "folk": (88, 112, "6/8", "Swinging pastoral triple meter with buoyant mountain pulse"),
        "lok_dohori": (92, 118, "4/4", "Crisp syncopated Madal Keharwa taal with energetic vocal bounce"),
        "ghazal": (65, 82, "4/4", "Slow meditative Keharwa or Dadra taal allowing delicate vocal meend"),
        "sufi": (90, 130, "4/4", "Hypnotic accelerando building from reverent contemplation to ecstatic trance"),
        "r&b": (70, 92, "4/4", "Laid-back swung feel with heavy syncopated snare on the third beat"),
        "cinematic": (60, 90, "4/4", "Sweeping orchestral momentum, expansive dynamic crescendos"),
        "ambient": (55, 75, "4/4", "Floating atmospheric pulse without aggressive percussive transients")
    }

    TIME_SIGNATURES = {
        "4/4": "Common Time (Quadruple meter) - 4 quarter notes per bar. Standard for Pop, Rock, Bollywood.",
        "3/4": "Waltz Time (Triple meter) - 3 quarter notes per bar. Romantic, lilting, cyclical.",
        "6/8": "Compound Duet - 2 dotted-quarter beats subdivided into 6 eighth notes. Ideal for Folk, Ballads.",
        "2/4": "March / Fast Folk - 2 quarter notes per bar. Punchy, rapid forward march.",
        "7/8": "Complex / Asymmetric - 3+2+2 or 2+2+3 subdivision. Exotic, tension-building, fusion.",
        "5/4": "Progressive / Irregular - 3+2 or 2+3 subdivision. Introspective, unconventional."
    }

    def calculate_note_durations_ms(self, bpm: int) -> Dict[str, float]:
        """
        Compute real-time duration in milliseconds for musical note values at a specific BPM:
        Quarter note duration (ms) = 60,000 / BPM.
        """
        quarter_ms = 60000.0 / max(30, bpm)
        return {
            "whole_note_ms": round(quarter_ms * 4, 1),
            "dotted_half_note_ms": round(quarter_ms * 3, 1),
            "half_note_ms": round(quarter_ms * 2, 1),
            "dotted_quarter_note_ms": round(quarter_ms * 1.5, 1),
            "quarter_note_ms": round(quarter_ms, 1),
            "eighth_note_ms": round(quarter_ms * 0.5, 1),
            "triplet_eighth_note_ms": round(quarter_ms * (1.0 / 3.0), 1),
            "sixteenth_note_ms": round(quarter_ms * 0.25, 1),
        }

    def recommend_tempo_and_meter(
        self,
        genre: str = "pop",
        mood: str = "romantic"
    ) -> Dict[str, Any]:
        """Recommend exact BPM, time signature, and subdivision feel for a song."""
        g_clean = genre.lower().replace(" ", "_")
        range_data = self.GENRE_TEMPO_RANGES.get(g_clean)

        if not range_data:
            # Fallback search
            if "ballad" in g_clean or "sad" in mood.lower():
                range_data = self.GENRE_TEMPO_RANGES["pop_ballad"]
            elif "folk" in g_clean:
                range_data = self.GENRE_TEMPO_RANGES["folk"]
            elif "ghazal" in g_clean:
                range_data = self.GENRE_TEMPO_RANGES["ghazal"]
            elif "rock" in g_clean:
                range_data = self.GENRE_TEMPO_RANGES["rock"]
            else:
                range_data = self.GENRE_TEMPO_RANGES["pop"]

        low_bpm, high_bpm, time_sig, feel = range_data
        suggested_bpm = round((low_bpm + high_bpm) / 2)

        durations = self.calculate_note_durations_ms(suggested_bpm)

        return {
            "suggested_bpm": suggested_bpm,
            "tempo_range": f"{low_bpm}–{high_bpm} BPM",
            "time_signature": time_sig,
            "time_signature_description": self.TIME_SIGNATURES[time_sig],
            "rhythmic_feel": feel,
            "durations_ms": durations,
            "performance_tip": (
                f"At {suggested_bpm} BPM, a quarter note lasts exactly {durations['quarter_note_ms']} ms. "
                f"Singers have approximately {durations['half_note_ms']} ms of breath recovery between couplets."
            )
        }
