"""Musical Scales, Indian Ragas, and Vocal Range Key Recommendation Engine.

Provides complete Western scale collections, Indian Classical Ragas
(with Aroha, Avaroha, Pakad, Vadi, Samvadi), Nepali folk modes,
and personalized scale recommendations based on actual singer range and emotional mood.
"""

from typing import List, Dict, Any, Optional, Tuple
from uas.music.theory import MusicTheory


class ScaleEngine:
    """Manages Western scales, Indian Classical Ragas, and key transposition."""

    WESTERN_SCALES = {
        "major": {
            "name": "Major (Ionian)",
            "intervals": [0, 2, 4, 5, 7, 9, 11],
            "mood": "Bright, uplifting, triumphant, romantic, clear",
        },
        "natural_minor": {
            "name": "Natural Minor (Aeolian)",
            "intervals": [0, 2, 3, 5, 7, 8, 10],
            "mood": "Sad, melancholic, reflective, serious, emotional",
        },
        "harmonic_minor": {
            "name": "Harmonic Minor",
            "intervals": [0, 2, 3, 5, 7, 8, 11],
            "mood": "Exotic, dramatic, intense, gothic, Middle Eastern flavor",
        },
        "melodic_minor": {
            "name": "Melodic Minor (Ascending)",
            "intervals": [0, 2, 3, 5, 7, 9, 11],
            "mood": "Sophisticated, jazz-tinged, dynamic yearning",
        },
        "pentatonic_major": {
            "name": "Major Pentatonic",
            "intervals": [0, 2, 4, 7, 9],
            "mood": "Folk, joyful, pastoral, soulful, country",
        },
        "pentatonic_minor": {
            "name": "Minor Pentatonic",
            "intervals": [0, 3, 5, 7, 10],
            "mood": "Blues, rock, raw, soulful melancholy",
        },
        "blues": {
            "name": "Blues Scale",
            "intervals": [0, 3, 5, 6, 7, 10],
            "mood": "Gritty, bluesy, expressive, soulful tension",
        },
        "dorian": {
            "name": "Dorian Mode",
            "intervals": [0, 2, 3, 5, 7, 9, 10],
            "mood": "Medieval, Celtic folk, optimistic minor, cinematic",
        },
        "mixolydian": {
            "name": "Mixolydian Mode",
            "intervals": [0, 2, 4, 5, 7, 9, 10],
            "mood": "Upbeat folk, southern rock, Indian classical lilt (Khamaj)",
        },
        "phrygian": {
            "name": "Phrygian Mode",
            "intervals": [0, 1, 3, 5, 7, 8, 10],
            "mood": "Flamenco, dark, mystical, tension-filled",
        },
        "lydian": {
            "name": "Lydian Mode",
            "intervals": [0, 2, 4, 6, 7, 9, 11],
            "mood": "Dreamy, floating, celestial, cinematic wonder",
        },
        "hijaz": {
            "name": "Maqam Hijaz / Phrygian Dominant",
            "intervals": [0, 1, 4, 5, 7, 8, 10],
            "mood": "Egyptian, Arabic, Middle Eastern, exotic, passionate yearning, mystical",
        },
        "phrygian_dominant": {
            "name": "Phrygian Dominant (Hijaz)",
            "intervals": [0, 1, 4, 5, 7, 8, 10],
            "mood": "Egyptian, Arabic, Andalusian flamenco, mystical intensity",
        },
        "nahawand": {
            "name": "Maqam Nahawand",
            "intervals": [0, 2, 3, 5, 7, 8, 11],
            "mood": "Arabic romantic, melancholic, dramatic, elegant",
        },
        "bayati": {
            "name": "Maqam Bayati (Quarter-tone approximation)",
            "intervals": [0, 1, 3, 5, 7, 8, 10],
            "mood": "Deep emotional Middle Eastern longing, introspective",
        },
        "celtic": {
            "name": "Celtic Dorian / Mixolydian",
            "intervals": [0, 2, 3, 5, 7, 9, 10],
            "mood": "Irish folk, Scottish ballad, pastoral, driving reel feel",
        },
        "flamenco": {
            "name": "Flamenco Mode",
            "intervals": [0, 1, 4, 5, 7, 8, 10],
            "mood": "Passionate, fiery, intense Andalusian flamenco",
        },
        "bossa_nova": {
            "name": "Bossa Nova Scale",
            "intervals": [0, 2, 4, 5, 7, 9, 11],
            "mood": "Sophisticated, suave Brazilian jazz, intimate lounge",
        },
        "afrobeats": {
            "name": "Afrobeats Pentatonic",
            "intervals": [0, 2, 4, 7, 9],
            "mood": "Uplifting, bouncy West African groove, danceable",
        },
        "japanese_in_sen": {
            "name": "Japanese In-Sen / Sakura",
            "intervals": [0, 1, 5, 7, 10],
            "mood": "Traditional Japanese, contemplative, delicate, poetic",
        },
    }

    INDIAN_RAGAS = {
        "yaman": {
            "name": "Raga Yaman (राग यमन)",
            "thaat": "Kalyan",
            "swaras": ["Sa", "Re", "Ga", "ma'", "Pa", "Dha", "Ni"],
            "aroha": "Ni' Re Ga, ma' Dha Ni Sa'",
            "avaroha": "Sa' Ni Dha Pa, ma' Ga Re Sa",
            "pakad": "Ni' Re Ga, ma' Dha Pa, ma' Ga, Re Sa",
            "vadi": "Ga",
            "samvadi": "Ni",
            "time": "First prahar of night (evening)",
            "rasa": "Shringara (Romantic), Shanta (Peaceful), Bhakti (Devotion)",
            "genres": ["Bollywood Romantic", "Ghazal", "Sugam Sangeet", "Classical"],
            "intervals": [0, 2, 4, 6, 7, 9, 11]  # Lydian
        },
        "bhairav": {
            "name": "Raga Bhairav (राग भैरव)",
            "thaat": "Bhairav",
            "swaras": ["Sa", "re", "Ga", "Ma", "Pa", "dha", "Ni"],
            "aroha": "Sa, re Ga Ma Pa, dha Ni Sa'",
            "avaroha": "Sa' Ni dha Pa, Ma Ga re Sa",
            "pakad": "Ga Ma dha dha Pa, Ma Ga, Ma re re Sa",
            "vadi": "dha",
            "samvadi": "re",
            "time": "Morning (Dawn / Brahma Muhurta)",
            "rasa": "Gambhir (Solemn), Bhakti (Reverent), Awaking",
            "genres": ["Devotional", "Bhajan", "Classical", "Cinematic"],
            "intervals": [0, 1, 4, 5, 7, 8, 11]
        },
        "bhairavi": {
            "name": "Raga Bhairavi (राग भैरवी)",
            "thaat": "Bhairavi",
            "swaras": ["Sa", "re", "ga", "Ma", "Pa", "dha", "ni"],
            "aroha": "Sa re ga Ma Pa dha ni Sa'",
            "avaroha": "Sa' ni dha Pa Ma ga re Sa",
            "pakad": "Ma ga, Sa re Sa, dha' ni' Sa",
            "vadi": "Ma",
            "samvadi": "Sa",
            "time": "Universal (Traditionally morning or concluding concert rag)",
            "rasa": "Viraha (Separation), Karuna (Sadness/Pathos), Devotion",
            "genres": ["Ghazal", "Sugam Sangeet", "Bollywood Sad", "Semi-Classical", "Folk"],
            "intervals": [0, 1, 3, 5, 7, 8, 10]  # Phrygian
        },
        "kafi": {
            "name": "Raga Kafi (राग काफी)",
            "thaat": "Kafi",
            "swaras": ["Sa", "Re", "ga", "Ma", "Pa", "Dha", "ni"],
            "aroha": "Sa Re ga Ma Pa Dha ni Sa'",
            "avaroha": "Sa' ni Dha Pa Ma ga Re Sa",
            "pakad": "Sa Re Re ga Ma Ma Pa",
            "vadi": "Pa",
            "samvadi": "Sa",
            "time": "Late night or anytime during Spring/Holi",
            "rasa": "Playful, romantic longing, festive folk",
            "genres": ["Folk", "Lok Dohori", "Tappa", "Semi-Classical", "Indie"],
            "intervals": [0, 2, 3, 5, 7, 9, 10]  # Dorian
        },
        "bilawal": {
            "name": "Raga Bilawal (राग बिलावल)",
            "thaat": "Bilawal",
            "swaras": ["Sa", "Re", "Ga", "Ma", "Pa", "Dha", "Ni"],
            "aroha": "Sa Re Ga Ma Pa Dha Ni Sa'",
            "avaroha": "Sa' Ni Dha Pa Ma Ga Re Sa",
            "pakad": "Ga Re Ga Pa, Dha ni Dha Pa",
            "vadi": "Dha",
            "samvadi": "Ga",
            "time": "Morning (9am - 12pm)",
            "rasa": "Harsha (Joyful), Shanta (Serene), Optimistic",
            "genres": ["Pop", "Celebration", "Classical", "Adhunik Nepali"],
            "intervals": [0, 2, 4, 5, 7, 9, 11]  # Major
        },
        "khamaj": {
            "name": "Raga Khamaj (राग खमाज)",
            "thaat": "Khamaj",
            "swaras": ["Sa", "Re", "Ga", "Ma", "Pa", "Dha", "Ni", "ni"],
            "aroha": "Sa Ga Ma Pa Dha Ni Sa'",
            "avaroha": "Sa' ni Dha Pa Ma Ga Re Sa",
            "pakad": "Dha ni Dha Pa Ma Ga, Ma Ga",
            "vadi": "Ga",
            "samvadi": "Ni",
            "time": "Late night (Midnight)",
            "rasa": "Sensual, Shringara, Flirtatious longing",
            "genres": ["Thumri", "Ghazal", "Romantic Bollywood", "Sugam Sangeet"],
            "intervals": [0, 2, 4, 5, 7, 9, 10]  # Mixolydian in descent
        },
        "shivaranjani": {
            "name": "Raga Shivaranjani (राग शिवरंजनी)",
            "thaat": "Kafi (Audav)",
            "swaras": ["Sa", "Re", "ga", "Pa", "Dha"],
            "aroha": "Sa Re ga Pa Dha Sa'",
            "avaroha": "Sa' Dha Pa ga Re Sa",
            "pakad": "Re ga Pa, ga Re Sa, Dha' Sa",
            "vadi": "Pa",
            "samvadi": "Sa",
            "time": "Midnight",
            "rasa": "Deep sorrow, nostalgic heartbreak, tragic beauty",
            "genres": ["Bollywood Sad", "Nepali Adhunik", "Sugam Sangeet", "Ghazal"],
            "intervals": [0, 2, 3, 7, 9]  # Minor pentatonic variation
        },
        "darbari": {
            "name": "Raga Darbari Kanhada (राग दरबारी कान्हड़ा)",
            "thaat": "Asavari",
            "swaras": ["Sa", "Re", "ga", "Ma", "Pa", "dha", "ni"],
            "aroha": "Sa Re ga, Ma Pa, dha ni Sa'",
            "avaroha": "Sa' d n P, M P g, M R S",
            "pakad": "g M R S, d' n' P' M' P' S",
            "vadi": "Re",
            "samvadi": "Pa",
            "time": "Deep night (Midnight - 3am)",
            "rasa": "Majestic grief, royal solemnity, philosophical depth",
            "genres": ["Classical", "Epic Cinematic", "Sufi", "Ghazal"],
            "intervals": [0, 2, 3, 5, 7, 8, 10]
        }
    }

    NEPALI_FOLK_MODES = {
        "tamang_selo": {
            "name": "Tamang Selo Melodic Mode",
            "notes_sargam": "Sa Re Ga Pa Dha (Pentatonic Major) with syncopated Damphu rhythm",
            "intervals": [0, 2, 4, 7, 9],
            "characteristic_feel": "Buoyant, celebratory mountain rhythm with stepwise melodic descents.",
            "taal": "Keharwa (8 beats / 4/4 syncopated)"
        },
        "jhyaure": {
            "name": "Jhyaure / Asare Geet Mode",
            "notes_sargam": "Sa ga Ma Pa ni (Minor / Kafi pentatonic color)",
            "intervals": [0, 3, 5, 7, 10],
            "characteristic_feel": "Rainy season, pastoral longing, harvesting lilt with 6/8 swing.",
            "taal": "Khemta / Dadra (6 beats / 6/8)"
        },
        "gandharva_sarangi": {
            "name": "Gandharva Sarangi Ballad Tuning",
            "notes_sargam": "Sa Re Ma Pa Dha Sa' (Kalyan / Bilawal folk variant)",
            "intervals": [0, 2, 5, 7, 9],
            "characteristic_feel": "Oral historical storytelling, traveling minstrel ballads with emotional slides (Meend).",
            "taal": "Keharwa (4/4)"
        }
    }

    VOCAL_RANGES = {
        "bass": {"low": "E2", "high": "E4", "mid": "A3", "label": "Bass (Low Male)"},
        "baritone": {"low": "A2", "high": "F4", "mid": "C4", "label": "Baritone (Standard Male)"},
        "tenor": {"low": "C3", "high": "A4", "mid": "E4", "label": "Tenor (High Male)"},
        "contralto": {"low": "F3", "high": "D5", "mid": "G4", "label": "Contralto (Low Female)"},
        "mezzo_soprano": {"low": "A3", "high": "F#5", "mid": "B4", "label": "Mezzo-Soprano (Standard Female)"},
        "soprano": {"low": "C4", "high": "A5", "mid": "D5", "label": "Soprano (High Female)"}
    }

    def get_scale_notes(self, root_key: str, scale_type: str = "major") -> List[str]:
        """Generate Western pitch classes for a given root note and scale type."""
        root = MusicTheory.normalize_pitch(root_key)
        root_idx = MusicTheory.PITCH_CLASSES.index(root) if root in MusicTheory.PITCH_CLASSES else 0
        scale_data = self.WESTERN_SCALES.get(scale_type, self.WESTERN_SCALES["major"])
        intervals = scale_data["intervals"]
        return [MusicTheory.PITCH_CLASSES[(root_idx + iv) % 12] for iv in intervals]

    def recommend_scale_and_key(
        self,
        emotion: str = "romantic",
        singer_voice_type: str = "baritone",
        preferred_tradition: str = "hybrid",
        style: str = ""
    ) -> Dict[str, Any]:
        """
        Recommend optimal musical key, scale, and Indian raga tailored
        specifically to the singer's actual vocal range comfort zone and musical style.
        """
        voice = self.VOCAL_RANGES.get(singer_voice_type.lower(), self.VOCAL_RANGES["baritone"])

        # Determine emotional & stylistic scale & raga
        em = emotion.lower()
        st = f"{emotion} {style}".lower()

        if any(w in st for w in ["egypt", "arab", "maqam", "hijaz"]):
            western_scale = "hijaz"
            raga_key = "bhairav"
            ideal_male_key = "D Hijaz"
            ideal_female_key = "G Hijaz"
        elif any(w in st for w in ["celt", "irish", "scottish"]):
            western_scale = "celtic"
            raga_key = "kafi"
            ideal_male_key = "D Dorian"
            ideal_female_key = "G Dorian"
        elif any(w in st for w in ["flamenc", "spanish", "andalusian"]):
            western_scale = "flamenco"
            raga_key = "bhairavi"
            ideal_male_key = "E Phrygian"
            ideal_female_key = "A Phrygian"
        elif any(w in st for w in ["bossa", "brazilian", "samba"]):
            western_scale = "bossa_nova"
            raga_key = "yaman"
            ideal_male_key = "D Major"
            ideal_female_key = "G Major"
        elif any(w in st for w in ["afro", "amapiano"]):
            western_scale = "afrobeats"
            raga_key = "bilawal"
            ideal_male_key = "F# Major"
            ideal_female_key = "B Major"
        elif any(w in st for w in ["japan", "enka"]):
            western_scale = "japanese_in_sen"
            raga_key = "bhairav"
            ideal_male_key = "D Minor"
            ideal_female_key = "G Minor"
        elif any(w in em for w in ["sad", "heartbreak", "separation", "lonely", "विरह", "दर्द"]):
            western_scale = "natural_minor"
            raga_key = "shivaranjani"
            ideal_male_key = "D Minor"
            ideal_female_key = "G Minor"
        elif any(w in em for w in ["devotion", "spiritual", "peace", "prayer", "भक्ति"]):
            western_scale = "major"
            raga_key = "bhairav"
            ideal_male_key = "C Major"
            ideal_female_key = "F Major"
        elif any(w in em for w in ["folk", "mountain", "country", "लोक"]):
            western_scale = "pentatonic_major"
            raga_key = "kafi"
            ideal_male_key = "E Major"
            ideal_female_key = "A Major"
        elif any(w in em for w in ["ghazal", "sufi", "sensual", "nocturnal"]):
            western_scale = "dorian"
            raga_key = "khamaj"
            ideal_male_key = "C# Minor"
            ideal_female_key = "F# Minor"
        else:
            # Romantic / Uplifting
            western_scale = "major"
            raga_key = "yaman"
            ideal_male_key = "C Major"
            ideal_female_key = "F# Major"

        # Singer-tailored key selection
        is_female = singer_voice_type.lower() in ("soprano", "mezzo_soprano", "contralto", "female")
        selected_key = ideal_female_key if is_female else ideal_male_key
        root_pitch = selected_key.split()[0]

        raga_info = self.INDIAN_RAGAS[raga_key]
        western_info = self.WESTERN_SCALES[western_scale]

        notes = self.get_scale_notes(root_pitch, western_scale)

        return {
            "recommended_key": selected_key,
            "root_pitch": root_pitch,
            "singer_voice_type": voice["label"],
            "comfortable_vocal_range": f"{voice['low']} to {voice['high']}",
            "western_scale": {
                "name": western_info["name"],
                "notes": notes,
                "mood": western_info["mood"]
            },
            "indian_raga": {
                "name": raga_info["name"],
                "thaat": raga_info["thaat"],
                "aroha": raga_info["aroha"],
                "avaroha": raga_info["avaroha"],
                "pakad": raga_info["pakad"],
                "vadi": raga_info["vadi"],
                "samvadi": raga_info["samvadi"],
                "time_of_day": raga_info["time"],
                "rasa": raga_info["rasa"]
            },
            "alternative_keys_for_singers": {
                "lower_range_singer": f"{MusicTheory.PITCH_CLASSES[(MusicTheory.PITCH_CLASSES.index(MusicTheory.normalize_pitch(root_pitch)) - 2) % 12]} {selected_key.split()[1]}",
                "higher_range_singer": f"{MusicTheory.PITCH_CLASSES[(MusicTheory.PITCH_CLASSES.index(MusicTheory.normalize_pitch(root_pitch)) + 2) % 12]} {selected_key.split()[1]}"
            },
            "vocal_comfort_note": (
                f"For a {voice['label']}, singing in {selected_key} places the verse around comfortable {voice['mid']} "
                f"and leaves plenty of headroom for anthemic chorus peaks below {voice['high']}."
            )
        }
