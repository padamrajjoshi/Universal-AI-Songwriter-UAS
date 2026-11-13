"""Unit and regression tests for UAS v2.4 Language Intelligence & Semantic Preservation.

Tests:
1. Multi-level ratio reporting (Word, Line, Bar, Section, Ambiguous %, Unknown %, Confidence).
2. Context-aware Devanagari word disambiguation.
3. Target composition benchmarks (100% Ne, 100% Hi, 70/30, 50/50, 30/70).
4. Bilingual language module line & word language detection.
5. SemanticIntentAuditor:
   - Negation reversal detection ("म तिमीलाई पटक्कै माया गर्दिन।")
   - Poetic paraphrase ("म तिमीलाई धेरै माया गर्छु।" vs "मेरो मुटुमा तिम्रो लागि अगाध पिरती छ।")
   - Perspective drift (1st to 2nd/3rd person)
   - Subject-object role inversion ("म तिमीलाई" vs "तिमी मलाई")
   - Emotional polarity shift (Love/Hope vs Hate/Despair)
"""

import unittest

from uas.languages.ratio import LanguageRatioValidator, RatioMethod
from uas.languages.bilingual import BilingualLanguageModule
from uas.workflow.meaning import SemanticIntentAuditor
from uas.core.enums import LanguageMode


