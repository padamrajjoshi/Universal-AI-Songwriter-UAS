"""Universal AI Songwriter (UAS) v2.4 - Professional Language, Musical, Creative & Real-World Validation Edition.

Supports pure Nepali, Hindi, English, and complex bilingual/trilingual songwriting,
syllable & matra prosody analysis with schwa deletion, rhyming intelligence,
multisyllabic rap flow engineering, vocal arrangements across 6 personas,
complete music composition (scales, ragas, chords, taals, word-level melody),
vocal performance technique (registers, resonance, breathing, ornaments, safety),
universal music notation (Bhatkhande, Paluskar, Modern Sargam, Western Staff, MusicXML),
and real-world validation frameworks (Native Speaker, Real Beat, Human Creativity, Unified Dashboard).
"""

__version__ = "2.4.0"
__author__ = "Universal AI Songwriter Team"

from uas.core.enums import (
    LanguageMode,
    Genre,
    SongSectionType,
    VocalArrangementType,
    CreativeMode,
    ImprovementType,
    UserExperienceMode,
)
from uas.core.models import (
    LyricLine,
    SongSection,
    Song,
    SyllableAnalysisResult,
    RhymeAnalysisResult,
    PronunciationIssue,
    PronunciationReport,
    QualityBreakdown,
    SongQualityScore,
    MukhadaVariation,
    LyricImprovementResult,
    TranslationResult,
    ProductionExport,
)

__all__ = [
    "LanguageMode",
    "Genre",
    "SongSectionType",
    "VocalArrangementType",
    "CreativeMode",
    "ImprovementType",
    "UserExperienceMode",
    "LyricLine",
    "SongSection",
    "Song",
    "SyllableAnalysisResult",
    "RhymeAnalysisResult",
    "PronunciationIssue",
    "PronunciationReport",
    "QualityBreakdown",
    "SongQualityScore",
    "MukhadaVariation",
    "LyricImprovementResult",
    "TranslationResult",
    "ProductionExport",
]
