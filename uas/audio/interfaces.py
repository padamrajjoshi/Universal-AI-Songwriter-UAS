"""Audio Processing and Hardware Interface Contracts for UAS v2.0.

Defines explicit interfaces and boundary protocols for audio analysis, pitch detection,
and waveform processing with rigorous disclaimers against pseudo-analysis.
"""

from abc import ABC, abstractmethod
from typing import Dict, Any, Optional, List
import os


class AudioInputRequiredError(ValueError):
    """Raised when an audio operation is requested without an actual audio waveform file."""
    pass


class AudioAnalysisInterface(ABC):
    """Abstract interface defining standards for physical audio waveform analysis."""

    @abstractmethod
    def detect_tempo_bpm(self, audio_file_path: str) -> Dict[str, Any]:
        """Detect actual musical tempo (BPM) from an audio file (.wav, .mp3, .flac)."""
        pass

    @abstractmethod
    def detect_pitch_and_tessitura(self, audio_file_path: str) -> Dict[str, Any]:
        """Detect fundamental frequency (F0) trajectory, lowest note, and highest note from audio."""
        pass

    @abstractmethod
    def align_melody_to_audio(self, audio_file_path: str, lyrics_text: str) -> Dict[str, Any]:
        """Align lyrical phonemes with actual acoustic onsets in the audio recording."""
        pass

    @staticmethod
    def validate_audio_file(file_path: str) -> None:
        """Verify that an audio file exists and has a supported audio extension."""
        if not file_path or not os.path.exists(file_path):
            raise AudioInputRequiredError(
                f"Audio file '{file_path}' does not exist. "
                "Universal AI Songwriter does not pretend to analyze audio without an actual recording file."
            )
        valid_exts = {".wav", ".mp3", ".flac", ".aiff", ".ogg", ".m4a"}
        _, ext = os.path.splitext(file_path.lower())
        if ext not in valid_exts:
            raise AudioInputRequiredError(
                f"Unsupported audio format '{ext}'. Supported formats: {', '.join(sorted(valid_exts))}."
            )
