"""Core Enums for Universal AI Songwriter (UAS)."""

from enum import Enum
from typing import Any


class LanguageMode(str, Enum):
    """Supported Language Modes."""
    NEPALI = "nepali"
    HINDI = "hindi"
    ENGLISH = "english"
    NEPALI_ENGLISH = "nepali_english"
    HINDI_ENGLISH = "hindi_english"
    NEPALI_HINDI = "nepali_hindi"
    TRILINGUAL = "nepali_hindi_english"

    @property
    def display_name(self) -> str:
        names = {
            self.NEPALI: "Nepali (नेपाली)",
            self.HINDI: "Hindi (हिन्दी)",
            self.ENGLISH: "English",
            self.NEPALI_ENGLISH: "Nepali + English Bilingual",
            self.HINDI_ENGLISH: "Hindi + English Bilingual",
            self.NEPALI_HINDI: "Nepali + Hindi Bilingual",
            self.TRILINGUAL: "Nepali + Hindi + English Trilingual",
        }
        return names.get(self, self.value)


class Genre(str, Enum):
    """Supported Music and Lyric Genres."""
    ROMANTIC = "romantic"
    SAD = "sad"
    HEARTBREAK = "heartbreak"
    LOVE = "love"
    SEPARATION = "separation"
    EMOTIONAL = "emotional"
    INSPIRATIONAL = "inspirational"
    MOTIVATIONAL = "motivational"
    DEVOTIONAL = "devotional"
    SPIRITUAL = "spiritual"
    FOLK = "folk"
    POP = "pop"
    ROCK = "rock"
    INDIE = "indie"
    ACOUSTIC = "acoustic"
    CLASSICAL = "classical"
    GHAZAL = "ghazal"
    CINEMATIC = "cinematic"
    DANCE = "dance"
    RAP = "rap"
    HIP_HOP = "hip_hop"
    EXPERIMENTAL = "experimental"

    @classmethod
    def from_string(cls, raw: Any) -> "Genre":
        """Safely parse or map any genre string or custom fusion to a compatible Genre enum."""
        if not raw:
            return cls.ROMANTIC
        if isinstance(raw, cls):
            return raw

        import re
        normalized = str(raw).strip().lower().replace("&", "_and_").replace("-", "_").replace(" ", "_")
        cleaned = re.sub(r"_+", "_", normalized).strip("_")

        # Direct enum value match
        for member in cls:
            if member.value == cleaned:
                return member

        # Comprehensive mapping for popular, modern, and South Asian custom genres
        mapping = {
            "hiphop": cls.HIP_HOP,
            "hip_hop": cls.HIP_HOP,
            "boom_bap": cls.HIP_HOP,
            "trap": cls.HIP_HOP,
            "drill": cls.HIP_HOP,
            "r_and_b": cls.POP,
            "randb": cls.POP,
            "rnb": cls.POP,
            "soul": cls.ROMANTIC,
            "blues": cls.ACOUSTIC,
            "country": cls.FOLK,
            "folk_fusion": cls.FOLK,
            "lok_pop": cls.FOLK,
            "lok_pop_fusion": cls.FOLK,
            "lok_dohori": cls.FOLK,
            "jhyaure": cls.FOLK,
            "deuda": cls.FOLK,
            "tamang_selo": cls.FOLK,
            "lo_fi": cls.INDIE,
            "lofi": cls.INDIE,
            "jazz": cls.INDIE,
            "synthwave": cls.DANCE,
            "edm": cls.DANCE,
            "electronic": cls.DANCE,
            "afrobeats": cls.DANCE,
            "reggae": cls.FOLK,
            "metal": cls.ROCK,
            "heavy_metal": cls.ROCK,
            "sufi": cls.DEVOTIONAL,
            "sufi_rock": cls.ROCK,
            "qawwali": cls.CLASSICAL,
            "thumri": cls.CLASSICAL,
            "bhajan": cls.DEVOTIONAL,
            "ballad": cls.ROMANTIC,
        }
        if cleaned in mapping:
            return mapping[cleaned]

        # Substring heuristics
        if "folk" in cleaned or "lok" in cleaned:
            return cls.FOLK
        if "pop" in cleaned:
            return cls.POP
        if "rock" in cleaned or "metal" in cleaned:
            return cls.ROCK
        if "rap" in cleaned or "hop" in cleaned:
            return cls.HIP_HOP
        if "classic" in cleaned or "raga" in cleaned:
            return cls.CLASSICAL
        if "dance" in cleaned or "club" in cleaned or "beat" in cleaned:
            return cls.DANCE
        if "sad" in cleaned or "sorrow" in cleaned:
            return cls.SAD
        if "love" in cleaned or "romance" in cleaned:
            return cls.ROMANTIC
        if "acoustic" in cleaned:
            return cls.ACOUSTIC
        if "indie" in cleaned:
            return cls.INDIE

        # Safe fallback without raising ValueError
        return cls.EXPERIMENTAL