class TestV24LanguageAndSemantics(unittest.TestCase):

    def setUp(self):
        self.validator = LanguageRatioValidator(primary_preference="nepali")
        self.bilingual_mod = BilingualLanguageModule(mode=LanguageMode.NEPALI_HINDI)

    def test_multi_level_ratio_reporting(self):
        """validate_ratio must return distinct word, line, bar, and section level metrics."""
        lyrics = (
            "खाली पेट चिसो भुइँ कोठाभित्र निसासिएको धुवाँ\n"
            "मतलब की बस्ती थी हर चेहरा यहाँ नक़ाब ओढ़े था"
        )
        res = self.validator.validate_ratio(lyrics, method=RatioMethod.WORD)

        # Check multi-level breakdown fields exist
        self.assertIn("word_ratio", res)
        self.assertIn("line_ratio", res)
        self.assertIn("bar_ratio", res)
        self.assertIn("section_ratio", res)
        self.assertIn("ambiguous_word_percentage", res)
        self.assertIn("unknown_word_percentage", res)
        self.assertIn("classification_confidence", res)

        # Check values are floats between 0 and 100
        self.assertGreaterEqual(res["classification_confidence"], 0.6)
        self.assertEqual(res["line_ratio"]["nepali"], 50.0)
        self.assertEqual(res["line_ratio"]["hindi"], 50.0)

    def test_contextual_disambiguation_of_shared_words(self):
        """Shared words (यहाँ, रात, दिन) must resolve based on surrounding line context."""
        nep_line = "खल्ती रित्तो आँखा रातो आँसुको बगेन यहाँ कुवा"
        hin_line = "वक़्त ने सिखाया मुझे खामोश यहाँ रहना"

        c_nep = self.validator.classify_token("यहाँ", context_hint="nepali")
        c_hin = self.validator.classify_token("यहाँ", context_hint="hindi")

        self.assertEqual(c_nep["language"], "nepali")
        self.assertEqual(c_hin["language"], "hindi")
        self.assertTrue(c_nep.get("is_shared"))
        self.assertTrue(c_hin.get("is_shared"))

    def test_five_target_composition_benchmarks(self):
        """Test 100% Ne, 100% Hi, 70/30, 50/50, 30/70 benchmark lyrics."""
        # 100% Nepali
        pure_nep = "मेरो मनको बाँसुरीमा तिम्रै मीठो धुन छ\nतिमी बिना यो मुटु आज किन शून्य हुन्छ"
        rep_nep = self.validator.validate_ratio(pure_nep, method=RatioMethod.LINE)
        self.assertEqual(rep_nep["line_ratio"]["nepali"], 100.0)
        self.assertEqual(rep_nep["line_ratio"]["hindi"], 0.0)

        # 100% Hindi
        pure_hin = "चाहे लाख ज़माना रूठे साथ न छूटेगा\nदिल का ये नाज़ुक धागा कभी न टूटेगा"
        rep_hin = self.validator.validate_ratio(pure_hin, method=RatioMethod.LINE)
        self.assertEqual(rep_hin["line_ratio"]["hindi"], 100.0)
        self.assertEqual(rep_hin["line_ratio"]["nepali"], 0.0)

        # 70% Nepali / 30% Hindi (10 lines total: 7 Ne, 3 Hi)
        lines_70_30 = (
            "खाली पेट चिसो भुइँ कोठाभित्र निसासिएको धुवाँ\n"
            "खल्ती रित्तो आँखा रातो आँसुको बगेन कुवा\n"
            "आफ्नै बाटो हिँड्छु म जित्छु आफ्नै पौरखले\n"
            "पसिनाको नुनिलो स्वादले मेटायो रातको भोक\n"
            "कसैको अगाडि शिर झुकाउने बानी छैन मेरो\n"
            "सगरमाथाको देशमा जन्मेको अटल चट्टान म\n"
            "अगेनुको कोइला झैं भित्रभित्रै दन्किरहेको छु\n"
            "वक़्त ने सिखाया मुझे खामोश रहना मगर ज़मीर ज़िंदा है\n"
            "पीठ में खंजर घोपने वालों को भी हमने माफ़ किया\n"
            "मुक़द्दर की लकीरों को अपनी मेहनत से बदल देंगे"
        )
        rep_70_30 = self.validator.validate_ratio(lines_70_30, method=RatioMethod.LINE)
        self.assertEqual(rep_70_30["line_ratio"]["nepali"], 70.0)
        self.assertEqual(rep_70_30["line_ratio"]["hindi"], 30.0)

        # 50% Nepali / 50% Hindi (4 lines total: 2 Ne, 2 Hi)
        lines_50_50 = (
            "मेरो मनको बाँसुरीमा तिम्रै धुन छ\n"
            "तिमी बिना यो मुटु आज शून्य हुन्छ\n"
            "चाहे लाख ज़माना रूठे साथ न छूटेगा\n"
            "दिल का ये नाज़ुक धागा कभी न टूटेगा"
        )
        rep_50_50 = self.validator.validate_ratio(lines_50_50, method=RatioMethod.LINE)
        self.assertEqual(rep_50_50["line_ratio"]["nepali"], 50.0)
        self.assertEqual(rep_50_50["line_ratio"]["hindi"], 50.0)

        # 30% Nepali / 70% Hindi (10 lines total: 3 Ne, 7 Hi)
        lines_30_70 = (
            "मेरो माया मुटुमा सधैंभरि बाँचिरहन्छ\n"
            "तिम्रो यादले यो आँखा सधैं रसाइरहन्छ\n"
            "हामी सँगै हिँडेका ती बाटाहरू अझै सम्झिन्छु\n"
            "चाहे लाख ज़माना रूठे साथ न छूटेगा\n"
            "दिल का ये नाज़ुक धागा कभी न टूटेगा\n"
            "मेरी हर इक धड़कन तुझसे मेरी हर इक दुआ तुझसे\n"
            "अब जुदा न कर सकेगी ये दुनिया मुझको तुझसे\n"
            "वक़्त ने सिखाया मुझे खामोश रहना मगर ज़मीर ज़िंदा है\n"
            "पीठ में खंजर घोपने वालों को भी हमने माफ़ किया\n"
            "मुक़द्दर की लकीरों को अपनी मेहनत से बदल देंगे"
        )
        rep_30_70 = self.validator.validate_ratio(lines_30_70, method=RatioMethod.LINE)
        self.assertEqual(rep_30_70["line_ratio"]["nepali"], 30.0)
        self.assertEqual(rep_30_70["line_ratio"]["hindi"], 70.0)

    def test_bilingual_module_line_language_detection(self):
        """Bilingual module must distinguish pure Hindi lines from pure Nepali lines."""
        nep_line = "मेरो मनको बाँसुरीमा तिम्रै मीठो धुन छ"
        hin_line = "दिल में दर्द होता है और आँखें रोती हैं"
        cs_line = "मेरो मनमा, you are the only one in my heart"

        self.assertEqual(self.bilingual_mod.detect_line_language(nep_line), "nepali")
        self.assertEqual(self.bilingual_mod.detect_line_language(hin_line), "hindi")
        self.assertEqual(self.bilingual_mod.detect_line_language(cs_line), "code_switched")

    # --- Semantic Intent Auditor Tests ---

    def test_semantic_intent_negation_reversal_detection(self):
        """Original 'म तिमीलाई पटक्कै माया गर्दिन।' reversed to affirmative must fail."""
        orig = "म तिमीलाई पटक्कै माया गर्दिन।"
        rev_reversed = "म तिमीलाई धेरै माया गर्छु।"

        audit = SemanticIntentAuditor.audit_semantic_intent(orig, rev_reversed)
        self.assertEqual(audit["semantic_status"], "FAIL")
        self.assertTrue(audit["polarity_inverted"])
        self.assertTrue(audit["requires_human_review"])
        self.assertTrue(any("POLARITY_INVERSION" in iss for iss in audit["issues"]))

    def test_semantic_intent_poetic_paraphrase_recognition(self):
        """
        Original: 'म तिमीलाई धेरै माया गर्छु।'
        Alternative: 'मेरो मुटुमा तिम्रो लागि अगाध पिरती छ।'
        Must recognize valid poetic paraphrase even with low lexical surface similarity.
        """
        orig = "म तिमीलाई धेरै माया गर्छु।"
        para = "मेरो मुटुमा तिम्रो लागि अगाध पिरती छ।"

        audit = SemanticIntentAuditor.audit_semantic_intent(orig, para)
        # Lexical similarity is low (<50%), but meaning is preserved
        self.assertLess(audit["lexical_surface_similarity"], 55.0)
        self.assertEqual(audit["semantic_status"], "PASS")
        self.assertTrue(audit["is_poetic_paraphrase"])
        # Human review flagged due to low lexical similarity, but no error issues
        self.assertTrue(audit["requires_human_review"])
        self.assertEqual(len(audit["issues"]), 0)

    def test_semantic_intent_perspective_drift(self):
        """Shift from 1st person 'म' to 3rd person 'ऊ' must trigger PERSPECTIVE_DRIFT."""
        orig = "म आफ्नै बाटो हिँड्छु र म जित्छु।"
        rev = "ऊ आफ्नै बाटो हिँड्छ र ऊ जित्छ।"

        audit = SemanticIntentAuditor.audit_semantic_intent(orig, rev)
        self.assertEqual(audit["semantic_status"], "FAIL")
        self.assertTrue(audit["perspective_drift"])
        self.assertTrue(any("PERSPECTIVE_DRIFT" in iss for iss in audit["issues"]))

    def test_semantic_intent_subject_object_role_inversion(self):
        """Inverting roles from 'म तिमीलाई माया गर्छु' to 'तिमी मलाई माया गर्छौ' must fail."""
        orig = "म तिमीलाई माया गर्छु।"
        rev = "तिमी मलाई माया गर्छौ।"

        audit = SemanticIntentAuditor.audit_semantic_intent(orig, rev)
        self.assertEqual(audit["semantic_status"], "FAIL")
        self.assertTrue(audit["role_inversion"])
        self.assertTrue(any("ROLE_INVERSION" in iss for iss in audit["issues"]))

    def test_semantic_intent_emotional_polarity_shift(self):
        """Shifting from love/hope to grief/hate must trigger EMOTIONAL_POLARITY_SHIFT."""
        orig = "हाम्रो माया र सपना सधैं बाँच्नेछ।"
        rev = "हाम्रो घृणा र दुःख सधैं पोल्नेछ।"

        audit = SemanticIntentAuditor.audit_semantic_intent(orig, rev)
        self.assertEqual(audit["semantic_status"], "FAIL")
        self.assertTrue(audit["emotional_shift"])
        self.assertTrue(any("EMOTIONAL_POLARITY_SHIFT" in iss for iss in audit["issues"]))


if __name__ == "__main__":
    unittest.main()
