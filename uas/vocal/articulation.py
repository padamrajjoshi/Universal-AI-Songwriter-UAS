"""Vocal Diction and Articulation Engine for Universal AI Songwriter v2.0.

Provides technical guidance on consonant clarity, vowel purity, tongue-jaw relaxation,
and phonological transitions across Nepali, Hindi, and English singing.
"""

from typing import List, Dict, Any, Optional


class VocalArticulationEngine:
    """Guides singers on clear diction, jaw relaxation, and multi-script articulation."""

    ARTICULATION_RULES = {
        "nepali": [
            ("Retroflex vs Dental Consonants", "Carefully distinguish retroflex (ट, ठ, ड, ढ) pronounced with curled tongue tip from soft dental (त, थ, द, ध) touching upper teeth."),
            ("Aspirated Consonants", "Ensure crisp, gentle bursts of air on aspirated consonants (ख, घ, छ, झ, थ, ध, फ, भ) without causing microphone popping."),
            ("Chandrabindu & Anusvara", "Sing nasalized vowels (ँ) naturally through both mouth and nose rather than closing the mouth into an early 'm' or 'n'."),
            ("Schwa Retention in Singing", "In spoken Nepali, final schwas are often dropped ('मन' sounds like 'man'). In singing, sustain the musical note on the open vowel without clipping abruptly.")
        ],
        "hindi": [
            ("Urdu Nukta Consonants", "Maintain soft fricative elegance on ज़ (z), फ़ (f), ख़ (kh), ग़ (gh) without over-guttural harshness."),
            ("Pure Long Vowels", "Keep sustained vowels (आ, ई, ऊ, ओ) perfectly steady without closing into unwanted diphthongs on held notes."),
            ("Subtle Nasalization", "Ensure delicate, musical bindi articulation (e.g. 'मैं', 'नहीं') rather than harsh nasal pinching.")
        ],
        "english": [
            ("Diphthong Management", "Singers must sustain the first vowel of a diphthong (e.g. sustain [a] in 'night' or 'fire') and touch the closing [i] or [u] only on the final millisecond before moving on."),
            ("Consonant Placement", "Place hard consonants (p, b, t, d, k, g) rhythmically crisp on the beat, then open instantly to the vowel."),
            ("Jaw Relaxation", "Allow the jaw to release naturally downwards rather than jutting forward on high belt notes.")
        ]
    }

    def get_articulation_guidance(self, language: str = "nepali") -> List[Dict[str, str]]:
        """Return diction and articulation tips for the target language."""
        lang_key = "nepali"
        if "hindi" in language.lower():
            lang_key = "hindi"
        elif "english" in language.lower():
            lang_key = "english"

        rules = self.ARTICULATION_RULES[lang_key]
        return [{"technique": r[0], "instruction": r[1]} for r in rules]