class SongSectionType(str, Enum):
    """Structural Song Sections."""
    INTRO = "intro"
    VERSE_1 = "verse_1"
    PRE_CHORUS = "pre_chorus"
    CHORUS = "chorus"          # मुखडा (Mukhada) / Refrain / Pallavi
    VERSE_2 = "verse_2"        # अंतरा (Antara) 1
    VERSE_3 = "verse_3"        # अंतरा (Antara) 2
    BRIDGE = "bridge"
    POST_CHORUS = "post_chorus"
    HOOK = "hook"
    OUTRO = "outro"
    INSTRUMENTAL_DROP = "instrumental_drop"
    CUSTOM = "custom"


class VocalArrangementType(str, Enum):
    """Vocal Arrangement Formats."""
    MALE_SOLO = "male_solo"
    FEMALE_SOLO = "female_solo"
    DUET_ALTERNATING = "duet_alternating"
    DUET_HARMONIZED = "duet_harmonized"
    DUET_CALL_RESPONSE = "duet_call_response"
    GROUP_CHORUS = "group_chorus"
    SOLO_WITH_BACKING = "solo_with_backing"


class VocalCue(str, Enum):
    """Section / Line Vocal Designation."""
    MALE = "Male"
    FEMALE = "Female"
    BOTH = "Both / Harmonies"
    CHORUS = "Choir / Backing"
    LEAD = "Lead Vocal"


class CreativeMode(str, Enum):
    """The 16 Creative Songwriting Modes."""
    COMPLETE_SONG = "complete_song"
    MUKHADA_STUDIO = "mukhada_studio"
    IDEA_TO_LYRICS = "idea_to_lyrics"
    IMPROVE_LYRICS = "improve_lyrics"
    POETIC_TRANSLATION = "poetic_translation"
    BILINGUAL_SONG = "bilingual_song"
    MULTILINGUAL_SONG = "multilingual_song"
    POEM_TO_SONG = "poem_to_song"
    HOOK_GENERATOR = "hook_generator"
    DUET_CREATOR = "duet_creator"
    LYRIC_ANALYZER = "lyric_analyzer"
    SYLLABLE_RHYTHM_MATCHER = "syllable_rhythm_matcher"
    RHYME_FINDER = "rhyme_finder"
    PRODUCTION_READY_EXPORTER = "production_ready_exporter"
    GENRE_REWRITE = "genre_rewrite"
    ALTERNATIVE_VERSIONS = "alternative_versions"


class ImprovementType(str, Enum):
    """Specific paths in the Lyric Improvement Studio."""
    GRAMMAR_CORRECTION = "grammar_correction"
    VOCABULARY_IMPROVEMENT = "vocabulary_improvement"
    POETIC_ENHANCEMENT = "poetic_enhancement"
    EMOTIONAL_ENHANCEMENT = "emotional_enhancement"
    RHYMING_IMPROVEMENT = "rhyming_improvement"
    RHYTHM_CORRECTION = "rhythm_correction"
    SYLLABLE_MATCHING = "syllable_matching"
    PRONUNCIATION_IMPROVEMENT = "pronunciation_improvement"
    PROFESSIONAL_REFINEMENT = "professional_refinement"
    COMPLETE_RESTRUCTURING = "complete_restructuring"


class UserExperienceMode(str, Enum):
    """User Interaction Levels."""
    SIMPLE = "simple"                     # Minimal questions, instant creative generation
    PROFESSIONAL = "professional"         # Guided workflow, structure & mukhada selection
    ADVANCED = "advanced"                 # Full prosodic, matra, vocal & production controls
