"""Singability and Pronunciation Intelligence.

Detects vocal articulation bottlenecks, harsh consonant clusters,
uncomfortable vowel transitions, and tongue-twisters at musical tempo.
"""

from typing import List, Dict, Any, Optional
import re
from uas.languages import get_language_module
from uas.core.enums import LanguageMode
from uas.core.models import PronunciationIssue, PronunciationReport


class PronunciationAnalyzer:
    """Evaluates vocal singability and articulation ergonomics."""

    def __init__(self, default_language: LanguageMode = LanguageMode.NEPALI):
        self.default_language = default_language

    def analyze_singability(
        self,
        lines: List[str],
        language_mode: Optional[LanguageMode] = None,
        tempo_bpm: int = 100
    ) -> PronunciationReport:
        """
        Evaluate full song or stanza for vocal delivery ease.
        At high tempos (BPM > 120), consonant articulation is penalized more heavily.
        """
        lang = language_mode or self.default_language
        module = get_language_module(lang)

        all_issues: List[PronunciationIssue] = []
        clean_lines = [l.strip() for l in lines if l.strip()]

        for idx, line in enumerate(clean_lines, start=1):
            line_issues = module.analyze_pronunciation(line, line_number=idx)
            all_issues.extend(line_issues)

            # High tempo check: lines with > 16 syllables at fast tempo create vocal breathlessness
            syl_count = module.count_syllables(line)
            if tempo_bpm >= 120 and syl_count >= 16:
                all_issues.append(PronunciationIssue(
                    line_number=idx,
                    phrase=line[:40] + ("..." if len(line) > 40 else ""),
                    issue_type="rapid_articulation_crowding",
                    recommended_alternative="Split into two lines or introduce a rest/breath mark (caesura)",
                    explanation=f"At {tempo_bpm} BPM, singing {syl_count} syllables in one breath causes breathless rushed phrasing."
                ))

        # Singability Index (starts at 100.0, deducts for each vocal obstacle)
        deductions = len(all_issues) * 7.5
        singability_index = max(35.0, 100.0 - deductions)

        # Delivery notes
        if singability_index >= 90:
            delivery_notes = "Smooth, natural vocal phrasing. Melodic lines breathe effortlessly."
        elif singability_index >= 75:
            delivery_notes = "Generally singable; watch out for highlighted consonant clusters during vocal tracking."
        else:
            delivery_notes = "Multiple articulation hurdles detected. Singer may stumble on fast phrasing or consonant transitions."

        return PronunciationReport(
            singability_index=round(singability_index, 1),
            issues=all_issues,
            vocal_delivery_notes=delivery_notes
        )
