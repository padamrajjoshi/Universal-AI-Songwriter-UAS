"""Tests for NotationValidator, SingerProfileManager, VocalSafetyAnalyzer & AudioSynth in UAS v2.1."""

import unittest
import os
import wave
from uas.notation.models import NotationScore, NotationMeasure, NotationNote, VocalTechnique
from uas.notation.validator import NotationValidator
from uas.vocal.singer_profile import SingerVoiceProfile, SingerProfileManager
from uas.vocal.safety import VocalSafetyAnalyzer
from uas.audio.synth import PurePythonAudioSynth
from uas.audio.preview import MelodyPreviewManager


class TestValidatorSafetyAndProfiles(unittest.TestCase):

    def test_notation_validator_detects_duration_mismatch(self):
        # 4/4 measure with only 3 beats
        m1 = NotationMeasure(
            measure_number=1,
            time_signature=(4, 4),
            notes=[
                NotationNote(pitch_western="C4", beats=1.0),
                NotationNote(pitch_western="D4", beats=1.0),
                NotationNote(pitch_western="E4", beats=1.0),
            ]
        )
        score = NotationScore(title="Mismatch", measures=[m1])
        res = NotationValidator.validate_score(score)

        self.assertFalse(res["is_valid"])
        self.assertEqual(res["total_errors"], 1)
        self.assertEqual(res["issues"][0].error_code, "ERR_MEASURE_DURATION_MISMATCH")

    def test_notation_validator_detects_vocal_conflict(self):
        m1 = NotationMeasure(
            measure_number=1,
            time_signature=(4, 4),
            notes=[
                NotationNote(
                    pitch_western="C4",
                    beats=4.0,
                    vocal_techniques=[VocalTechnique.WHISPER, VocalTechnique.BELT]
                )
            ]
        )
        score = NotationScore(title="Conflict", measures=[m1])
        res = NotationValidator.validate_score(score)

        self.assertFalse(res["is_valid"])
        self.assertEqual(res["issues"][0].error_code, "ERR_CONFLICTING_VOCAL_TECHNIQUE")

    def test_singer_profile_management(self):
        tmp_dir = "/tmp/uas_test_singers"
        mgr = SingerProfileManager(storage_dir=tmp_dir)

        prof = SingerVoiceProfile(
            singer_id="singer_test_ram",
            name="Ram Bahadur",
            lowest_comfortable_pitch="G2",
            highest_comfortable_pitch="E4",
            primary_register="Chest Voice"
        )
        fpath = mgr.save_profile(prof)
        self.assertTrue(os.path.exists(fpath))

        loaded = mgr.get_profile("singer_test_ram")
        self.assertIsNotNone(loaded)
        self.assertEqual(loaded.name, "Ram Bahadur")
        self.assertEqual(loaded.lowest_comfortable_pitch, "G2")

        # Test range evaluation
        eval_res = mgr.evaluate_song_for_singer("C3", "G4", "singer_test_ram")
        self.assertFalse(eval_res["fits_comfortably"])
        # Transpose down
        self.assertEqual(eval_res["recommended_transposition_semitones"], -3)

        # Cleanup
        os.remove(fpath)
        os.rmdir(tmp_dir)

    def test_vocal_safety_analyzer(self):
        notes = [
            NotationNote(pitch_western="C5", midi_number=72, beats=4.0, lyric_word="Scream", vocal_techniques=[VocalTechnique.BELT]),
            NotationNote(pitch_western="D5", midi_number=74, beats=4.0, lyric_word="Loud"),
        ]
        res = VocalSafetyAnalyzer.evaluate_vocal_safety(notes)
        self.assertIn("hazards", res)
        self.assertGreater(res["total_hazards"], 0)
        self.assertIn("VOCAL HEALTH NOTICE", res["medical_disclaimer"])

    def test_pure_python_audio_synth(self):
        notes = [("C4", 0.5), ("E4", 0.5), ("G4", 1.0)]
        out_wav = "/tmp/test_v21_synth.wav"

        path = PurePythonAudioSynth.render_notes_to_wav(notes, out_wav, bpm=120)
        self.assertTrue(os.path.exists(path))

        with wave.open(path, "rb") as w:
            self.assertEqual(w.getnchannels(), 1)
            self.assertEqual(w.getsampwidth(), 2)  # 16-bit
            self.assertEqual(w.getframerate(), 44100)
            self.assertGreater(w.getnframes(), 1000)

        os.remove(path)


if __name__ == "__main__":
    unittest.main()
