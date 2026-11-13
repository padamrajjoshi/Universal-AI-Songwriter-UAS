"""UAS v2.3 Pillar 3: Creative Quality Benchmark Suite.

Validates:
1. Originality and cliché detection in poetic writing.
2. Hook differentiation across five distinct production styles.
3. Semantic intent audit (negation polarity, narrative perspective, core metaphors).
4. Lexical surface similarity vs true semantic understanding distinction.
5. Human review flagging for uncertain cases.
"""

import unittest
from difflib import SequenceMatcher

from uas.workflow.meaning import MeaningPreservationEngine, EditingLevel, SemanticIntentAuditor
from uas.workflow.mukhada import MukhadaStudio
from uas.quality.qc_engine import UnifiedQualityControlEngine


class TestCreativeQualityV23(unittest.TestCase):

    def setUp(self):
        self.meaning_engine = MeaningPreservationEngine()
        self.mukhada_studio = MukhadaStudio()
        self.qc_engine = UnifiedQualityControlEngine()

    def test_semantic_intent_polarity_inversion_detection(self):
        """Audit must detect 180-degree negation inversion despite high lexical overlap."""
        orig = "म तिमीलाई धेरै माया गर्छु"
        negated = "म तिमीलाई पटक्कै माया गर्दिन"

        # Lexical similarity is deceptively high (> 70%)
        lex_sim = SequenceMatcher(None, orig, negated).ratio() * 100
        self.assertGreater(lex_sim, 70.0)

        # Semantic Intent Auditor must flag failure and polarity inversion
        audit = SemanticIntentAuditor.audit_semantic_intent(orig, negated)
        self.assertEqual(audit["semantic_status"], "FAIL")
        self.assertTrue(audit["polarity_inverted"])
        self.assertTrue(audit["requires_human_review"])
        self.assertTrue(any("POLARITY_INVERSION" in iss for iss in audit["issues"]))

    def test_semantic_intent_perspective_drift_detection(self):
        """Audit must detect shift from 1st-person self-declaration to 3rd-person narration."""
        orig_1st = "मैले आफ्नो पसिनाले यो साम्राज्य बनाएँ"
        rev_3rd = "उसले आफ्नो पसिनाले यो साम्राज्य बनायो"

        # Lexical edit distance is very high (> 85%)
        lex_sim = SequenceMatcher(None, orig_1st, rev_3rd).ratio() * 100
        self.assertGreater(lex_sim, 85.0)

        # Semantic Intent Auditor must flag perspective drift
        audit = SemanticIntentAuditor.audit_semantic_intent(orig_1st, rev_3rd)
        self.assertEqual(audit["semantic_status"], "FAIL")
        self.assertTrue(audit["perspective_drift"])
        self.assertTrue(any("PERSPECTIVE_DRIFT" in iss for iss in audit["issues"]))

    def test_semantic_intent_core_metaphor_conservation(self):
        """Audit must warn when core Himalayan figurative imagery is replaced."""
        orig = "छातीभित्र सपना थियो त्यो पहाडको आगोभन्दा ठूलो"
        marine_drift = "छातीभित्र सपना थियो त्यो समुद्रको छालभन्दा गहिरो"

        audit = SemanticIntentAuditor.audit_semantic_intent(orig, marine_drift)
        self.assertIn(audit["semantic_status"], ("WARNING", "FAIL"))
        self.assertTrue(any("आगो" in m or "पहाड" in m for m in audit["lost_metaphors"]))
        self.assertTrue(audit["requires_human_review"])

    def test_paraphrase_preserves_meaning_with_human_flag(self):
        """Ensure genuine literary paraphrase is recognized with lexical disclaimer."""
        orig = "म तिमीलाई धेरै माया गर्छु"
        paraphrase = "मेरो मुटुमा तिम्रो लागि अगाध पिरती छ"

        audit = SemanticIntentAuditor.audit_semantic_intent(orig, paraphrase)
        # Polarity and perspective are preserved
        self.assertFalse(audit["polarity_inverted"])
        self.assertFalse(audit["perspective_drift"])
        # Because lexical similarity is low, it flags human review rather than pretending certainty
        self.assertTrue(audit["requires_human_review"])

    def test_hook_differentiation_five_variations(self):
        """Ensure 5 hook styles exhibit distinct catchiness, simplicity, and metric profiles."""
        hooks = {
            "stadium": ["हामी शून्यबाट उठ्यौं, अब शिखरमा पुग्छौं", "जति हुरी आए पनि हामी कहिल्यै झुक्दैनौं"],
            "melodic": ["रातको कालो च्यातेर उदाउँछ घाम", "छातीभित्र बलिरहन्छ मेरो आफ्नै नाम"],
            "punchline": ["खरानीको थुप्रोभित्र ब्युँझिएको अंगार म", "हुरीसँग जुधेर उभिएको हिमालको चट्टान म"],
            "folk": ["अचानोको चोट सही खुकुरीको धार भयो", "पसिनाको थोपा थोपा मोतीको हार भयो"],
            "micro": ["शून्य देखि शिखर, हामी झुक्दैनौं", "आगोभित्र हिँड्छौं, कहिल्यै रोकिन्नौं"]
        }

        results = {}
        for name, lines in hooks.items():
            res = self.mukhada_studio.evaluate_hook_metrics(lines)
            results[name] = res
            self.assertGreater(res["overall_hook_score"], 70.0)

        # Micro-hook should have higher simplicity than hardcore punchline
        self.assertGreater(results["micro"]["simplicity_score"], results["punchline"]["simplicity_score"])
        # Punchline hook should have higher emotional impact than generic chant
        self.assertGreaterEqual(results["punchline"]["emotional_impact"], 95.0)

    def test_cliche_and_originality_scoring(self):
        """Ensure cliché phrases affect originality scores appropriately."""
        cliche_lyrics = (
            "मेरो दिलमा दर्द छ धेरै\n"
            "तुझे देखा तो जाना सनम\n"
            "माया गर्छु म तिमीलाई सधैं"
        )
        audit_cliche = self.qc_engine.audit_song(cliche_lyrics, language="nepali", bpm=80, genre_key="pop")
        # Language Naturalness should flag Hindi intrusions in Nepali mode
        self.assertIn(audit_cliche["overall_status"], ("WARNING", "FAIL"))


if __name__ == "__main__":
    unittest.main()
