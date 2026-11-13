"""Data Models for Universal AI Songwriter (UAS).

Built using pure Python dataclasses for zero-dependency portability across
local terminals, Antigravity skills, MCP servers, and cloud runtimes.
"""

from dataclasses import dataclass, field, asdict
from typing import List, Dict, Optional, Any
from uas.core.enums import (
    LanguageMode,
    Genre,
    SongSectionType,
    VocalArrangementType,
    VocalCue,
    ImprovementType,
)


@dataclass
class LyricLine:
    """Represents a single line of song lyrics with prosodic metadata."""
    text: str
    language: str = "nepali"
    vocal_cue: VocalCue = VocalCue.LEAD
    syllable_count: int = 0
    matra_count: Optional[int] = None
    rhyme_tag: Optional[str] = None
    chhanda_meter: Optional[str] = None
    pronunciation_notes: Optional[str] = None

    def to_dict(self) -> Dict[str, Any]:
        d = asdict(self)
        d["vocal_cue"] = self.vocal_cue.value if isinstance(self.vocal_cue, VocalCue) else self.vocal_cue
        return d


@dataclass
class SongSection:
    """A distinct structural section of a song (Mukhada, Antara, Chorus, Verse, Bridge)."""
    section_type: SongSectionType
    custom_title: Optional[str] = None
    vocal_assignment: VocalCue = VocalCue.LEAD
    language: Optional[str] = None
    lines: List[LyricLine] = field(default_factory=list)
    performance_notes: Optional[str] = None
    production_tags: List[str] = field(default_factory=list)

    @property
    def display_title(self) -> str:
        if self.custom_title:
            return self.custom_title
        section_names = {
            SongSectionType.INTRO: "Intro (भूमिका)",
            SongSectionType.VERSE_1: "Verse 1 (पहिलो अंतरा / Verse)",
            SongSectionType.PRE_CHORUS: "Pre-Chorus (उठान / Pre-Chorus)",
            SongSectionType.CHORUS: "Chorus / मुखडा (Mukhada / स्थायी)",
            SongSectionType.VERSE_2: "Verse 2 (दोस्रो अंतरा / Verse)",
            SongSectionType.VERSE_3: "Verse 3 (तेस्रो अंतरा / Verse)",
            SongSectionType.BRIDGE: "Bridge (सङ्गम / Bridge)",
            SongSectionType.POST_CHORUS: "Post-Chorus (अनु-मुखडा)",
            SongSectionType.HOOK: "Hook (हुक / मुख्य आकर्षण)",
            SongSectionType.OUTRO: "Outro (समापन / Outro)",
            SongSectionType.INSTRUMENTAL_DROP: "Instrumental Break (धुन)",
            SongSectionType.CUSTOM: "Section",
        }
        return section_names.get(self.section_type, self.section_type.value)

    def get_raw_text(self) -> str:
        return "\n".join(line.text for line in self.lines)

    def to_dict(self) -> Dict[str, Any]:
        return {
            "section_type": self.section_type.value if isinstance(self.section_type, SongSectionType) else self.section_type,
            "custom_title": self.custom_title,
            "display_title": self.display_title,
            "vocal_assignment": self.vocal_assignment.value if isinstance(self.vocal_assignment, VocalCue) else self.vocal_assignment,
            "language": self.language,
            "lines": [line.to_dict() for line in self.lines],
            "performance_notes": self.performance_notes,
            "production_tags": self.production_tags,
        }


@dataclass
class SyllableAnalysisResult:
    """Prosodic analysis of line syllables and matras."""
    line_details: List[Dict[str, Any]] = field(default_factory=list)
    average_syllables: float = 0.0
    syllable_variance: float = 0.0
    rhythm_stability_score: float = 100.0
    meter_type: str = "Free / Adaptive Musical Meter"
    warnings: List[str] = field(default_factory=list)
    suggestions: List[str] = field(default_factory=list)

    def to_dict(self) -> Dict[str, Any]:
        return asdict(self)


