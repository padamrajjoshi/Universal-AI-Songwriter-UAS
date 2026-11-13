"""Unit tests for UAS v2.2 Meaning Preservation, Vocal Singability, and Unified QC Engine."""

import unittest
from uas.workflow.meaning import MeaningPreservationEngine, EditingLevel
from uas.vocal.singability import VocalSingabilityEngine, VocalPersona
from uas.workflow.mukhada import MukhadaStudio
from uas.quality.qc_engine import UnifiedQualityControlEngine, QCStatus


class TestMeaningVocalQC(unittest.TestCase):

    def setUp(self):
        self.meaning_engine = MeaningPreservationEngine()
        self.singability_engine = VocalSingabilityEngine()
        self.mukhada_studio = MukhadaStudio()
        self.qc_engine = UnifiedQualityControlEngine()

    def test_meaning_preservation_light_polish(self):
        raw = "म तिमीलाइ धेरै माया गर्छु"
        res = self.meaning_engine.process_lyrics(raw, level=EditingLevel.LIGHT_POLISH)
        self.assertEqual(res["editing_level"], "light_polish")
        self.assertIn("तिमीलाई", res["improved_lyrics"])
        self.assertGreaterEqual(res["semantic_similarity_score"], 80.0)

    def test_meaning_preservation_refinement(self):
        raw = "म तिमीलाई धेरै माया गर्छु"
        res = self.meaning_engine.process_lyrics(raw, level=EditingLevel.PROFESSIONAL_REFINEMENT)
        self.assertIn("अगाध माया", res["improved_lyrics"])
        self.assertGreaterEqual(res["semantic_similarity_score"], 60.0)

    def test_vocal_singability_evaluation(self):
        lyrics = (
            "खाली पेट, चिसो भुइँ, कोठाभित्र निसासिएको धुवाँ\n"
            "खल्ती रित्तो, आँखा रातो, आँसुको बगेन यहाँ कुवा"
        )
        res = self.singability_engine.evaluate_singability(lyrics, persona=VocalPersona.RAP_VOCALIST)
        self.assertIn(res["status"], ("PASS", "WARNING"))
        self.assertGreater(res["singability_score"], 60.0)
        self.assertIn("delivery_style", res["persona_direction"])

    def test_mukhada_hook_quantitative_metrics(self):
        hook_lines = [
            "खरानीको थुप्रोभित्र ब्युँझिएको अंगार म",
            "हुरीसँग जुधेर उभिएको हिमालको चट्टान म",
            "कसैको दयामा बाँचेको होइन, पसिनाले भरें पेट",
            "शिर ठाडो राखेर हिँडेको, तिरेको छु सारा रेट"
        ]
        metrics = self.mukhada_studio.evaluate_hook_metrics(hook_lines)
        self.assertGreater(metrics["overall_hook_score"], 60.0)
        self.assertGreater(metrics["catchiness_score"], 60.0)
        self.assertGreater(metrics["simplicity_score"], 50.0)
        self.assertTrue(len(metrics["strengths"]) > 0)

    def test_unified_qc_audit_song(self):
        lyrics = (
            "खाली पेट, चिसो भुइँ, कोठाभित्र निसासिएको धुवाँ\n"
            "खल्ती रित्तो, आँखा रातो, आँसुको बगेन यहाँ कुवा\n"
            "छातीभित्र सपना थियो त्यो पहाडको आगोभन्दा ठूलो\n"
            "गर्दिश आयो, साथी भागे, जसरी हावाले उडाउँछ धुलो"
        )
        qc = self.qc_engine.audit_song(lyrics, language="nepali", bpm=92, genre_key="boom_bap")
        self.assertIn(qc["overall_status"], ("PASS", "WARNING"))
        self.assertGreater(qc["overall_score"], 70.0)
        self.assertEqual(len(qc["categories"]), 11)
        # Verify mandatory 11 categories exist
        cat_names = list(qc["categories"].keys())
        expected_cats = [
            "Language Naturalness", "Poetic Quality", "Meaning", "Rhyme",
            "Prosody", "Flow", "Pronunciation", "Singability", "Structure",
            "Originality", "Production Readiness"
        ]
        for ec in expected_cats:
            self.assertIn(ec, cat_names)


if __name__ == "__main__":
    unittest.main()
