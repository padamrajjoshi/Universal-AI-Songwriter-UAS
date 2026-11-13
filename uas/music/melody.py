"""Melody Direction and Contour Planning Engine for Universal AI Songwriter v2.0.

Plans melodic motion (ascending, descending, arch, leaps, resolution)
using both Western notes and Indian Sargam, mapping thematic emotional peaks.
"""

from typing import List, Dict, Any, Optional
from uas.music.theory import MusicTheory


class MelodyEngine:
    """Generates melodic contours, climaxes, and pitch directions for song sections."""

    def plan_section_melody(
        self,
        section_name: str,
        root_key: str = "C",
        scale_type: str = "major",
        raga_name: Optional[str] = "yaman"
    ) -> Dict[str, Any]:
        """Generate structured melodic contour recommendations for a specific song section."""
        sec = section_name.lower()

        if "intro" in sec:
            contour = "Ascending Motifs & Ambient Exposition"
            opening_swara = "Sa"
            direction = "Start on tonic Sa, gently outline the scale chord tones (Sa-Ga-Pa), establishing key center."
            climax_swara = "Pa"
            resolution = "Gentle descent to Re, hanging suspended to welcome Verse 1."
            energy = 30
        elif "verse" in sec:
            contour = "Stepwise Conversational Wave (Mandra to Madhya Saptak)"
            opening_swara = "Ga" if scale_type == "major" else "Sa"
            direction = "Start comfortably in middle register. Use stepwise motion with minimal leaps to support clear storytelling."
            climax_swara = "Pa"
            resolution = "Resolves cleanly on the tonic Sa or third Ga, allowing words to breathe."
            energy = 45
        elif "pre" in sec:
            contour = "Ascending Climber (Madhya to Taar Saptak)"
            opening_swara = "Ma"
            direction = "Gradual stepwise climb through Ma to Dha, creating tension and emotional hunger for the Chorus."
            climax_swara = "Ni"
            resolution = "Suspended on dominant leading note (Ni / Tivra Ma), leaning forward into the Chorus downbeat."
            energy = 65
        elif "chorus" in sec or "मुखडा" in sec:
            contour = "Arch & Anthemic Climax (Peak on Taar Sa')"
            opening_swara = "Sa'" if "pop" in scale_type else "Pa"
            direction = "Explosive opening leap to dominant Pa or high Sa'. Wide melodic range, memorable repeated motives."
            climax_swara = "Sa' (Taar Saptak)"
            resolution = "Sweeping descent through Pa-Ma-Ga to resolve solidly on the home tonic Sa."
            energy = 85
        elif "bridge" in sec:
            contour = "Highest Dynamic Departure & Climax Peak"
            opening_swara = "Dha"
            direction = "Highest vocal register in the song. Unexpected harmonic leaps into high Re' or Ga', delivering maximum vulnerability."
            climax_swara = "Re' / Ga' (High Octave Peak)"
            resolution = "Dramatic pause / fermata followed by a cappella drop into the final triumphant Chorus."
            energy = 95
        else: # Outro
            contour = "Descending Lullaby & Fade"
            opening_swara = "Pa"
            direction = "Descending soft echoes of the main hook line, fading out gently."
            climax_swara = "Pa"
            resolution = "Sustained tonic Sa fading into acoustic decay."
            energy = 25

        # Convert Sargam swaras to Western pitch names
        opening_western = MusicTheory.sargam_to_western(opening_swara.replace("'", ""), root_key)
        climax_western = MusicTheory.sargam_to_western(climax_swara.replace("'", ""), root_key)

        return {
            "section": section_name,
            "melodic_contour": contour,
            "opening_note": {
                "sargam": opening_swara,
                "western": opening_western
            },
            "climax_note": {
                "sargam": climax_swara,
                "western": climax_western
            },
            "melodic_direction": direction,
            "melodic_resolution": resolution,
            "relative_energy_percent": energy,
            "raga_flavor": raga_name or "Adaptive"
        }
