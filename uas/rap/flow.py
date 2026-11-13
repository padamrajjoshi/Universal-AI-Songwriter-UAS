"""Rap Flow and Cadence Analysis Engine for Universal AI Songwriter.

Analyzes bar-by-bar syllable density, syllables-per-beat pocket, cadence variations,
triplet bounce, double-time bursts, pickup syllables, and breath markers at given BPM.
"""

from typing import List, Dict, Any, Tuple, Optional
import math
from uas.rap.genres import get_rap_genre_profile, RapGenreProfile
from uas.intelligence.prosody import AdvancedProsodyEngine


class RapFlowAnalyzer:
    """Analyzes rhythmic flow, metric pocket, and cadence dynamics for rap verses."""

    def __init__(self):
        self.prosody_engine = AdvancedProsodyEngine()

    def analyze_verse_flow(
        self,
        bars: List[str],
        bpm: int = 92,
        time_signature: str = "4/4",
        genre_key: str = "boom_bap",
        language: str = "nepali"
    ) -> Dict[str, Any]:
        """
        Analyze a sequence of rap bars for flow pocket, cadence variety, and breath balance.
        """
        genre_profile = get_rap_genre_profile(genre_key)
        beats_per_bar = 4 if time_signature == "4/4" else 3
        seconds_per_bar = (60.0 / bpm) * beats_per_bar

        clean_bars = [b.strip() for b in bars if b.strip()]
        if not clean_bars:
            return {
                "total_bars": 0,
                "bpm": bpm,
                "genre": genre_profile.display_name,
                "average_syllables_per_bar": 0.0,
                "flow_grade": "Incomplete",
                "bar_analyses": []
            }

        bar_analyses = []
        syllable_counts = []

        for idx, bar_text in enumerate(clean_bars, start=1):
            prosody = self.prosody_engine.analyze_line_prosody(bar_text, language=language, spoken_mode=True)
            syl_count = prosody["spoken_syllables"]
            syllable_counts.append(syl_count)

            syl_per_beat = round(syl_count / beats_per_bar, 2)

            # Determine cadence classification
            if syl_count <= 8:
                cadence = "Half-time / Spacious punchline"
                pocket_feel = "Spacious, heavy snare anticipation"
            elif syl_count <= 11:
                cadence = "Relaxed 8th-note conversational pocket"
                pocket_feel = "Laid-back, storytelling clarity"
            elif syl_count <= 18:
                cadence = "Standard 16th-note Boom Bap pocket"
                pocket_feel = "Classic head-nod groove, locked to snare on 2 and 4"
            elif syl_count <= 22:
                cadence = "Double-time technical burst"
                pocket_feel = "High velocity, aggressive forward momentum"
            else:
                cadence = "Extreme chopper / Fast-tongue flow"
                pocket_feel = "Maximum speed, high risk of vocal exhaustion"

            # Check if syllables suggest triplet phrasing (multiples of 3 per beat)
            is_triplet_candidate = (syl_count in (6, 9, 12, 15, 18)) and syl_per_beat in (1.5, 3.0, 4.5)

            # Check breath availability
            needs_breath = (syl_count >= 16) or (prosody["friction_index"] >= 60.0)

            # Pickup syllables indicator (starts with quick conjunction e.g. 'र', 'तर', 'अनि', 'aur')
            has_pickup = any(bar_text.startswith(p + " ") for p in ("र", "तर", "अनि", "जब", "aur", "par", "and", "but"))

            bar_analyses.append({
                "bar_number": idx,
                "text": bar_text,
                "spoken_syllables": syl_count,
                "written_aksharas": prosody["written_aksharas"],
                "syllables_per_beat": syl_per_beat,
                "cadence_type": cadence,
                "pocket_feel": pocket_feel,
                "is_triplet_candidate": is_triplet_candidate,
                "has_pickup_syllables": has_pickup,
                "friction_index": prosody["friction_index"],
                "breath_recommended": needs_breath,
                "duration_seconds": round(seconds_per_bar, 2)
            })

        avg_syl = sum(syllable_counts) / len(syllable_counts)
        variance = sum((s - avg_syl) ** 2 for s in syllable_counts) / len(syllable_counts)
        std_dev = math.sqrt(variance)

        # Check alignment with target genre ideal range
        min_ideal, max_ideal = genre_profile.ideal_syllables_per_bar
        bars_in_pocket = sum(1 for s in syllable_counts if min_ideal <= s <= max_ideal)
        pocket_percentage = round((bars_in_pocket / len(clean_bars)) * 100, 1)

        # Evaluate flow variety and consistency
        cadence_types_used = set(b["cadence_type"] for b in bar_analyses)
        has_flow_switches = len(cadence_types_used) >= 2

        if std_dev <= 1.5 and pocket_percentage >= 75:
            flow_grade = "Pocket-Locked (Exceptional consistency)"
        elif has_flow_switches and pocket_percentage >= 60:
            flow_grade = "Dynamic Technical Flow (Excellent variety with control)"
        elif std_dev > 4.0:
            flow_grade = "Erratic / Needs Meter Tightening"
        else:
            flow_grade = "Standard Functional Flow"

        return {
            "total_bars": len(clean_bars),
            "bpm": bpm,
            "time_signature": time_signature,
            "seconds_per_bar": round(seconds_per_bar, 2),
            "genre": genre_profile.display_name,
            "genre_ideal_syllables": f"{min_ideal} - {max_ideal} syl/bar",
            "average_syllables_per_bar": round(avg_syl, 1),
            "syllable_standard_deviation": round(std_dev, 2),
            "bars_in_genre_pocket": f"{bars_in_pocket}/{len(clean_bars)} ({pocket_percentage}%)",
            "flow_grade": flow_grade,
            "has_flow_switches": has_flow_switches,
            "cadence_variety_count": len(cadence_types_used),
            "bar_analyses": bar_analyses
        }
