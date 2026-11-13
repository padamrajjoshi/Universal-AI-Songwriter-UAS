"""Unified Music Notation and Symbol Models for Universal AI Songwriter v2.1.

Defines core data structures for Indian Classical (Bhatkhande, Paluskar, Modern, Roman),
Western Staff Notation, Vocal Performance Symbols, Measures, and Complete Scores.
"""

from dataclasses import dataclass, field
from enum import Enum
from typing import List, Dict, Any, Optional, Tuple


class NotationSystem(str, Enum):
    BHATKHANDE = "bhatkhande"
    PALUSKAR = "paluskar"
    MODERN_SARGAM = "modern_sargam"
    ROMAN_SARGAM = "roman_sargam"
    WESTERN = "western"
    VOCAL_PERFORMANCE = "vocal_performance"


class Octave(int, Enum):
    ATI_MANDRA = -2    # Double lower octave
    MANDRA = -1        # Lower octave (Kharaj)
    MADHYA = 0         # Middle octave
    TAAR = 1           # Upper octave
    ATI_TAAR = 2       # Double upper octave


class SargamSwara(str, Enum):
    SA = "Sa"
    RE_KOMAL = "re"
    RE_SHUDDHA = "Re"
    GA_KOMAL = "ga"
    GA_SHUDDHA = "Ga"
    MA_SHUDDHA = "Ma"
    MA_TIVRA = "ma'"
    PA = "Pa"
    DHA_KOMAL = "dha"
    DHA_SHUDDHA = "Dha"
    NI_KOMAL = "ni"
    NI_SHUDDHA = "Ni"


class ClefType(str, Enum):
    TREBLE = "treble"
    BASS = "bass"
    ALTO = "alto"
    TENOR = "tenor"


class AccidentalType(str, Enum):
    NATURAL = "natural"
    SHARP = "sharp"
    FLAT = "flat"
    DOUBLE_SHARP = "double_sharp"
    DOUBLE_FLAT = "double_flat"


class DurationType(str, Enum):
    WHOLE = "whole"                   # 4.0 beats
    HALF = "half"                     # 2.0 beats
    QUARTER = "quarter"               # 1.0 beat
    EIGHTH = "eighth"                 # 0.5 beat
    SIXTEENTH = "sixteenth"           # 0.25 beat
    THIRTY_SECOND = "thirty_second"   # 0.125 beat
    DOTTED_HALF = "dotted_half"       # 3.0 beats
    DOTTED_QUARTER = "dotted_quarter" # 1.5 beats
    DOTTED_EIGHTH = "dotted_eighth"   # 0.75 beat
    TRIPLET_QUARTER = "triplet_quarter" # 2/3 beat
    TRIPLET_EIGHTH = "triplet_eighth"   # 1/3 beat
    CUSTOM = "custom"


class DynamicMarking(str, Enum):
    PPP = "ppp"
    PP = "pp"
    P = "p"
    MP = "mp"
    MF = "mf"
    F = "f"
    FF = "ff"
    FFF = "fff"
    CRESCENDO = "<"
    DIMINUENDO = ">"


class Articulation(str, Enum):
    STACCATO = "staccato"
    TENUTO = "tenuto"
    ACCENT = "accent"
    MARCATO = "marcato"
    FERMATA = "fermata"


class Ornament(str, Enum):
    MEEND = "meend"
    KAN = "kan"
    MURKI = "murki"
    KHATKA = "khatka"
    GAMAK = "gamak"
    ANDOLAN = "andolan"
    VIBRATO = "vibrato"
    TRILL = "trill"
    MORDENT = "mordent"
    TURN = "turn"
    ARPEGGIATION = "arpeggiation"
    SCOOP = "scoop"
    FALL_OFF = "fall_off"


class VocalTechnique(str, Enum):
    CHEST = "chest"
    MIX = "mix"
    HEAD = "head"
    FALSETTO = "falsetto"
    BELT = "belt"
    WHISPER = "whisper"
    MELISMA = "melisma"
    RIFF = "riff"
    AD_LIB = "ad_lib"
    HARMONY = "harmony"
    UNISON = "unison"