@dataclass
class RhymeAnalysisResult:
    """Rhyming intelligence breakdown."""
    detected_scheme: str = "Free Form"
    rhyme_pairs: List[Dict[str, Any]] = field(default_factory=list)
    internal_rhymes: List[Dict[str, Any]] = field(default_factory=list)
    slant_rhymes: List[Dict[str, Any]] = field(default_factory=list)
    tukbandi_qafiya_quality: float = 85.0
    critique: str = ""
    suggestions: List[str] = field(default_factory=list)

    def to_dict(self) -> Dict[str, Any]:
        return asdict(self)


@dataclass
class PronunciationIssue:
    """Identified singing/pronunciation obstacle."""
    line_number: int
    phrase: str
    issue_type: str
    recommended_alternative: str
    explanation: str

    def to_dict(self) -> Dict[str, Any]:
        return asdict(self)


@dataclass
class PronunciationReport:
    """Singability and vocal articulation evaluation."""
    singability_index: float = 95.0
    issues: List[PronunciationIssue] = field(default_factory=list)
    vocal_delivery_notes: str = ""

    def to_dict(self) -> Dict[str, Any]:
        return {
            "singability_index": self.singability_index,
            "issues": [issue.to_dict() for issue in self.issues],
            "vocal_delivery_notes": self.vocal_delivery_notes,
        }


@dataclass
class QualityBreakdown:
    """12-dimension scoring breakdown (max 100 points)."""
    emotional_impact: float = 8.5          # max 10
    literary_quality: float = 9.0          # max 10
    originality_imagery: float = 8.5       # max 10
    natural_language_flow: float = 9.0     # max 10
    grammar_and_idioms: float = 4.5        # max 5
    pronunciation_singability: float = 9.0  # max 10
    rhythm_consistency: float = 8.5        # max 10
    syllable_balance: float = 8.5          # max 10
    rhyme_quality: float = 9.0             # max 10
    hook_memorability: float = 4.5         # max 5
    storytelling_progression: float = 4.5  # max 5
    production_readiness: float = 5.0      # max 5

    @property
    def total(self) -> float:
        return round(
            self.emotional_impact
            + self.literary_quality
            + self.originality_imagery
            + self.natural_language_flow
            + self.grammar_and_idioms
            + self.pronunciation_singability
            + self.rhythm_consistency
            + self.syllable_balance
            + self.rhyme_quality
            + self.hook_memorability
            + self.storytelling_progression
            + self.production_readiness,
            1,
        )

    def to_dict(self) -> Dict[str, float]:
        d = asdict(self)
        d["total"] = self.total
        return d


@dataclass
class SongQualityScore:
    """100-point transparent Quality Evaluation Result."""
    overall_score: float
    grade: str
    breakdown: QualityBreakdown
    strengths: List[str] = field(default_factory=list)
    areas_for_improvement: List[str] = field(default_factory=list)
    actionable_recommendations: List[str] = field(default_factory=list)

    def to_dict(self) -> Dict[str, Any]:
        return {
            "overall_score": self.overall_score,
            "grade": self.grade,
            "breakdown": self.breakdown.to_dict(),
            "strengths": self.strengths,
            "areas_for_improvement": self.areas_for_improvement,
            "actionable_recommendations": self.actionable_recommendations,
        }


@dataclass
class MukhadaVariation:
    """One of several professionally differentiated Mukhada (Chorus) options."""
    variation_id: int
    title: str
    archetype: str  # e.g., "Hook-First Pop", "Sugam Sangeet / Classical Soul", "Ghazal / Shayarana", "Acoustic Minimalist"
    lines: List[str]
    syllable_counts: List[int]
    matra_counts: List[int]
    rhyme_scheme: str
    emotional_resonance: str
    singability_score: float
    vocal_tip: str

    def to_dict(self) -> Dict[str, Any]:
        return asdict(self)


