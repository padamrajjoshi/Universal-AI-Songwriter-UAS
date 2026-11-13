"""Composition, word-level melody mapping, note durations, and notation package for UAS v2.0."""

from uas.composition.note_duration import NoteDurationEngine
from uas.composition.word_stretching import WordStretchingEngine
from uas.composition.melody_mapping import WordLevelMelodyMapper, LineMelodyPlan, WordMelodyUnit
from uas.composition.emotional_curve import EmotionalCurveEngine
from uas.composition.notation import NotationEngine

__all__ = [
    "NoteDurationEngine",
    "WordStretchingEngine",
    "WordLevelMelodyMapper",
    "LineMelodyPlan",
    "WordMelodyUnit",
    "EmotionalCurveEngine",
    "NotationEngine",
]
