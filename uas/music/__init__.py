"""Music theory, composition, scales, chords, taals, and arrangement package for UAS v2.0."""

from uas.music.genres import GenreIntelligenceEngine, GenreRecommendation
from uas.music.theory import MusicTheory
from uas.music.scales import ScaleEngine
from uas.music.chords import ChordEngine
from uas.music.tempo import TempoEngine
from uas.music.taals import TaalEngine
from uas.music.melody import MelodyEngine
from uas.music.arrangement import ArrangementEngine

__all__ = [
    "GenreIntelligenceEngine",
    "GenreRecommendation",
    "MusicTheory",
    "ScaleEngine",
    "ChordEngine",
    "TempoEngine",
    "TaalEngine",
    "MelodyEngine",
    "ArrangementEngine",
]
