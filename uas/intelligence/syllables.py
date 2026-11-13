"""Advanced Syllable and Matra Prosodic Intelligence.

Analyzes line-by-line syllable counts, matras, stanza balance,
meter consistency, and identifies rhythmic outliers.
"""

from typing import List, Dict, Any, Optional
import math
from uas.languages import get_language_module
from uas.core.enums import LanguageMode
from uas.core.models import SyllableAnalysisResult


class SyllableAnalyzer:
    """Prosodic analysis engine for singable rhythmic structures."""

    def __init__(self, default_language: LanguageMode = LanguageMode.NEPALI):
        self.default_language = default_language

    def analyze_lines(
        self,
        lines: List[str],
        language_mode: Optional[LanguageMode] = None
    ) -> SyllableAnalysisResult:
        """Analyze a collection of lyrical lines for syllable and matra metrics."""
        lang = language_mode or self.default_language
        module = get_language_module(lang)

        clean_lines = [l.strip() for l in lines if l.strip()]
        if not clean_lines:
            return SyllableAnalysisResult(
                line_details=[],
                average_syllables=0.0,
                syllable_variance=0.0,
                rhythm_stability_score=100.0,
                meter_type="Empty",
                warnings=["No lines provided for syllable analysis."],
                suggestions=[]
            )

        details = []
        syllable_counts = []
        matra_counts = []

        for idx, line in enumerate(clean_lines, start=1):
            syl = module.count_syllables(line)
            matra = module.calculate_matras(line)
            syllable_counts.append(syl)
            matra_counts.append(matra)
            details.append({
                "line_number": idx,
                "text": line,
                "syllables": syl,
                "matras": matra,
                "word_count": len(module.split_words(line))
            })

        avg_syl = sum(syllable_counts) / len(syllable_counts)
        variance = sum((s - avg_syl) ** 2 for s in syllable_counts) / len(syllable_counts)
        std_dev = math.sqrt(variance)

        # Detect outliers
        warnings = []
        suggestions = []
        for d in details:
            diff = d["syllables"] - avg_syl
            if abs(diff) >= 3.5:
                direction = "too long" if diff > 0 else "too short"
                warnings.append(
                    f"Line {d['line_number']} is {direction} ({d['syllables']} syllables vs stanza average of {avg_syl:.1f})."
                )
                if diff > 0:
                    suggestions.append(
                        f"Line {d['line_number']}: Consider trimming {int(diff)} syllable(s) to match the stanza groove."
                    )
                else:
                    suggestions.append(
                        f"Line {d['line_number']}: Consider adding {int(-diff)} syllable(s) or holding a long melodic note."
                    )

        # Rhythm stability score (100 is perfectly uniform / groove-locked)
        # Standard deviation > 3 starts to significantly destabilize musical phrasing
        stability = max(30.0, 100.0 - (std_dev * 12.0))

        # Detect meter type
        if std_dev <= 1.0:
            meter_type = f"Strict Isometric Meter (~{round(avg_syl)} syllables)"
        elif std_dev <= 2.2:
            meter_type = f"Balanced Pop/Folk Phrasing (~{round(avg_syl)} syllables)"
        else:
            meter_type = "Flexible / Dramatic Recitative (High variance)"

        return SyllableAnalysisResult(
            line_details=details,
            average_syllables=round(avg_syl, 2),
            syllable_variance=round(variance, 2),
            rhythm_stability_score=round(stability, 1),
            meter_type=meter_type,
            warnings=warnings,
            suggestions=suggestions
        )
