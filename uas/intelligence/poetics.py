"""Poetic Quality and Imagery Intelligence.

Evaluates metaphorical density, emotional depth, cliché avoidance,
and literary resonance across Nepali, Hindi, and English songwriting.
"""

from typing import List, Dict, Any, Optional
import re
from uas.languages import get_language_module
from uas.core.enums import LanguageMode, Genre


class PoeticQualityAnalyzer:
    """Evaluates the aesthetic, symbolic, and literary resonance of lyrics."""

    # Common generic songwriting clichés that lower originality
    CLICHE_PATTERNS = [
        re.compile(r'\b(baby\s+baby|yeah\s+yeah\s+yeah|oh\s+oh\s+oh)\b', re.IGNORECASE),
        re.compile(r'\b(crying\s+in\s+the\s+rain|broken\s+heart\s+again)\b', re.IGNORECASE),
        re.compile(r'\b(दिल\s+दिया\s+दर्द\s+लिया|आँखों\s+में\s+आँसू)\b', re.IGNORECASE),
        re.compile(r'\b(माया\s+लाउँछु\s+भनेर\s+धोका\s+दियौ)\b', re.IGNORECASE),
    ]

    # Sensory and vivid imagery anchors
    SENSORY_ANCHORS = {
        "visual": ["रङ्ग", "उज्यालो", "छायाँ", "रात", "चाँदनी", "आँखा", "रंग", "सवेरा", "रोशनी", "shadow", "neon", "sunset", "golden", "horizon"],
        "tactile": ["शीतल", "न्यानो", "स्पर्श", "बतास", "छूना", "धड़कन", "काँप", "warm", "shiver", "velvet", "freeze", "burn", "breeze"],
        "auditory": ["सुसेली", "धुन", "गुञ्जन", "आवाज", "सन्नाटा", "चीख़", "राग", "whisper", "echo", "scream", "thunder", "melody", "silence"],
    }

    def __init__(self, default_language: LanguageMode = LanguageMode.NEPALI):
        self.default_language = default_language

    def evaluate_poetics(
        self,
        lines: List[str],
        language_mode: Optional[LanguageMode] = None,
        genre: Genre = Genre.ROMANTIC
    ) -> Dict[str, Any]:
        """Assess lyrical depth, sensory imagery, and originality."""
        lang = language_mode or self.default_language
        full_text = " ".join(lines).lower()

        # 1. Cliché detection
        cliches_found = []
        for pattern in self.CLICHE_PATTERNS:
            matches = pattern.findall(full_text)
            if matches:
                cliches_found.extend(matches)

        # 2. Sensory Imagery Analysis
        sensory_counts = {"visual": 0, "tactile": 0, "auditory": 0}
        for sense, words in self.SENSORY_ANCHORS.items():
            for w in words:
                if w.lower() in full_text:
                    sensory_counts[sense] += 1

        total_sensory = sum(sensory_counts.values())

        # 3. Vocabulary richness (Type-Token Ratio)
        all_words = re.findall(r'[\w\u0900-\u097F]+', full_text)
        unique_words = set(all_words)
        ttr = (len(unique_words) / len(all_words)) if all_words else 0.0

        # 4. Imagery Score (0 - 100)
        imagery_score = min(100.0, 50.0 + (total_sensory * 7.5))

        # 5. Originality Score (0 - 100)
        originality_deduction = len(cliches_found) * 12.0
        originality_score = max(40.0, 90.0 - originality_deduction + (ttr * 15.0))
        originality_score = min(100.0, originality_score)

        return {
            "imagery_score": round(imagery_score, 1),
            "originality_score": round(originality_score, 1),
            "vocabulary_diversity_ttr": round(ttr, 3),
            "cliches_detected": cliches_found,
            "sensory_elements": sensory_counts,
            "recommendation": (
                "Rich, vivid poetic texture." if total_sensory >= 3 and not cliches_found
                else "Enhance sensory descriptions (sight, touch, sound) and replace generic emotional phrases with concrete metaphors."
            )
        }
