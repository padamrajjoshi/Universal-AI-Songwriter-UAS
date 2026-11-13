"""Unit and integration tests for UAS v2.4 Validation Frameworks.

Tests:
1. NativeSpeakerValidationFramework (Package, Anonymization, Ingestion, Reports, Pending Status, Templates).
2. RealBeatValidationFramework (Metadata, Grid Correction, Takes, Producer Feedback, Pending Status, Templates).
3. HumanCreativityEvaluationFramework (Package, Cohorts, Ratings, Human vs Algo Delta, Pending Status, Templates).
4. UnifiedValidationDashboard (11 Dimensions, Summary, Markdown, JSON, CSV).
"""

import unittest
import tempfile
import os

from uas.validation.native_speaker import NativeSpeakerValidationFramework, ReviewerType
from uas.validation.real_beat import RealBeatValidationFramework, RecordingReadiness
from uas.validation.human_creativity import HumanCreativityEvaluationFramework, ReviewerCohort
from uas.validation.dashboard import UnifiedValidationDashboard, ValidationStatus


class TestV24ValidationFrameworks(unittest.TestCase):

    def setUp(self):
        self.ns_framework = NativeSpeakerValidationFramework()
        self.beat_framework = RealBeatValidationFramework()
        self.creativity_framework = HumanCreativityEvaluationFramework()
        self.dashboard = UnifiedValidationDashboard()

    # --- 1. Native Speaker Validation Tests ---

    def test_native_speaker_pending_status_without_reviews(self):
        """Must return PENDING status and zero fabrication when no reviews are submitted."""
        rep = self.ns_framework.compute_validation_report()
        self.assertEqual(rep["status"], NativeSpeakerValidationFramework.STATUS_PENDING)
        self.assertEqual(rep["total_reviews"], 0)
        self.assertIn("cannot declare Native Speaker Validation complete", rep["message"])

    def test_native_speaker_package_generation_and_anonymization(self):
        """Package must strip system metadata and anonymize candidates."""
        uas_items = [
            {"title": "Track 1", "text": "[UAS v2.4 Model Output]\nखाली पेट चिसो भुइँ\nकोठाभित्र निसासिएको धुवाँ"},
            {"title": "Track 2", "text": "सपना मेरो पूरा भयो"}
        ]
        ref_items = [
            {"title": "Legendary Song", "text": "खोलाको दुई किनार झैं हामी"}
        ]
        pkg = self.ns_framework.generate_blind_review_package(uas_items, ref_items)
        self.assertEqual(pkg["total_items"], 3)
        self.assertEqual(len(pkg["criteria"]), 10)
        # Check metadata stripped
        for item in pkg["items"]:
            self.assertNotIn("UAS v2.4 Model Output", item["text"])
            self.assertTrue(item["blind_id"].startswith("BLIND-") or item["blind_id"].startswith("REF-"))

    def test_native_speaker_review_ingestion_and_calculation(self):
        """Ingest valid reviews and calculate averages and agreement."""
        scores_high = {c: 8.5 for c in self.ns_framework.CRITERIA}
        scores_high["grammatical_correctness"] = 9.0

        res1 = self.ns_framework.ingest_review({
            "reviewer_id": "REV-01",
            "reviewer_type": ReviewerType.EXPERIENCED_NEPALI_SONGWRITER,
            "blind_id": "BLIND-ITEM-001",
            "scores": scores_high,
            "comments": "Poetically resonant and grammatically flawless.",
            "suggested_corrections": []
        })
        self.assertEqual(res1["status"], "SUCCESS")

        scores_mid = {c: 8.0 for c in self.ns_framework.CRITERIA}
        self.ns_framework.ingest_review({
            "reviewer_id": "REV-02",
            "reviewer_type": ReviewerType.NATIVE_NEPALI_SPEAKER,
            "blind_id": "BLIND-ITEM-001",
            "scores": scores_mid,
            "comments": "Natural vernacular phrasing.",
            "suggested_corrections": ["In line 2 consider softer vowel."]
        })

        rep = self.ns_framework.compute_validation_report()
        self.assertEqual(rep["status"], NativeSpeakerValidationFramework.STATUS_PASS)
        self.assertEqual(rep["total_reviews"], 2)
        self.assertGreaterEqual(rep["overall_average"], 8.0)
        self.assertIn("In line 2 consider softer vowel.", rep["suggested_corrections"])

    def test_native_speaker_invalid_score_rejection(self):
        """Reject reviews with out-of-bounds scores."""
        bad_scores = {c: 12.0 for c in self.ns_framework.CRITERIA}
        res = self.ns_framework.ingest_review({
            "reviewer_id": "REV-ERR",
            "reviewer_type": ReviewerType.GENERAL_NATIVE_LISTENER,
            "blind_id": "BLIND-ITEM-001",
            "scores": bad_scores
        })
        self.assertEqual(res["status"], "ERROR")
        self.assertIn("between 1.0 and 10.0", res["message"])

    def test_native_speaker_templates(self):
        """Verify CSV and JSON templates are valid."""
        csv_t = self.ns_framework.generate_csv_template()
        json_t = self.ns_framework.generate_json_template()
        self.assertIn("reviewer_id", csv_t)
        self.assertIn("grammatical_correctness", csv_t)
        self.assertIn("BLIND-ITEM-001", json_t)

    # --- 2. Real Beat & Vocalist Validation Tests ---

    def test_real_beat_pending_status_without_audio(self):
        """Must return PENDING status when no real audio file exists on disk."""
        rep = self.beat_framework.evaluate_beat_compatibility()
        self.assertEqual(rep["status"], RealBeatValidationFramework.STATUS_PENDING)
        self.assertIn("No physical audio recording has been supplied", rep["limitation_statement"])

    def test_real_beat_registration_and_grid_correction(self):
        """Register beat metadata and test manual grid BPM and offset adjustments."""
        res = self.beat_framework.register_instrumental_beat(
            beat_id="BEAT-092",
            audio_file_path="/tmp/fake_beat.wav",
            actual_bpm=92.0,
            time_signature="4/4",
            duration_sec=180.0
        )
        self.assertEqual(res["status"], "SUCCESS")
        self.assertIn("BEAT-092", self.beat_framework.registered_beats)

        # Apply grid correction
        corr = self.beat_framework.apply_beat_grid_correction("BEAT-092", corrected_bpm=92.5, offset_ms=25.0)
        self.assertEqual(corr["status"], "SUCCESS")
        self.assertEqual(self.beat_framework.registered_beats["BEAT-092"]["actual_bpm"], 92.5)
        self.assertEqual(self.beat_framework.registered_beats["BEAT-092"]["grid_offset_ms"], 25.0)

    def test_real_beat_vocalist_and_producer_evaluation(self):
        """Test evaluation when verified audio files and takes exist."""
        with tempfile.NamedTemporaryFile(suffix=".wav") as f_beat, tempfile.NamedTemporaryFile(suffix=".wav") as f_take:
            self.beat_framework.register_instrumental_beat(
                beat_id="BEAT-REAL",
                audio_file_path=f_beat.name,
                actual_bpm=92.0,
                time_signature="4/4"
            )
            self.beat_framework.ingest_vocal_take(
                beat_id="BEAT-REAL",
                lyric_id="LYR-01",
                take_number=1,
                audio_file_path=f_take.name,
                vocalist_name="Aayush",
                vocalist_range="Tenor",
                vocal_comfort_rating=8.5,
                breath_recovery_rating=8.0,
                pitch_accuracy_rating=9.0
            )
            self.beat_framework.ingest_producer_feedback(
                beat_id="BEAT-REAL",
                lyric_id="LYR-01",
                producer_name="Senior Engineer",
                pocket_rating=9.0,
                syllable_rush_rating=8.5,
                hook_memorability_rating=9.0,
                mix_clarity_rating=8.5,
                suggested_revisions=["Double vocal on chorus."],
                recording_readiness=RecordingReadiness.RECORDING_READY
            )
            eval_rep = self.beat_framework.evaluate_beat_compatibility("BEAT-REAL")
            self.assertEqual(eval_rep["status"], RealBeatValidationFramework.STATUS_PASS)
            self.assertEqual(eval_rep["recording_readiness"], RecordingReadiness.RECORDING_READY)
            self.assertGreaterEqual(eval_rep["overall_compatibility_score"], 8.0)

    # --- 3. Human Creativity & Blind Rating Tests ---

    def test_creativity_pending_status_without_reviews(self):
        """Must return PENDING status when no human creativity ratings exist."""
        rep = self.creativity_framework.compute_creativity_report()
        self.assertEqual(rep["status"], HumanCreativityEvaluationFramework.STATUS_PENDING)
        self.assertIn("cannot substitute for authentic human artistic judgment", rep["message"])

    def test_creativity_cohort_ingestion_and_comparison(self):
        """Test review ingestion across cohorts and human vs algorithmic delta."""
        uas_songs = [{"title": "UAS Ballad", "lyrics": "चिसो रातमा तिम्रै सम्झना", "algorithmic_qc_score": 88.0}]
        pkg = self.creativity_framework.generate_blind_creativity_package(uas_songs)
        blind_id = pkg["items"][0]["blind_id"]

        ratings_song = {c: 8.5 for c in self.creativity_framework.CRITERIA}
        self.creativity_framework.ingest_creative_rating({
            "reviewer_id": "REV-SW-01",
            "cohort": ReviewerCohort.SONGWRITERS,
            "blind_id": blind_id,
            "ratings": ratings_song,
            "feedback": "Deep emotional tone and clean meter."
        })

        ratings_gen = {c: 8.0 for c in self.creativity_framework.CRITERIA}
        self.creativity_framework.ingest_creative_rating({
            "reviewer_id": "REV-GEN-01",
            "cohort": ReviewerCohort.GENERAL,
            "blind_id": blind_id,
            "ratings": ratings_gen,
            "feedback": "Catchy hook."
        })

        rep = self.creativity_framework.compute_creativity_report()
        self.assertEqual(rep["status"], HumanCreativityEvaluationFramework.STATUS_PASS)
        self.assertEqual(rep["total_ratings"], 2)
        self.assertIn(ReviewerCohort.SONGWRITERS, rep["cohort_breakdown"])
        self.assertIn(ReviewerCohort.GENERAL, rep["cohort_breakdown"])
        self.assertIn(blind_id, rep["human_vs_algorithmic"])

    # --- 4. Unified Validation Dashboard Tests ---

    def test_unified_dashboard_compilation_and_exports(self):
        """Dashboard must track all 11 dimensions and export to Markdown, JSON, and CSV."""
        self.dashboard.set_dimension("1. Automated Unit Tests", ValidationStatus.PASS, 100.0, "136/136 tests passing.")
        self.dashboard.set_dimension("2. Regression Tests", ValidationStatus.PASS, 100.0, "Zero regressions.")
        self.dashboard.set_dimension("8. Native Speaker Review", ValidationStatus.PENDING_HUMAN, 0.0, "Pending external panel.")
        self.dashboard.set_dimension("9. Real Beat Test", ValidationStatus.PENDING_AUDIO, 0.0, "Pending studio audio upload.")

        summary = self.dashboard.get_summary()
        self.assertEqual(summary["total_dimensions"], 11)
        self.assertGreaterEqual(summary["passed_count"], 2)
        self.assertGreaterEqual(summary["pending_human_count"], 1)
        self.assertGreaterEqual(summary["pending_audio_count"], 1)

        md = self.dashboard.to_markdown()
        self.assertIn("# UAS v2.4 Unified Quality & Validation Dashboard", md)
        self.assertIn("1. Automated Unit Tests", md)

        js = self.dashboard.to_json()
        self.assertIn("total_dimensions", js)

        csv_out = self.dashboard.to_csv()
        self.assertIn("Dimension,Status,Score,Details", csv_out)


if __name__ == "__main__":
    unittest.main()
