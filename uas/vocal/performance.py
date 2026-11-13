"""Emotional Performance and Vocal Expression Engine for Universal AI Songwriter v2.0.

Generates complete emotional intensity curves and performance direction for every song section.
"""

from typing import List, Dict, Any, Optional


class EmotionalPerformanceEngine:
    """Calculates section-by-section emotional intensity curves and stylistic performance colors."""

    EMOTIONAL_PROFILES = {
        "romantic": {
            "tone_color": "Warm, tender, velvety, intimate breath connection",
            "curve": [
                ("Intro", 20, "Anticipatory, dreamy atmosphere"),
                ("Verse 1", 35, "Intimate confession, speech-level warmth"),
                ("Pre-Chorus", 55, "Rising emotional longing and anticipation"),
                ("Chorus", 80, "Open-hearted, radiant celebration of love"),
                ("Verse 2", 45, "Deeper certainty, grounded affection"),
                ("Bridge", 90, "Vulnerable peak, complete emotional surrender"),
                ("Final Chorus", 95, "Triumphant, soaring climax"),
                ("Outro", 30, "Gentle, whispered intimacy lingering after the song")
            ]
        },
        "heartbreak": {
            "tone_color": "Breathy, fractured, dark, tearful resonance",
            "curve": [
                ("Intro", 25, "Hollow, sorrowful silence"),
                ("Verse 1", 40, "Numb recounting of painful memories"),
                ("Pre-Chorus", 60, "Mounting grief and realization of separation"),
                ("Chorus", 85, "Agonized, soaring cry of the wounded heart"),
                ("Verse 2", 50, "Heavy melancholy, lingering regret"),
                ("Bridge", 95, "Cathartic emotional collapse / desperate plea"),
                ("Final Chorus", 90, "Defiant sorrow resigning to fate"),
                ("Outro", 20, "Fading into lonely silence")
            ]
        },
        "folk_joy": {
            "tone_color": "Bright, buoyant, earthen, ringing forward placement",
            "curve": [
                ("Intro", 40, "Playful instrumental call"),
                ("Verse 1", 50, "Cheery storytelling, syncopated bounce"),
                ("Pre-Chorus", 70, "Gathering community energy"),
                ("Chorus", 85, "Lively choral singalong hook"),
                ("Verse 2", 60, "Witty conversational exchange"),
                ("Bridge", 90, "High mountain vocal call (Dohori peak)"),
                ("Final Chorus", 100, "Full festive celebratory dance peak"),
                ("Outro", 50, "Echoing mountain laughter and fading beat")
            ]
        }
    }

    def generate_performance_curve(self, theme: str = "romantic") -> List[Dict[str, Any]]:
        """Generate structured section-by-section emotional intensity roadmap."""
        t_key = "romantic"
        if any(w in theme.lower() for w in ["sad", "heartbreak", "separation", "tears", "विरह"]):
            t_key = "heartbreak"
        elif any(w in theme.lower() for w in ["folk", "joy", "celebration", "dohori", "लोक"]):
            t_key = "folk_joy"

        profile = self.EMOTIONAL_PROFILES[t_key]
        return [
            {
                "section": sec,
                "intensity_percentage": pct,
                "tone_quality": profile["tone_color"],
                "performance_guidance": desc
            }
            for sec, pct, desc in profile["curve"]
        ]
