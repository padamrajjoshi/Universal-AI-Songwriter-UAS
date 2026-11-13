"""Breath Control and Phrasing Management Engine for Universal AI Songwriter v2.0.

Provides diaphragmatic breathing coordination, phrase management,
and automatic breath marker injection into lyric sheets.
"""

from typing import List, Dict, Any, Optional
from uas.languages import get_language_module
from uas.core.enums import LanguageMode


class BreathControlEngine:
    """Manages diaphragmatic breath planning and injects tactical breath marks."""

    BREATH_MARKS = {
        "standard": "[BREATH]",
        "quick": "[QUICK BREATH]",
        "long": "[LONG BREATH]",
        "climax": "[BREATH BEFORE CLIMAX]"
    }

    @staticmethod
    def calculate_exact_duration_and_bars(
        bpm: float,
        beats_per_bar: int = 4,
        duration_sec: Optional[float] = None,
        bars: Optional[float] = None
    ) -> Dict[str, float]:
        """
        Convert between seconds and bars using exact musical arithmetic.
        Corrects prior false equivalences (e.g. at 92 BPM in 4/4:
        1 beat = ~0.6522s, 1 bar = ~2.6087s, 6 bars = ~15.652s, 4 seconds = ~1.53 bars).
        """
        sec_per_beat = 60.0 / max(1.0, bpm)
        sec_per_bar = sec_per_beat * beats_per_bar

        if duration_sec is not None:
            calculated_bars = duration_sec / sec_per_bar
            return {
                "bpm": bpm,
                "beats_per_bar": beats_per_bar,
                "sec_per_beat": round(sec_per_beat, 4),
                "sec_per_bar": round(sec_per_bar, 4),
                "duration_sec": round(duration_sec, 4),
                "bars": round(calculated_bars, 2)
            }
        elif bars is not None:
            calculated_sec = bars * sec_per_bar
            return {
                "bpm": bpm,
                "beats_per_bar": beats_per_bar,
                "sec_per_beat": round(sec_per_beat, 4),
                "sec_per_bar": round(sec_per_bar, 4),
                "bars": round(bars, 2),
                "duration_sec": round(calculated_sec, 4)
            }
        return {"bpm": bpm, "sec_per_beat": round(sec_per_beat, 4), "sec_per_bar": round(sec_per_bar, 4)}

    def plan_breathing_for_lines(
        self,
        lines: List[str],
        language_mode: LanguageMode = LanguageMode.NEPALI,
        tempo_bpm: int = 90,
        max_continuous_seconds: float = 4.0,
        beats_per_bar: int = 4
    ) -> List[Dict[str, Any]]:
        """
        Analyze line lengths and phrase durations to inject appropriate breath marks
        and flag breath shortages based on configurable singer capability.
        """
        module = get_language_module(language_mode)
        planned = []
        sec_per_bar = (60.0 / max(40, tempo_bpm)) * beats_per_bar

        for idx, line in enumerate(lines, start=1):
            syl_count = module.count_syllables(line)
            # Duration in seconds at selected tempo: (syllable_count * 0.5 * 60 / BPM)
            approx_duration_sec = round((syl_count * 0.5 * 60.0) / max(40, tempo_bpm), 1)
            approx_bars = round(approx_duration_sec / max(0.1, sec_per_bar), 2)

            # Determine breath requirement
            if idx == 1:
                breath_type = self.BREATH_MARKS["long"]
                note = "Full 360-degree diaphragmatic inhalation with lower rib expansion before opening line."
            elif syl_count >= 16 or approx_duration_sec > max_continuous_seconds:
                breath_type = self.BREATH_MARKS["climax"]
                note = f"Deep preparatory breath required; long phrase (~{approx_duration_sec}s / ~{approx_bars} bars) with heavy vocal expenditure."
            elif approx_duration_sec >= 3.5:
                breath_type = self.BREATH_MARKS["long"]
                note = "Comfortable breath renewal at the caesura / bar line."
            else:
                breath_type = self.BREATH_MARKS["quick"]
                note = "Silent, relaxed quick inhalation (catch-breath) through mouth and nose."

            is_hazard = syl_count >= 16 or approx_duration_sec > max_continuous_seconds
            hazard_warning = (
                f"Line has {syl_count} syllables (~{approx_duration_sec}s, ~{approx_bars} bars). Singer risks breath shortage unless divided by a pause."
                if is_hazard else None
            )

            tagged_line = f"{breath_type} {line.strip()}"

            planned.append({
                "line_number": idx,
                "original_line": line.strip(),
                "tagged_line": tagged_line,
                "breath_mark": breath_type,
                "syllable_count": syl_count,
                "approx_duration_sec": approx_duration_sec,
                "approx_bars": approx_bars,
                "breath_guidance": note,
                "breath_hazard": hazard_warning
            })

        return planned
