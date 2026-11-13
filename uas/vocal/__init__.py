"""Vocal intelligence, registers, breathing, resonance, dynamics, ornamentation, safety, and singer profiles."""

from uas.vocal.registers import VocalRegisterEngine
from uas.vocal.resonance import VocalResonanceEngine
from uas.vocal.breathing import BreathControlEngine
from uas.vocal.dynamics import VocalDynamicsEngine
from uas.vocal.ornamentation import OrnamentationEngine
from uas.vocal.range_analysis import VocalRangeAnalyzer
from uas.vocal.performance import EmotionalPerformanceEngine
from uas.vocal.articulation import VocalArticulationEngine
from uas.vocal.singer_profile import SingerVoiceProfile, SingerProfileManager
from uas.vocal.safety import VocalSafetyAnalyzer

__all__ = [
    "VocalRegisterEngine",
    "VocalResonanceEngine",
    "BreathControlEngine",
    "VocalDynamicsEngine",
    "OrnamentationEngine",
    "VocalRangeAnalyzer",
    "EmotionalPerformanceEngine",
    "VocalArticulationEngine",
    "SingerVoiceProfile",
    "SingerProfileManager",
    "VocalSafetyAnalyzer",
]
