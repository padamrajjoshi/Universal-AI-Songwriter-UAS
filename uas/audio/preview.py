"""Audio & Melody Preview Manager for Universal AI Songwriter v2.1.

Coordinates multi-track MIDI file generation, pure-Python WAV audio synthesis,
and ensures strict transparency distinguishing generated MIDI data from synthesized audio.
"""

import os
from typing import List, Dict, Any, Optional, Tuple
from uas.audio.midi import MIDIExporter
from uas.audio.synth import PurePythonAudioSynth
from uas.notation.models import NotationScore


class MelodyPreviewManager:
    """Manages audio preview rendering and multi-track MIDI generation."""

    DISCLAIMER = (
        "PREVIEW NOTICE: Synthesized WAV audio is an algorithmic acoustic preview generated "
        "by the UAS pure-Python synthesizer for melodic reference. It represents musical pitch "
        "and duration contours and is distinct from live human vocal tracking or AI neural speech."
    )

    @classmethod
    def generate_preview_package(
        cls,
        melody_notes: List[Tuple[str, float]], # List of (pitch, beats)
        output_base_path: str,
        chords: Optional[List[str]] = None,
        lyrics: Optional[List[str]] = None,
        bpm: int = 90
    ) -> Dict[str, Any]:
        """
        Generate both a multi-track MIDI file (.mid) and a rendered audio preview (.wav).
        """
        midi_path = f"{output_base_path}.mid"
        wav_path = f"{output_base_path}.wav"

        # 1. Export MIDI
        if chords:
            melody_with_lyrics = []
            for idx, (p, b) in enumerate(melody_notes):
                lyr = lyrics[idx] if lyrics and idx < len(lyrics) else None
                melody_with_lyrics.append((p, b, lyr))

            MIDIExporter.export_full_arrangement(
                melody=melody_with_lyrics,
                chords=chords,
                file_path=midi_path,
                bpm=bpm
            )
        else:
            MIDIExporter.export_melody_to_file(
                melody_notes=melody_notes,
                file_path=midi_path,
                bpm=bpm,
                lyrics=lyrics
            )

        # 2. Render WAV audio preview
        PurePythonAudioSynth.render_notes_to_wav(
            melody_notes=melody_notes,
            file_path=wav_path,
            bpm=bpm
        )

        total_duration_sec = sum(b for _, b in melody_notes) / max(1, bpm) * 60.0

        return {
            "midi_path": midi_path,
            "wav_path": wav_path,
            "duration_seconds": round(total_duration_sec, 2),
            "bpm": bpm,
            "notes_count": len(melody_notes),
            "disclaimer": cls.DISCLAIMER,
            "type_distinction": {
                "midi_format": "Standard MIDI File (SMF Type 0/1) for import into DAWs (Logic, Ableton, FL Studio)",
                "audio_format": "16-bit 44.1kHz PCM WAV for immediate audio playback"
            }
        }
