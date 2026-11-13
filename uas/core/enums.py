"""Core Enums for Universal AI Songwriter (UAS)."""

from enum import Enum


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
