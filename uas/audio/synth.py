"""Pure-Python Audio WAV Synthesizer for Melody & Chord Previews in UAS v2.1.

Synthesizes standard 16-bit 44.1kHz PCM WAV audio files from musical note events
using pure Python standard library math, struct, and wave modules (zero external C-libraries).
"""

import math
import struct
import wave
import os
from typing import List, Tuple, Optional
from uas.music.theory import MusicTheory


class PurePythonAudioSynth:
    """Pure-Python audio synthesizer generating playable WAV files for melody and chord previews."""

    SAMPLE_RATE = 44100  # 44.1 kHz CD audio standard

    @classmethod
    def synthesize_tone(
        cls,
        frequency: float,
        duration_sec: float,
        amplitude: float = 0.5
    ) -> List[float]:
        """
        Generate raw float samples for a musical tone with an acoustic ADSR envelope.
        Uses fundamental sine + soft 2nd and 3rd harmonics for an organic acoustic tone.
        """
        total_samples = int(duration_sec * cls.SAMPLE_RATE)
        if total_samples <= 0 or frequency <= 10.0:
            return [0.0] * max(1, total_samples)

        samples = []

        # ADSR Envelope parameters (in samples)
        attack_len = min(int(0.015 * cls.SAMPLE_RATE), total_samples // 4)
        release_len = min(int(0.030 * cls.SAMPLE_RATE), total_samples // 4)
        sustain_level = 0.75

        two_pi_f = 2.0 * math.pi * frequency

        for i in range(total_samples):
            t = i / cls.SAMPLE_RATE

            # Calculate waveform: fundamental (70%) + 2nd harmonic (20%) + 3rd harmonic (10%)
            val = (
                0.70 * math.sin(two_pi_f * t) +
                0.20 * math.sin(two_pi_f * 2.0 * t) +
                0.10 * math.sin(two_pi_f * 3.0 * t)
            )

            # Apply envelope
            if i < attack_len:
                env = i / max(1, attack_len)
            elif i > total_samples - release_len:
                env = ((total_samples - i) / max(1, release_len)) * sustain_level
            else:
                env = sustain_level

            samples.append(val * env * amplitude)

        return samples

    @classmethod
    def render_notes_to_wav(
        cls,
        melody_notes: List[Tuple[str, float]], # List of (pitch_str, beats)
        file_path: str,
        bpm: int = 90
    ) -> str:
        """
        Synthesize a list of (pitch, beats) pairs into a playable 16-bit PCM WAV file.
        """
        all_samples: List[float] = []

        for pitch_str, beats in melody_notes:
            dur_sec = (beats / max(30, bpm)) * 60.0

            if pitch_str in ("R", "rest", "-"):
                # Rest = silence
                silence_samples = int(dur_sec * cls.SAMPLE_RATE)
                all_samples.extend([0.0] * silence_samples)
            else:
                midi = MusicTheory.note_to_midi(pitch_str)
                freq = MusicTheory.midi_to_frequency(midi)
                note_samples = cls.synthesize_tone(freq, dur_sec, amplitude=0.45)
                all_samples.extend(note_samples)

        # Convert float samples (-1.0 to 1.0) into 16-bit signed integers (-32767 to 32767)
        int_samples = []
        for s in all_samples:
            clamped = max(-1.0, min(1.0, s))
            int_val = int(clamped * 32767.0)
            int_samples.append(int_val)

        raw_pcm = struct.pack(f'<{len(int_samples)}h', *int_samples)

        os.makedirs(os.path.dirname(os.path.abspath(file_path)), exist_ok=True)
        with wave.open(file_path, 'wb') as wav_file:
            wav_file.setnchannels(1)      # Mono
            wav_file.setsampwidth(2)     # 2 bytes per sample (16-bit)
            wav_file.setframerate(cls.SAMPLE_RATE)
            wav_file.writeframes(raw_pcm)

        return file_path