class BreathMark(str, Enum):
    NONE = "none"
    BREATH = "breath"
    QUICK_BREATH = "quick_breath"
    LONG_BREATH = "long_breath"
    BREATH_BEFORE_CLIMAX = "breath_before_climax"
    PAUSE = "pause"


@dataclass
class NotationNote:
    """Unified representation of a musical note, rest, or lyric event."""
    pitch_western: str = "C4"                 # e.g. "C4", "G#3", "Eb5"
    pitch_sargam: str = "Sa"                  # e.g. "Sa", "re", "ma'", "Pa"
    midi_number: int = 60                     # Middle C = 60
    octave: Octave = Octave.MADHYA
    beats: float = 1.0                        # Beat duration in quarter notes
    is_rest: bool = False
    lyric_word: Optional[str] = None          # Associated sung word or syllable
    lyric_extension: Optional[str] = None     # Vowel elongation (e.g. "मा— या")
    vocal_techniques: List[VocalTechnique] = field(default_factory=list)
    breath: BreathMark = BreathMark.NONE
    ornaments: List[Ornament] = field(default_factory=list)
    ornament_details: Dict[str, Any] = field(default_factory=dict)
    slurred: bool = False
    tied_to_next: bool = False
    dynamic: Optional[DynamicMarking] = None
    articulation: Optional[Articulation] = None
    kan_note: Optional[str] = None            # Associated grace/touch note (Kan swara)
    custom_tags: List[str] = field(default_factory=list)

    @property
    def duration_type(self) -> DurationType:
        """Derive standard duration type from beat value."""
        b = round(self.beats, 3)
        if b == 4.0:
            return DurationType.WHOLE
        elif b == 3.0:
            return DurationType.DOTTED_HALF
        elif b == 2.0:
            return DurationType.HALF
        elif b == 1.5:
            return DurationType.DOTTED_QUARTER
        elif b == 1.0:
            return DurationType.QUARTER
        elif b == 0.75:
            return DurationType.DOTTED_EIGHTH
        elif b == 0.5:
            return DurationType.EIGHTH
        elif b == 0.25:
            return DurationType.SIXTEENTH
        elif b == 0.125:
            return DurationType.THIRTY_SECOND
        elif abs(b - 2/3) < 0.02:
            return DurationType.TRIPLET_QUARTER
        elif abs(b - 1/3) < 0.02:
            return DurationType.TRIPLET_EIGHTH
        return DurationType.CUSTOM


@dataclass
class NotationMeasure:
    """A measure, bar, or Taal vibhag containing a sequence of notes."""
    measure_number: int = 1
    time_signature: Tuple[int, int] = (4, 4)
    taal_vibhag_index: Optional[int] = None
    taal_marker: Optional[str] = None         # "X" (Sam), "0" (Khali), "2", "3" (Tali)
    bol: Optional[str] = None                 # Tabla/Madal theka syllables (e.g. "Dha Dhin Dhin Dha")
    notes: List[NotationNote] = field(default_factory=list)
    is_double_bar: bool = False
    repeat_start: bool = False
    repeat_end: bool = False

    @property
    def total_beats(self) -> float:
        return sum(note.beats for note in self.notes)

    @property
    def expected_beats(self) -> float:
        num, denom = self.time_signature
        return (num * 4.0) / denom


@dataclass
class NotationScore:
    """Complete musical score representation."""
    title: str = "Untitled Score"
    composer: Optional[str] = None
    lyricist: Optional[str] = None
    root_key: str = "C"
    scale_or_raga: str = "Major"
    bpm: int = 90
    time_signature: Tuple[int, int] = (4, 4)
    taal_name: Optional[str] = "Keharwa"
    clef: ClefType = ClefType.TREBLE
    measures: List[NotationMeasure] = field(default_factory=list)
    lyrics_language: str = "nepali"
    metadata: Dict[str, Any] = field(default_factory=dict)

    @property
    def total_duration_seconds(self) -> float:
        total_beats = sum(m.total_beats for m in self.measures)
        return (total_beats / max(1, self.bpm)) * 60.0
