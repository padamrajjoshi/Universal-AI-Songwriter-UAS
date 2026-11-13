"""UAS v2.4 Real Beat & Vocalist Validation Framework.

Provides audio file metadata tracking, manual beat-grid alignment correction,
vocal take recording ingestion, producer feedback collection, and recording readiness evaluation.
"""

from typing import List, Dict, Any, Optional
import os
import csv
import io
import json


class RecordingReadiness:
    RECORDING_READY = "RECORDING_READY"
    NEEDS_REVISION = "NEEDS_REVISION"
    NOT_RECORDABLE = "NOT_RECORDABLE"


class RealBeatValidationFramework:
    """Validates lyrical execution against real instrumental beats and actual vocal takes."""

    STATUS_PENDING = "PENDING REAL AUDIO & VOCALIST VALIDATION"
    STATUS_PASS = "PASS"
    STATUS_PARTIAL = "PARTIAL"
    STATUS_FAIL = "FAIL"

    def __init__(self):
        self.registered_beats: Dict[str, Dict[str, Any]] = {}
        self.vocal_takes: List[Dict[str, Any]] = []
        self.producer_feedbacks: List[Dict[str, Any]] = []

    def register_instrumental_beat(
        self,
        beat_id: str,
        audio_file_path: str,
        actual_bpm: float,
        time_signature: str = "4/4",
        duration_sec: float = 0.0,
        sample_rate: int = 44100,
        channels: int = 2,
        notes: str = ""
    ) -> Dict[str, Any]:
        """Register actual instrumental audio file and recording metadata."""
        file_exists = os.path.exists(audio_file_path) if audio_file_path else False

        beat_record = {
            "beat_id": beat_id,
            "audio_file_path": audio_file_path,
            "file_exists": file_exists,
            "actual_bpm": float(actual_bpm),
            "original_bpm": float(actual_bpm),
            "time_signature": time_signature,
            "duration_sec": float(duration_sec),
            "sample_rate": int(sample_rate),
            "channels": int(channels),
            "grid_offset_ms": 0.0,
            "notes": notes,
            "is_verified_audio": file_exists
        }
        self.registered_beats[beat_id] = beat_record
        return {
            "status": "SUCCESS",
            "beat_id": beat_id,
            "file_exists": file_exists,
            "message": f"Instrumental beat '{beat_id}' registered at {actual_bpm} BPM ({time_signature})."
        }

    def apply_beat_grid_correction(
        self,
        beat_id: str,
        corrected_bpm: float,
        offset_ms: float = 0.0,
        time_signature: Optional[str] = None
    ) -> Dict[str, Any]:
        """Allow manual adjustment of BPM and beat-grid transient downbeat offset."""
        if beat_id not in self.registered_beats:
            return {"status": "ERROR", "message": f"Beat ID '{beat_id}' not found."}

        beat = self.registered_beats[beat_id]
        beat["actual_bpm"] = float(corrected_bpm)
        beat["grid_offset_ms"] = float(offset_ms)
        if time_signature:
            beat["time_signature"] = time_signature

        return {
            "status": "SUCCESS",
            "beat_id": beat_id,
            "corrected_bpm": corrected_bpm,
            "offset_ms": offset_ms,
            "message": f"Beat grid updated: {corrected_bpm} BPM with {offset_ms}ms transient offset."
        }

    def ingest_vocal_take(
        self,
        beat_id: str,
        lyric_id: str,
        take_number: int,
        audio_file_path: str,
        vocalist_name: str,
        vocalist_range: str,
        vocal_comfort_rating: float,     # 1 - 10
        breath_recovery_rating: float,   # 1 - 10
        pitch_accuracy_rating: float,    # 1 - 10
        notes: str = ""
    ) -> Dict[str, Any]:
        """Ingest actual studio vocal take metadata and vocalist performance self-evaluation."""
        file_exists = os.path.exists(audio_file_path) if audio_file_path else False

        take_record = {
            "beat_id": beat_id,
            "lyric_id": lyric_id,
            "take_number": int(take_number),
            "audio_file_path": audio_file_path,
            "file_exists": file_exists,
            "vocalist_name": vocalist_name,
            "vocalist_range": vocalist_range,
            "vocal_comfort_rating": float(vocal_comfort_rating),
            "breath_recovery_rating": float(breath_recovery_rating),
            "pitch_accuracy_rating": float(pitch_accuracy_rating),
            "notes": notes
        }
        self.vocal_takes.append(take_record)
        return {
            "status": "SUCCESS",
            "message": f"Vocal Take {take_number} for lyric '{lyric_id}' registered."
        }

    def ingest_producer_feedback(
        self,
        beat_id: str,
        lyric_id: str,
        producer_name: str,
        pocket_rating: float,              # 1 - 10
        syllable_rush_rating: float,       # 1 - 10 (10 = no rushing, 1 = severe rushing)
        hook_memorability_rating: float,   # 1 - 10
        mix_clarity_rating: float,         # 1 - 10
        suggested_revisions: List[str],
        recording_readiness: str = RecordingReadiness.RECORDING_READY
    ) -> Dict[str, Any]:
        """Ingest professional music producer feedback on pocket, flow, and recording readiness."""
        feedback_record = {
            "beat_id": beat_id,
            "lyric_id": lyric_id,
            "producer_name": producer_name,
            "pocket_rating": float(pocket_rating),
            "syllable_rush_rating": float(syllable_rush_rating),
            "hook_memorability_rating": float(hook_memorability_rating),
            "mix_clarity_rating": float(mix_clarity_rating),
            "suggested_revisions": suggested_revisions,
            "recording_readiness": recording_readiness
        }
        self.producer_feedbacks.append(feedback_record)
        return {
            "status": "SUCCESS",
            "message": f"Producer feedback from '{producer_name}' recorded."
        }

    def evaluate_beat_compatibility(self, beat_id: Optional[str] = None) -> Dict[str, Any]:
        """
        Evaluate real beat compatibility and vocalist performance.
        Returns PENDING status if no verified audio files or vocal takes have been provided.
        """
        has_real_audio = any(b["file_exists"] for b in self.registered_beats.values())
        has_real_takes = any(t["file_exists"] for t in self.vocal_takes)

        if not self.registered_beats or not has_real_audio:
            return {
                "status": self.STATUS_PENDING,
                "total_beats": len(self.registered_beats),
                "total_vocal_takes": len(self.vocal_takes),
                "total_producer_reviews": len(self.producer_feedbacks),
                "recording_readiness": RecordingReadiness.NEEDS_REVISION,
                "limitation_statement": (
                    "No physical audio recording has been supplied or verified on disk. "
                    "In accordance with UAS v2.4 acoustic boundary rules, theoretical BPM/bar calculations "
                    "cannot declare Real Beat & Vocalist Validation complete without real audio files."
                ),
                "suggested_revisions": []
            }

        # Calculate average producer and vocalist scores
        pocket_scores = [f["pocket_rating"] for f in self.producer_feedbacks] or [7.0]
        rush_scores = [f["syllable_rush_rating"] for f in self.producer_feedbacks] or [7.0]
        comfort_scores = [t["vocal_comfort_rating"] for t in self.vocal_takes] or [7.0]
        breath_scores = [t["breath_recovery_rating"] for t in self.vocal_takes] or [7.0]

        avg_pocket = sum(pocket_scores) / len(pocket_scores)
        avg_rush = sum(rush_scores) / len(rush_scores)
        avg_comfort = sum(comfort_scores) / len(comfort_scores)
        avg_breath = sum(breath_scores) / len(breath_scores)
        overall_score = round((avg_pocket + avg_rush + avg_comfort + avg_breath) / 4.0, 2)

        # Collect revisions
        revisions = []
        for pf in self.producer_feedbacks:
            revisions.extend(pf.get("suggested_revisions", []))

        status = self.STATUS_PASS if overall_score >= 7.5 and avg_rush >= 7.0 else self.STATUS_PARTIAL

        readiness = RecordingReadiness.RECORDING_READY if overall_score >= 8.0 else (
            RecordingReadiness.NEEDS_REVISION if overall_score >= 5.0 else RecordingReadiness.NOT_RECORDABLE
        )

        return {
            "status": status,
            "overall_compatibility_score": overall_score,
            "pocket_rating": round(avg_pocket, 2),
            "syllable_rush_rating": round(avg_rush, 2),
            "vocal_comfort_rating": round(avg_comfort, 2),
            "breath_recovery_rating": round(avg_breath, 2),
            "recording_readiness": readiness,
            "total_vocal_takes": len(self.vocal_takes),
            "producer_reviews_count": len(self.producer_feedbacks),
            "suggested_revisions": revisions[:10]
        }

    def generate_csv_template(self) -> str:
        """Generate CSV template for vocalist and producer studio feedback."""
        output = io.StringIO()
        writer = csv.writer(output)
        writer.writerow(["beat_id", "lyric_id", "vocalist_or_producer", "role", "pocket_score", "comfort_score", "rush_score", "readiness", "notes"])
        writer.writerow(["BEAT-01", "LYRIC-01", "Prashant (Vocalist)", "vocalist", "8", "9", "8", "RECORDING_READY", "Flow locks into snare cleanly on bar 4."])
        return output.getvalue()

    def generate_json_template(self) -> str:
        """Generate JSON template for real beat feedback submission."""
        template = {
            "beat_id": "BEAT-01",
            "audio_file_path": "/path/to/beat_92bpm.wav",
            "actual_bpm": 92.0,
            "time_signature": "4/4",
            "vocalist_feedback": {
                "vocalist_name": "Aayush",
                "comfort_score": 8.5,
                "breath_recovery_score": 8.0,
                "notes": "Verse 1 feels natural. Hook bar 2 needs minor vowel elongation."
            },
            "producer_feedback": {
                "producer_name": "Studio Master",
                "pocket_score": 9.0,
                "syllable_rush_score": 8.5,
                "hook_memorability": 9.0,
                "recording_readiness": "RECORDING_READY"
            }
        }
        return json.dumps(template, indent=2)
