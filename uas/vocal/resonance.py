"""Vocal Resonance and Articulation Intelligence for Universal AI Songwriter v2.0.

Explains acoustic tract filtering (Chest, Oral, Pharyngeal, Head resonance),
prevents harmful throat constriction and excessive nasality, and provides vowel modification rules.
"""

from typing import List, Dict, Any, Optional


class VocalResonanceEngine:
    """Acoustic resonance shaping and vowel modification engine."""

    RESONANCE_AREAS = {
        "chest": {
            "name": "Chest Resonance (Tracheal / Thoracic Sympathetic Vibration)",
            "mechanism": "Sympathetic vibration felt in the sternum during lower-pitch phonation.",
            "guidance": "Gives fullness to baritone and alto lines. It is a sensation, not an independent acoustic amplifier."
        },
        "oral": {
            "name": "Oral Resonance (Buccal Cavity Shaping)",
            "mechanism": "Formed by the mouth cavity, jaw release, and neutral tongue position.",
            "guidance": "Essential for clear vowel identification and intelligible lyric delivery."
        },
        "pharyngeal": {
            "name": "Pharyngeal Resonance (Throat / Epilarynx Tube)",
            "mechanism": "The space behind the tongue and above the larynx (oropharynx and laryngopharynx).",
            "guidance": "The secret to the singer's formant (2.8 kHz - 3.2 kHz squillo) allowing vocals to cut through dense rock or orchestral mixes without shouting."
        },
        "nasal": {
            "name": "Nasal Resonance (Velopharyngeal Port)",
            "mechanism": "Acoustic energy coupling into the nasal cavity via lowering of the soft palate (velum).",
            "guidance": "Essential for nasal consonants (M, N, ङ, Anusvara ं). Excessive nasality on vowels can sound pinched or thin; keep the soft palate elevated on non-nasal vowels."
        },
        "head": {
            "name": "Head Resonance (Post-Nasal / Cranial Sympathetic Vibration)",
            "mechanism": "Perceived vibrations in the facial bones, sinuses, and crown of the head.",
            "guidance": "Dominant sensation during high-pitch singing in mixed and head voice."
        }
    }

    VOWEL_MODIFICATIONS = {
        "A (आ / aa)": {
            "low_register": "Pure open Italian [a] (as in 'father' or 'माया').",
            "high_register": "Modify towards [ʌ] ('uh') or rounded [ɑ] to prevent horizontal spreading of the mouth and tongue retraction."
        },
        "E (ई / ee)": {
            "low_register": "Bright, clean [i] (as in 'meet' or 'गीत').",
            "high_register": "Modify towards [ɪ] ('ih' as in 'bit') with dropped jaw to prevent vocal fold compression and harsh shrillness."
        },
        "EI (ए / ay)": {
            "low_register": "Crisp [e] (as in 'day' or 'मेरो').",
            "high_register": "Modify towards open [ɛ] ('eh' as in 'bed') allowing the pharynx to stay spacious."
        },
        "O (ओ / oh)": {
            "low_register": "Rounded [o] (as in 'boat' or 'धून').",
            "high_register": "Modify towards [ɔ] ('aw' as in 'saw') to keep the laryngeal space open."
        },
        "U (ऊ / oo)": {
            "low_register": "Deep rounded [u] (as in 'moon' or 'मुटु').",
            "high_register": "Modify towards [ʊ] ('foot') with relaxed lips to avoid constricting the oral outlet."
        }
    }

    def get_vowel_modification_tips(self) -> Dict[str, Any]:
        """Return vowel modification guidance for high-register singing."""
        return {
            "pedagogical_rule": (
                "Sound is produced by the vocal folds and acoustically filtered by the vocal tract. "
                "As pitch rises, vocal tract acoustics must adapt by modifying vowels to maintain acoustic resonance "
                "without pushing excessive breath pressure or tightening the throat muscles."
            ),
            "vowel_modifications": self.VOWEL_MODIFICATIONS
        }
