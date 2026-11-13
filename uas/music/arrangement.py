"""Song Arrangement Mapping Engine for Universal AI Songwriter v2.0.

Provides section-by-section dynamic layering, entry points, and structural orchestration.
"""

from typing import List, Dict, Any, Optional


class ArrangementEngine:
    """Orchestrates arrangement maps across Intro, Verse, Pre-Chorus, Chorus, Bridge, and Outro."""

    def generate_arrangement_map(
        self,
        genre: str = "pop",
        instrument_lineup: Optional[List[str]] = None
    ) -> List[Dict[str, Any]]:
        """Generate dynamic instrumentation and vocal layering roadmap across the song."""
        instruments = instrument_lineup or ["Acoustic Guitar", "Piano", "Bass", "Drums / Percussion", "Strings"]

        return [
            {
                "section": "Intro",
                "bars": "4 - 8 bars",
                "energy_level": "25%",
                "instrumentation_layers": [instruments[0], "Soft ambient pad"],
                "vocal_role": "None / Instrumental motif or soft hum",
                "arrangement_technique": "Establish tempo, groove, and signature melodic motif (Hook hook intro)."
            },
            {
                "section": "Verse 1",
                "bars": "8 - 16 bars",
                "energy_level": "35%",
                "instrumentation_layers": [instruments[0], instruments[1] if len(instruments) > 1 else "Keyboard"],
                "vocal_role": "Solo Lead (Intimate, conversational, close-mic)",
                "arrangement_technique": "Sparse texture giving maximum clarity to narrative storytelling."
            },
            {
                "section": "Pre-Chorus",
                "bars": "4 - 8 bars",
                "energy_level": "55%",
                "instrumentation_layers": instruments[:3] + ["Snare build or swelling cymbal"],
                "vocal_role": "Lead Vocal with subtle double-track on line endings",
                "arrangement_technique": "Rhythmic crescendo, bassline enters, driving anticipation toward Chorus."
            },
            {
                "section": "Chorus 1 (Mukhada)",
                "bars": "8 - 16 bars",
                "energy_level": "80%",
                "instrumentation_layers": instruments,
                "vocal_role": "Lead Vocal + Stereo Octave/Third Harmonies",
                "arrangement_technique": "Full frequency explosion; kick drum, bass, and lush stereo width supporting the hook."
            },
            {
                "section": "Verse 2",
                "bars": "8 - 16 bars",
                "energy_level": "45%",
                "instrumentation_layers": [instruments[0], "Subtle continuous bass groove", "Hi-hat pulse"],
                "vocal_role": "Solo Lead (Higher emotional intensity than Verse 1)",
                "arrangement_technique": "Maintains rhythmic continuity while keeping space for the vocal."
            },
            {
                "section": "Bridge (Climax / सङ्गम)",
                "bars": "8 bars",
                "energy_level": "90%",
                "instrumentation_layers": [instruments[1], "Sweeping strings", "Building tom drums"],
                "vocal_role": "Lead Vocal at highest register / Full Belting / Harmonized response",
                "arrangement_technique": "Harmonic departure; sudden drop on final bar for an a cappella vocal catch."
            },
            {
                "section": "Final Chorus",
                "bars": "16 bars",
                "energy_level": "100%",
                "instrumentation_layers": instruments + ["Ad-lib synth/sitar/flute fills", "Triumphant cymbals"],
                "vocal_role": "Full choir / Backing harmonies + Lead vocal soaring ad-libs",
                "arrangement_technique": "Maximum production peak; anthemic celebration and emotional catharsis."
            },
            {
                "section": "Outro",
                "bars": "4 - 8 bars",
                "energy_level": "20%",
                "instrumentation_layers": [instruments[0], "Gentle fading chord"],
                "vocal_role": "Whispered hook repetition fading into silence",
                "arrangement_technique": "Gradual instrument drop-out leaving only solo acoustic decay (Ritardando & Fade Out)."
            }
        ]
