"""Rhythm and Musical Meter Consistency Engine.

Evaluates lyrical pacing, musical bar alignment, and rhythmic flow
across traditional South Asian taals (Keharwa, Dadra, Roopak) and Western meters (4/4, 6/8, 3/4).
"""

from typing import List, Dict, Any, Optional
from uas.languages import get_language_module
from uas.core.enums import LanguageMode


class RhythmConsistencyEngine:
    """Analyzes rhythmic stability, bar division, and metrical alignment."""

    def __init__(self, default_language: LanguageMode = LanguageMode.NEPALI):
        self.default_language = default_language

    def check_rhythmic_balance(
        self,
        lines: List[str],
        language_mode: Optional[LanguageMode] = None,
        time_signature: str = "4/4"
    ) -> Dict[str, Any]:
        """Assess how cleanly lines fit into musical bars and beats."""
        lang = language_mode or self.default_language
        module = get_language_module(lang)

        clean_lines = [l.strip() for l in lines if l.strip()]
        if not clean_lines:
            return {"balance_score": 100.0, "status": "Empty lines"}

        line_metrics = []
        for idx, line in enumerate(clean_lines, start=1):
            syl = module.count_syllables(line)
            matra = module.calculate_matras(line)

            # In 4/4 (Keharwa = 8 beats, 2 bars = 16 beats)
            # Typically 8 to 16 syllables/matras per line fits comfortably
            ideal_range = (6, 16) if "4" in time_signature else (6, 12)
            is_in_range = ideal_range[0] <= syl <= ideal_range[1]

            line_metrics.append({
                "line_number": idx,
                "text": line,
                "syllables": syl,
                "matras": matra,
                "fits_natural_bar": is_in_range,
            })

        out_of_range = [m for m in line_metrics if not m["fits_natural_bar"]]
        balance_score = max(40.0, 100.0 - (len(out_of_range) * 15.0))

        flow_analysis = (
            "Well-balanced rhythmic phrasing suitable for natural melodic breathing."
            if balance_score >= 85
            else f"{len(out_of_range)} line(s) have abnormal syllable counts that may require rushed vocal delivery or unnatural note stretching."
        )

        return {
            "balance_score": round(balance_score, 1),
            "line_metrics": line_metrics,
            "flow_analysis": flow_analysis,
            "suggested_time_signature": time_signature,
        }