@dataclass
class LyricImprovementResult:
    """Output from Lyric Improvement Studio."""
    original_lyrics: str
    improved_lyrics: str
    types_applied: List[ImprovementType]
    explanations: List[str]
    preserved_poetic_essence: str
    alternative_options: List[str] = field(default_factory=list)
    syllable_comparison: Dict[str, Any] = field(default_factory=dict)

    def to_dict(self) -> Dict[str, Any]:
        return {
            "original_lyrics": self.original_lyrics,
            "improved_lyrics": self.improved_lyrics,
            "types_applied": [t.value if isinstance(t, ImprovementType) else t for t in self.types_applied],
            "explanations": self.explanations,
            "preserved_poetic_essence": self.preserved_poetic_essence,
            "alternative_options": self.alternative_options,
            "syllable_comparison": self.syllable_comparison,
        }


@dataclass
class TranslationResult:
    """Musical and Poetic translation between Nepali, Hindi, English."""
    source_language: str
    target_language: str
    original_text: str
    poetic_translation: str
    literal_translation: str
    musical_adaptations: List[str]
    rhythm_preservation_score: float

    def to_dict(self) -> Dict[str, Any]:
        return asdict(self)


@dataclass
class ProductionExport:
    """Production-ready song exports for studios, Suno, and Udio."""
    title: str
    language_mode: str
    genres: List[str]
    mood: str
    tempo_bpm: Optional[int]
    key_signature: str
    time_signature: str
    vocal_arrangement: str
    clean_lyrics: str
    suno_udio_prompt: str
    suno_udio_lyrics: str
    producer_cheat_sheet: str

    def to_dict(self) -> Dict[str, Any]:
        return asdict(self)


@dataclass
class Song:
    """Complete Song Entity in Universal AI Songwriter."""
    title: str
    language_mode: LanguageMode
    genres: List[Genre] = field(default_factory=lambda: [Genre.ROMANTIC])
    mood: str = "Intimate & Melodic"
    concept: str = ""
    central_theme: str = ""
    storytelling_perspective: str = "First Person (म / मैं / I)"
    intended_audience: str = "Contemporary Music Listeners"
    vocal_arrangement: VocalArrangementType = VocalArrangementType.MALE_SOLO
    suggested_tempo_bpm: Optional[int] = 90
    suggested_key: str = "C Major / A Minor"
    time_signature: str = "4/4 (Keharwa / Pop Standard)"
    sections: List[SongSection] = field(default_factory=list)
    metadata: Dict[str, Any] = field(default_factory=dict)

    def add_section(self, section: SongSection) -> None:
        self.sections.append(section)

    def get_full_lyrics_text(self) -> str:
        blocks = []
        for sec in self.sections:
            lines_str = "\n".join(line.text for line in sec.lines)
            blocks.append(f"[{sec.display_title}]\n{lines_str}")
        return "\n\n".join(blocks)

    def get_clean_lyrics(self) -> str:
        """Lyrics without technical explanations, ready for performer or copy-paste."""
        blocks = []
        for sec in self.sections:
            header = f"[{sec.display_title}]"
            lines_str = "\n".join(line.text for line in sec.lines)
            blocks.append(f"{header}\n{lines_str}")
        return "\n\n".join(blocks)

    def to_dict(self) -> Dict[str, Any]:
        return {
            "title": self.title,
            "language_mode": self.language_mode.value if isinstance(self.language_mode, LanguageMode) else self.language_mode,
            "genres": [g.value if isinstance(g, Genre) else g for g in self.genres],
            "mood": self.mood,
            "concept": self.concept,
            "central_theme": self.central_theme,
            "storytelling_perspective": self.storytelling_perspective,
            "intended_audience": self.intended_audience,
            "vocal_arrangement": self.vocal_arrangement.value if isinstance(self.vocal_arrangement, VocalArrangementType) else self.vocal_arrangement,
            "suggested_tempo_bpm": self.suggested_tempo_bpm,
            "suggested_key": self.suggested_key,
            "time_signature": self.time_signature,
            "sections": [sec.to_dict() for sec in self.sections],
            "metadata": self.metadata,
        }
