"""Instrumentation and Acoustic Arrangement Engine for Universal AI Songwriter v2.0.

Provides detailed acoustic, frequency, and arrangement guidance for Nepali,
Indian Classical/Bollywood, and Western modern instruments.
"""

from typing import List, Dict, Any, Optional


class InstrumentationEngine:
    """Catalog of acoustic/electronic instruments with frequency placement and vocal support roles."""

    NEPALI_INSTRUMENTS = {
        "madal": {
            "name": "Madal (मादल)",
            "frequency_band": "Low-Mid (120 Hz - 450 Hz)",
            "role": "The rhythmic heartbeat of Nepali music; defines the Keharwa, Khemta, and Selo grooves.",
            "vocal_support": "Carries the tempo without masking vocal frequencies; punchy high head (daina) cuts through crisply."
        },
        "sarangi": {
            "name": "Nepali Sarangi (सारङ्गी)",
            "frequency_band": "Mid to High-Mid (300 Hz - 3.5 kHz)",
            "role": "Melodic shadow, melancholic fills between lyrical lines, echoing the singer's vocal phrasing.",
            "vocal_support": "Crucial: play fills in the pauses between vocal phrases to avoid masking vocal formant clarity."
        },
        "bansuri": {
            "name": "Bansuri Bamboo Flute (बाँसुरी)",
            "frequency_band": "High-Mid to High (800 Hz - 6 kHz)",
            "role": "Soaring pastoral melody, intro hook, emotional lift in the Pre-Chorus and Interludes.",
            "vocal_support": "Provides airy high presence; floats above the voice in the stereo field."
        },
        "tungna": {
            "name": "Tungna (टुङ्ना)",
            "frequency_band": "Mid (250 Hz - 2 kHz)",
            "role": "Himalayan folk plucked acoustic presence; rhythmic and melodic counterpoint.",
            "vocal_support": "Gives organic earthy texture under acoustic verses."
        }
    }

    INDIAN_INSTRUMENTS = {
        "tabla": {
            "name": "Tabla (तबला)",
            "frequency_band": "Low (Bayan 60–180 Hz) to High-Mid (Dayan 300–800 Hz)",
            "role": "Primary rhythm engine for Ghazal, Bhajan, Sufi, and Semi-Classical.",
            "vocal_support": "Dayan tuned precisely to the song's root key (Sa), reinforcing singer's intonation."
        },
        "sitar": {
            "name": "Sitar (सितार)",
            "frequency_band": "Full Spectrum with Sympathetic Resonance (150 Hz - 10 kHz)",
            "role": "Virtuosic classical embellishment, meend slides, shimmering sympathetic chime.",
            "vocal_support": "Plays signature opening theme and provides lush stereo fills."
        },
        "dholak": {
            "name": "Dholak (ढोलक)",
            "frequency_band": "Low-Mid (100 Hz - 500 Hz)",
            "role": "Festive, energetic folk and Qawwali rhythm; driving dance grooves.",
            "vocal_support": "Drives momentum in the Chorus and dance breaks."
        },
        "santoor": {
            "name": "Santoor (संतूर)",
            "frequency_band": "High-Mid (400 Hz - 6 kHz)",
            "role": "Shimmering, cascading hammered string ripples evoke rain, waterfalls, and mountain breezes.",
            "vocal_support": "Delicate background sparkle; does not compete with vocal presence."
        },
        "harmonium": {
            "name": "Harmonium (हारमोनियम)",
            "frequency_band": "Low-Mid to High-Mid (150 Hz - 3 kHz)",
            "role": "Melodic reinforcement in Ghazal and Sufi; steady reed drone.",
            "vocal_support": "Acts as the singer's direct melodic mirror during live performance."
        },
        "shehnai": {
            "name": "Shehnai (शहनाई)",
            "frequency_band": "Mid to High (600 Hz - 5 kHz)",
            "role": "Auspicious celebration or poignant ceremonial longing.",
            "vocal_support": "Reserved for instrumental interludes and dramatic chorus climaxes."
        }
    }

    WESTERN_INSTRUMENTS = {
        "acoustic_guitar": {
            "name": "Acoustic Steel/Nylon Guitar",
            "frequency_band": "Full Spectrum (80 Hz - 12 kHz)",
            "role": "Harmonic foundation, fingerpicked intimacy, rhythmic strumming.",
            "vocal_support": "Scoop 300–500 Hz in mix to create space for vocal warmth."
        },
        "piano": {
            "name": "Grand Piano / Upright Piano",
            "frequency_band": "Deep Lows to High Air (27 Hz - 8 kHz)",
            "role": "Dynamic harmonic canvas, emotional arpeggios, solid root bass notes.",
            "vocal_support": "Keep left-hand bass away from muddy low-mid vocal frequencies."
        },
        "strings": {
            "name": "Orchestral String Section (Violin, Viola, Cello, Double Bass)",
            "frequency_band": "Complete Range (40 Hz - 15 kHz)",
            "role": "Cinematic swells, emotional underpinning, dramatic counter-melodies.",
            "vocal_support": "Panned wide in stereo, creating a supportive emotional bed surrounding the centered vocal."
        },
        "electric_bass": {
            "name": "Electric Bass / 808 Sub-Bass",
            "frequency_band": "Sub & Low (35 Hz - 250 Hz)",
            "role": "Root-note anchor, low-end power, rhythmic lock with kick drum.",
            "vocal_support": "Occupies frequency space below 100 Hz, leaving the lead vocal entirely unclouded."
        },
        "drums": {
            "name": "Studio Drum Kit",
            "frequency_band": "Sub Kick (50 Hz) to Shimmering Cymbals (16 kHz)",
            "role": "Rhythmic backbone; defines groove energy and section transitions.",
            "vocal_support": "Snare and kick provide temporal pocket for vocal cadence."
        }
    }

    def recommend_instrumentation_lineup(self, genre: str, language: str = "nepali") -> Dict[str, Any]:
        """Assemble an acoustically balanced instrument ensemble for the target genre."""
        g = genre.lower()
        if "folk" in g or "lok" in g:
            core = [self.NEPALI_INSTRUMENTS["madal"], self.NEPALI_INSTRUMENTS["bansuri"], self.WESTERN_INSTRUMENTS["acoustic_guitar"]]
            flavor = [self.NEPALI_INSTRUMENTS["sarangi"], self.WESTERN_INSTRUMENTS["electric_bass"]]
        elif "ghazal" in g or "sufi" in g:
            core = [self.INDIAN_INSTRUMENTS["tabla"], self.INDIAN_INSTRUMENTS["harmonium"], self.WESTERN_INSTRUMENTS["acoustic_guitar"]]
            flavor = [self.INDIAN_INSTRUMENTS["sarangi"], self.INDIAN_INSTRUMENTS["santoor"], self.WESTERN_INSTRUMENTS["strings"]]
        elif "rock" in g:
            core = [self.WESTERN_INSTRUMENTS["electric_bass"], self.WESTERN_INSTRUMENTS["drums"]]
            flavor = [self.WESTERN_INSTRUMENTS["acoustic_guitar"], self.WESTERN_INSTRUMENTS["strings"]]
        else: # Pop / Contemporary
            core = [self.WESTERN_INSTRUMENTS["acoustic_guitar"], self.WESTERN_INSTRUMENTS["piano"], self.WESTERN_INSTRUMENTS["electric_bass"], self.WESTERN_INSTRUMENTS["drums"]]
            flavor = [self.NEPALI_INSTRUMENTS["bansuri"] if "nepali" in language else self.WESTERN_INSTRUMENTS["strings"]]

        return {
            "genre": genre,
            "core_instruments": core,
            "accent_instruments": flavor,
            "mix_advice": "High-pass acoustic instruments around 80 Hz; carve 500 Hz on strummed guitars to ensure clean vocal separation."
        }
