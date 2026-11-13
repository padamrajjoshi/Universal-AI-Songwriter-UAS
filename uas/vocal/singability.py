"""Vocal Singability, Articulation, and Vocal Persona Evaluation Engine.

Evaluates vocal articulation friction, consonant transitions, breath availability,
and provides tailored arrangements across vocal personas:
1. Male Vocals
2. Female Vocals
3. Duet Vocals
4. Solo Vocals
5. Rap Vocals
6. Choir / Backing Vocals

Integrates with JSON-backed Singer Voice Profiles while explicitly avoiding clinical medical claims.
"""

from typing import List, Dict, Any, Tuple, Optional
from enum import Enum
import re
from uas.vocal.singer_profile import SingerVoiceProfile, SingerProfileManager
from uas.intelligence.prosody import AdvancedProsodyEngine


class VocalPersona(str, Enum):
    SOLO = "solo"
    MALE_SOLO = "male_solo"
    FEMALE_SOLO = "female_solo"
    DUET = "duet"
    RAP_VOCALIST = "rap_vocalist"
    CHOIR_BACKING = "choir_backing"


class VocalSingabilityEngine:
    """Evaluates ease of vocal articulation, phrase length hazards, and persona suitability."""

    DISCLAIMER = (
        "VOCAL PERFORMANCE NOTICE: Singability scoring evaluates acoustic and phonetic friction "
        "for music production and performance readiness. It does not provide medical diagnosis "
        "or clinical guarantees of vocal cord health. If experiencing vocal fatigue, consult a licensed laryngologist."
    )

    def __init__(self):
        self.prosody_engine = AdvancedProsodyEngine()
        self.profile_manager = SingerProfileManager()

    def evaluate_singability(
        self,
        lyrics: str,
        persona: VocalPersona = VocalPersona.SOLO,
        tempo_bpm: int = 90,
        singer_profile: Optional[SingerVoiceProfile] = None
    ) -> Dict[str, Any]:
        """
        Assess lyrics for vocal articulation ease, tongue-twisters, breath strain, and persona fit.
        """
        lines = [l.strip() for l in lyrics.strip().split("\n") if l.strip()]
        if not lines:
            return {
                "singability_score": 100.0,
                "persona": persona.value,
                "friction_index": 0.0,
                "warnings": [],
                "recommendations": [],
                "persona_direction": "No lyrics provided.",
                "disclaimer": self.DISCLAIMER
            }

        line_reports = []
        high_friction_count = 0
        breath_hazard_count = 0
        warnings = []
        recommendations = []

        for idx, line in enumerate(lines, start=1):
            prosody = self.prosody_engine.analyze_line_prosody(line)
            syl_count = prosody["spoken_syllables"]
            friction = prosody["friction_index"]

            # Articulation friction check
            is_tongue_twister = friction >= 65.0
            if is_tongue_twister:
                high_friction_count += 1
                warnings.append(f"Line {idx}: High articulation friction ({friction}/100) — consonant cluster may trip vocalist at {tempo_bpm} BPM.")
                recommendations.append(f"Line {idx}: Soften consonants or break conjuncts for cleaner vocal tracking.")

            # Breath hazard check (phrases over 16 spoken syllables without a rest)
            is_breath_hazard = syl_count >= 18
            if is_breath_hazard:
                breath_hazard_count += 1
                warnings.append(f"Line {idx}: Extended phrase ({syl_count} syllables) without breath gap.")
                recommendations.append(f"Line {idx}: Insert a [BREATH] marker or divide into two shorter hemistichs.")

            line_reports.append({
                "line_number": idx,
                "text": line,
                "syllables": syl_count,
                "friction_index": friction,
                "is_tongue_twister": is_tongue_twister,
                "breath_urgency": prosody["breath_urgency"]
            })

        # Calculate Singability Score (100 is effortless)
        avg_friction = sum(r["friction_index"] for r in line_reports) / len(line_reports)
        penalty = (high_friction_count * 8.0) + (breath_hazard_count * 10.0) + (avg_friction * 0.25)
        singability_score = round(max(20.0, min(100.0, 100.0 - penalty)), 1)

        # Persona-specific arrangements
        persona_guidance = self._get_persona_guidance(persona, tempo_bpm, singer_profile)

        status = "PASS" if singability_score >= 75.0 else ("WARNING" if singability_score >= 50.0 else "FAIL")

        return {
            "status": status,
            "singability_score": singability_score,
            "persona": persona.value,
            "average_friction_index": round(avg_friction, 1),
            "high_friction_lines_count": high_friction_count,
            "breath_hazard_lines_count": breath_hazard_count,
            "warnings": warnings,
            "recommendations": recommendations,
            "persona_direction": persona_guidance,
            "line_reports": line_reports,
            "disclaimer": self.DISCLAIMER
        }

    def _get_persona_guidance(
        self,
        persona: VocalPersona,
        bpm: int,
        profile: Optional[SingerVoiceProfile]
    ) -> Dict[str, Any]:
        """Generate specialized vocal tracking guidance for the selected persona."""
        name = profile.name if profile else "Default Vocalist"

        if persona == VocalPersona.RAP_VOCALIST:
            return {
                "delivery_style": "Crisp percussive articulation, heavy downbeat punch, rapid breath snaps",
                "mic_technique": "Dynamic mic (Shure SM7B) at 4-6 inches with dual pop filter; engage low chest resonance",
                "breath_strategy": "Place [QUICK BREATH] immediately after beat 4 snare to prepare for rapid 16th downbeat",
                "vocal_profile_notes": f"Configured for {name}; target snappy consonants and aggressive rasp on emphatic rhymes."
            }
        elif persona == VocalPersona.DUET:
            return {
                "delivery_style": "Alternating lead stanzas, converging on third/sixth interval vocal harmony during Hook",
                "mic_technique": "Two matched cardioid condensers with isolation baffles; balance gain staging to prevent bleed",
                "breath_strategy": "Stagger breath pauses between Voice A and Voice B to create seamless unbroken vocal line",
                "vocal_profile_notes": "Voice A takes verses 1-8; Voice B takes 9-16; dual harmony on Hook bars 1-8."
            }
        elif persona == VocalPersona.FEMALE_SOLO:
            return {
                "delivery_style": "Bright upper-mid formant clarity, seamless transition from Chest into Mixed/Head Voice",
                "mic_technique": "Condenser (Neumann U87 or C414) at 6-8 inches; gentle high-shelf EQ (+1.5dB @ 12kHz)",
                "breath_strategy": "Diaphragmatic support for sustained vowels; avoid throat tension on high register notes",
                "vocal_profile_notes": f"Calibrated for {name}; monitor tessitura to prevent strain in the upper register."
            }
        elif persona == VocalPersona.CHOIR_BACKING:
            return {
                "delivery_style": "Wide stereo backing stack, unified vowel shapes, soft non-percussive consonant release",
                "mic_technique": "Spaced pair stereo tracking or multi-tracked 4-part passes panned Left 80% and Right 80%",
                "breath_strategy": "Synchronized inhalation on beat 4 pickup; unified cutoff on bar endings",
                "vocal_profile_notes": "Pad chords and wordless vowel sustains (Ooh/Aah) supporting lead vocal."
            }
        else: # MALE_SOLO
            return {
                "delivery_style": "Rich low-mid chest resonance, clear diction, expressive dynamic swells",
                "mic_technique": "Large diaphragm condenser or warm ribbon mic; 5 inches off capsule",
                "breath_strategy": "Deep abdominal breaths between couplets; use natural pause before climax line",
                "vocal_profile_notes": f"Calibrated for {name}; comfortable range centered around chest/mix register."
            }
