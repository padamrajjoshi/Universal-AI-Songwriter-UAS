"""Word Stretching and Vowel Extension Engine for Universal AI Songwriter v2.0.

Identifies naturally stretchable vowels and emotional climax words,
preventing awkward consonant elongation and ensuring fluid vocal phrasing.
"""

from typing import List, Dict, Any, Optional
import re


class WordStretchingEngine:
    """Analyzes lyrical words to recommend natural vowel elongation points."""

    LONG_VOWELS_DEV = set("आईऊएऐओऔाीूेैोौ")
    SHORT_VOWELS_DEV = set("अइउऋिुृ")
    STOP_CONSONANTS_DEV = set("कखगघचछजझटठडढतथदधनपफबभ")

    def analyze_word_stretchability(self, word: str, language: str = "nepali") -> Dict[str, Any]:
        """
        Analyze whether a word can be musically elongated on sustained notes,
        identifying the exact vowel nucleus to stretch.
        """
        w = word.strip()
        if not w:
            return {"word": "", "can_stretch": False, "recommended_stretch": "", "explanation": "Empty word"}

        # Devanagari analysis
        if re.search(r'[\u0900-\u097F]', w):
            # Check for long vowel signs
            has_long_vowel = any(ch in self.LONG_VOWELS_DEV for ch in w)
            # Find the primary vowel nucleus to stretch
            chars = list(w)
            stretch_index = -1
            for i, ch in enumerate(chars):
                if ch in self.LONG_VOWELS_DEV:
                    stretch_index = i
                    break

            if stretch_index != -1:
                # E.g. "माया" -> "मा— या"
                prefix = "".join(chars[:stretch_index + 1])
                suffix = "".join(chars[stretch_index + 1:])
                stretched_format = f"{prefix}— {suffix}".strip()
                return {
                    "word": w,
                    "can_stretch": True,
                    "recommended_stretch": stretched_format,
                    "stretch_syllable": prefix,
                    "resolution_syllable": suffix,
                    "explanation": f"Sustain the open vowel on '{prefix}' for 2–3 beats; release gently on '{suffix}'."
                }
            else:
                # Inherent short vowel
                return {
                    "word": w,
                    "can_stretch": False,
                    "recommended_stretch": w,
                    "explanation": f"Word '{w}' contains only short syllables; better suited for crisp eighth-note rhythmic delivery rather than prolonged holding."
                }

        # English analysis
        w_lower = w.lower()
        # Find vowel groups
        vowel_match = re.search(r'([aeiouy]+)', w_lower)
        if vowel_match and len(vowel_match.group(1)) > 1 or w_lower.endswith(("e", "y", "ay", "ow", "ight")):
            v = vowel_match.group(1)
            start, end = vowel_match.span()
            stretched = f"{w[:end]}—{w[end:]}"
            return {
                "word": w,
                "can_stretch": True,
                "recommended_stretch": stretched,
                "explanation": f"Sustain the open vowel sound [{v}] and touch the closing consonant only at the end of the note duration."
            }

        return {
            "word": w,
            "can_stretch": True,
            "recommended_stretch": f"{w}—",
            "explanation": "Sustain the central vowel sound without hardening the consonants."
        }

    def plan_line_stretching(self, line: str, language: str = "nepali") -> List[Dict[str, Any]]:
        """Analyze all words in a lyrical line to highlight optimal holding notes."""
        words = line.strip().split()
        return [self.analyze_word_stretchability(w, language) for w in words if w]
