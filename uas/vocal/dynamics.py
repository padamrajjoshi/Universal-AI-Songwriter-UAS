"""Vocal Dynamics and Intensity Control Engine for Universal AI Songwriter v2.0.

Provides technical dynamics guidance (Whisper to Belt) and safe acoustic projection.
"""

from typing import List, Dict, Any, Optional


class VocalDynamicsEngine:
    """Manages dynamics, acoustic projection, and safe vocal intensity scaling."""

    DYNAMIC_LEVELS = {
        "whisper": {
            "symbol": "ppp",
            "intensity_percent": 15,
            "description": "Intimate breathy whisper, mic close-up, maximum emotional vulnerability.",
            "safety": "Keep air pressure gentle; do not press vocal folds together."
        },
        "soft": {
            "symbol": "p",
            "intensity_percent": 30,
            "description": "Quiet, tender, conversational speech-level delivery.",
            "safety": "Ensure gentle continuous breath flow."
        },
        "gentle": {
            "symbol": "mp",
            "intensity_percent": 45,
            "description": "Warm, mellow, unhurried melody carrying narrative storytelling.",
            "safety": "Neutral larynx, balanced tone."
        },
        "medium": {
            "symbol": "mf",
            "intensity_percent": 65,
            "description": "Confident, clear, vibrant tone; standard energetic verse/pre-chorus.",
            "safety": "Support from lower abdomen and intercostal ribs."
        },
        "full_voice": {
            "symbol": "f",
            "intensity_percent": 85,
            "description": "Commanding, resonant, powerful chorus hook delivery.",
            "safety": "Utilize pharyngeal squillo (singer's formant) rather than brute throat pushing."
        },
        "belt": {
            "symbol": "ff",
            "intensity_percent": 95,
            "description": "Electrifying, high-energy climax note in high mixed voice.",
            "safety": "CRITICAL: Never yell or force heavy chest voice. Modify vowels (e.g. narrow open vowels) and maintain twang/pharyngeal resonance."
        }
    }

    def get_dynamic_guidance_for_section(self, section_name: str) -> Dict[str, Any]:
        """Return dynamic intensity instructions for a song section."""
        sec = section_name.lower()
        if "intro" in sec or "outro" in sec:
            return self.DYNAMIC_LEVELS["soft"]
        if "verse" in sec:
            return self.DYNAMIC_LEVELS["gentle"]
        if "pre" in sec:
            return self.DYNAMIC_LEVELS["medium"]
        if "chorus" in sec or "hook" in sec:
            return self.DYNAMIC_LEVELS["full_voice"]
        if "bridge" in sec:
            return self.DYNAMIC_LEVELS["belt"]
        return self.DYNAMIC_LEVELS["medium"]
