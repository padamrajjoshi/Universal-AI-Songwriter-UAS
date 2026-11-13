"""Audio & MIDI Package for Universal AI Songwriter v2.1."""

from uas.audio.interfaces import AudioAnalysisInterface, AudioInputRequiredError
from uas.audio.midi import MIDIExporter
from uas.audio.synth import PurePythonAudioSynth
from uas.audio.preview import MelodyPreviewManager
from uas.audio.pitch_detection import AudioPitchAnalyzer
from uas.audio.audio_analysis import AudioReferenceAnalyzer

__all__ = [
    "AudioAnalysisInterface",
    "AudioInputRequiredError",
    "MIDIExporter",
    "PurePythonAudioSynth",
    "MelodyPreviewManager",
    "AudioPitchAnalyzer",
    "AudioReferenceAnalyzer",
]
