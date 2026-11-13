"""Vocal Register and Voice Control Engine for Universal AI Songwriter v2.0.

Provides pedagogical and performance instructions for Chest Voice, Head Voice,
Mixed Voice, and Falsetto, mapping safe register transitions across song sections.
"""

from typing import List, Dict, Any, Optional


class VocalRegisterEngine:
    """Guides singers on register coordination, acoustic placement, and vocal safety."""

    REGISTERS = {
        "chest": {
            "name": "Chest Voice (Modal Voice / Thyroarytenoid Dominant)",
            "sensation": "Full, warm acoustic vibration felt predominantly in the chest and lower vocal tract.",
            "musical_use": "Verses, intimate conversational storytelling, grounded emotional foundations.",
            "technique": "Keep the larynx neutral; avoid driving heavy chest coordination into high pitches (no pulling chest).",
            "suitable_sections": ["Verse 1", "Verse 2", "Outro"]
        },
        "mixed": {
            "name": "Mixed Voice (Voix Mixte / Coordinated TA-CT)",
            "sensation": "Blended resonance balancing mouth/pharyngeal presence with upward skull sensation.",
            "musical_use": "Commercial pop choruses, soaring emotional hooks, powerful sustained high notes without straining.",
            "technique": "Allow the cricothyroid muscles to tilt the thyroid cartilage while maintaining gentle vocal fold closure and narrow vowel modification.",
            "suitable_sections": ["Pre-Chorus", "Chorus", "Bridge Climax"]
        },
        "head": {
            "name": "Head Voice (Cricothyroid Dominant with Vocal Fold Closure)",
            "sensation": "Ring, chime, and acoustic sensation behind the soft palate and upper cranium.",
            "musical_use": "Tender emotional expressions, soaring melismatic passages, classical and semi-classical melodies.",
            "technique": "Maintain gentle subglottic breath flow with lifted soft palate; produces a clean, bell-like, connected tone.",
            "suitable_sections": ["Pre-Chorus", "Bridge", "Chorus Harmonies"]
        },
        "falsetto": {
            "name": "Falsetto (Incomplete Vocal Fold Closure)",
            "sensation": "Airy, soft, delicate release; breathy vocal texture.",
            "musical_use": "Heartbreaking vulnerability, emotional whispers, modern R&B and Indie styling.",
            "technique": "Vocal folds vibrate only along the ligamentous edges with a slight posterior chink. Use intentionally for stylistic color.",
            "suitable_sections": ["Outro", "Intimate Intro", "Bridge Echoes"]
        }
    }

    def get_register_map_for_song(self) -> Dict[str, Dict[str, str]]:
        """Map recommended vocal registers across standard song sections."""
        return {
            "Intro": {
                "recommended_register": "Chest Voice (Soft) or Falsetto Hum",
                "dynamics": "pianissimo (pp) to piano (p)",
                "technique": "Relaxed vocal tract, low breath resistance, setting the emotional mood."
            },
            "Verse 1": {
                "recommended_register": "Comfortable Chest Voice (Modal)",
                "dynamics": "mezzo-piano (mp)",
                "technique": "Conversational, speech-level singing; crisp consonants and natural diction."
            },
            "Pre-Chorus": {
                "recommended_register": "Transition from Chest into Early Mix",
                "dynamics": "mezzo-forte (mf)",
                "technique": "Gradual crescendo; narrow open vowels slightly (e.g. modify [ae] toward [eh]) as pitch ascends."
            },
            "Chorus": {
                "recommended_register": "Coordinated Mixed Voice (Full)",
                "dynamics": "forte (f)",
                "technique": "High vocal energy with forward pharyngeal resonance. Do not shout; let resonance amplify the sound."
            },
            "Verse 2": {
                "recommended_register": "Chest Voice with Warm Resonance",
                "dynamics": "mezzo-forte (mf)",
                "technique": "Slightly richer tone than Verse 1 to reflect story development."
            },
            "Bridge": {
                "recommended_register": "High Mix / Head Voice / Controlled Emotional Belt",
                "dynamics": "fortissimo (ff) tapering to piano (p)",
                "technique": "Maximum dramatic peak. Ensure stable breath support from the core; avoid constricting the throat."
            },
            "Outro": {
                "recommended_register": "Head Voice / Falsetto / Intimate Chest Voice",
                "dynamics": "decrescendo to pianissimo (pp)",
                "technique": "Gentle, breathy release fading into instrumental decay."
            }
        }
