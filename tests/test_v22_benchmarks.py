"""UAS v2.2 Real-World Songwriting Benchmark & Stress Test Suite.

Automated benchmark tests evaluating real-world songwriting quality,
linguistic naturalness, rap flow pockets, semantic preservation limits,
and hook memorability across Nepali and Hindi music production.
"""

import unittest
from difflib import SequenceMatcher

from uas.languages.nepali import NepaliLanguageModule
from uas.languages.hindi import HindiLanguageModule
from uas.languages.grammar import GrammarAgreementValidator
from uas.languages.ratio import LanguageRatioValidator, RatioMethod
from uas.languages.roman import RomanTransliterationEngine
from uas.intelligence.prosody import AdvancedProsodyEngine
from uas.rap.flow import RapFlowAnalyzer
from uas.rap.rhymes import MultisyllabicRapRhymeEngine
from uas.vocal.singability import VocalSingabilityEngine, VocalPersona
from uas.workflow.meaning import MeaningPreservationEngine, EditingLevel
from uas.workflow.mukhada import MukhadaStudio
from uas.quality.qc_engine import UnifiedQualityControlEngine


class TestRealWorldBenchmarks(unittest.TestCase):

    def setUp(self):
        self.nepali_mod = NepaliLanguageModule()
        self.hindi_mod = HindiLanguageModule()
        self.grammar_val = GrammarAgreementValidator()
        self.ratio_val = LanguageRatioValidator(primary_preference="nepali")
        self.roman_eng = RomanTransliterationEngine()
        self.prosody_eng = AdvancedProsodyEngine()
        self.flow_analyzer = RapFlowAnalyzer()
        self.rhyme_analyzer = MultisyllabicRapRhymeEngine()
        self.vocal_engine = VocalSingabilityEngine()
        self.meaning_engine = MeaningPreservationEngine()
        self.mukhada_studio = MukhadaStudio()
        self.qc_engine = UnifiedQualityControlEngine()

    def test_pure_literary_nepali_song_metrics(self):
        """Test 1: Verify grammar, ratio, and vocabulary of a complete pure Nepali song."""
        song_lines = [
            "कुहिरोको पर्दा च्यातेर बिहानी हाँस्यो",
            "निदाएको डाँडामा फेरि घामको किरण खस्यो",
            "छातीभित्र दबेको त्यो पुरानो मीठो धुन",
            "शिशिरको हावासँगै सुस्तरी फेरि ब्युँझियो",
            "पहेँला पातहरू खस्दा सम्झनाको पात हल्लियो",
            "बगेको खोलासँगै बितेको दिनको बात चल्यो",
            "क्षितिजको छेउमा उभिएर हेरें टाढासम्म",
            "बाटो त उही थियो तर पाइला एक्लै पर्यो"
        ]
        text = "\n".join(song_lines)

        # 1. Grammar validation (0 errors)
        g_report = self.grammar_val.validate_lyrics(text, language="nepali")
        self.assertEqual(g_report["status"], "PASS")
        self.assertEqual(g_report["error_count"], 0)

        # 2. Pure Nepali language ratio (100% Nepali, 0% Hindi)
        r_report = self.ratio_val.validate_ratio(text, method=RatioMethod.WORD)
        self.assertEqual(r_report["nepali_percentage"], 100.0)
        self.assertEqual(r_report["hindi_percentage"], 0.0)

        # 3. No Hindi intrusions detected
        intrusions = []
        for line in song_lines:
            issues = self.nepali_mod.analyze_pronunciation(line)
            intrusions.extend([i.phrase for i in issues if "Hindi" in i.issue])
        self.assertEqual(len(intrusions), 0)

    def test_nepali_hindi_rap_40_bars_ratio_and_flow(self):
        """Test 2: Verify 40-bar Boom Bap rap flow, cadence, and multisyllabics."""
        bars = [
            # Verse 1 (16 bars)
            "खाली पेट चिसो भुइँ कोठाभित्र निसासिएको धुवाँ",
            "खल्ती रित्तो आँखा रातो आँसुको बगेन यहाँ कुवा",
            "छातीभित्र सपना थियो त्यो पहाडको आगोभन्दा ठूलो",
            "गर्दिश आयो साथी भागे जसरी हावाले उडाउँछ धुलो",
            "मतलब की बस्ती थी हर चेहरा यहाँ नक़ाब ओढ़े था",
            "जिसपे किया था यक़ीन उसी ने पीठ में खंजर घोपा था",
            "अचानोको चोट सहेर खुकुरीको धार बनेको म",
            "अन्धकारको गल्लीभित्र आफ्नै बाटो खनेको म",
            "सपना बेच्ने बजारमा स्वाभिमान मैले बचाइराखें",
            "काँडा बिझाउने बाटोमा पनि आत्मविश्वास सजाइराखें",
            "वक़्त ने सिखाया मुझे खामोशी से वार करना",
            "भीड़ के तमाशे में कभी खुद को न लाचार करना",
            "पसिनाको मूल्य बुझें मागेर त केही मिल्दैन",
            "हिम्मतको जरा भएपछि कुनै आँधीले हल्लाउँदैन",
            "कलम मेरो हतियार पानामा हिसाब लेख्छु",
            "अभावको यो माटोमा विजयको बिहान देख्छु",
            # Hook (8 bars)
            "खरानीको थुप्रोभित्र ब्युँझिएको अंगार म",
            "हुरीसँग जुधेर उभिएको हिमालको चट्टान म",
            "कसैको दयामा बाँचेको होइन पसिनाले भरें पेट",
            "शिर ठाडो राखेर हिँडेको तिरेको छु सारा रेट",
            "हम वो नहीं जो हवा के रुख से बदल जाएँ",
            "आग का दरिया भी हो तो हँस के निकल जाएँ",
            "शून्यबाट सुरु भयो शिखरमा पुग्छ यो यात्रा",
            "आफ्नै नाम लेख्नेछु जित्नेछु सारा मात्रा",
            # Verse 2 (16 bars)
            "सडकबाट उठेको आवाज अब स्टुडियोमा थर्किन्छ",
            "हेप्नेहरूको नजर अब लाजले भुइँतिर फर्किन्छ",
            "हिजो सम्म बाटो छेक्ने आज हात मिलाउन आउँछन्",
            "सस्तो प्रशंसा बाँडेर आफ्नै फाइदा उठाउन चाहन्छन्",
            "सौदा नहीं होता यहाँ ज़मीर का बाज़ारों में",
            "नाम मेरा गूँजेगा एक दिन इन हज़ारों में",
            "काठमाडौंको गल्लीदेखि दिल्लीसम्मको यो ताल",
            "शब्द मेरो गोली जस्तै बन्दूक बिनाको कमाल",
            "झुटो सम्बन्धको पर्दा च्यातेर अघि बढें",
            "आफ्नै दममा उभिएर सङ्घर्षको पहाड चढें",
            "ज़िंदगी ने जितने भी जख्म दिए सब हथियार बने",
            "काफ़िले हमारे अब खुद ही सरदार बने",
            "कसैको गुलामी गर्ने रगत मेरो नसामा छैन",
            "मेरो यो पहिचान कसैले मेटाउन सक्ने छैन",
            "अन्तिम सास रहेसम्म सत्यको पक्षमा लड्छु",
            "शून्यबाट उठेको म इतिहास आफैं रच्छु"
        ]
        self.assertEqual(len(bars), 40)

        # Rap Flow analysis at 92 BPM Boom Bap
        flow = self.flow_analyzer.analyze_verse_flow(bars, bpm=92, genre_key="boom_bap")
        self.assertTrue(any(g in flow["flow_grade"] for g in ("Standard Functional Flow", "Dynamic Technical Flow")))
        self.assertGreater(flow["average_syllables_per_bar"], 12.0)

        # Multisyllabic and end rhyme check
        rhymes = self.rhyme_analyzer.analyze_rap_rhymes(bars)
        self.assertGreaterEqual(rhymes["end_rhymes_found"], 15)
        self.assertGreaterEqual(rhymes["multisyllabic_chains_count"], 5)

    def test_semantic_preservation_lexical_divergence(self):
        """Test 4: Stress-test SequenceMatcher vs true semantic retention."""
        # Scenario A: Synonym paraphrase (Meaning SAME, Lexical changes)
        orig_a = "म तिमीलाई धेरै माया गर्छु"
        para_a = "मेरो मुटुमा तिम्रो लागि अगाध पिरती छ"
        lex_sim_a = SequenceMatcher(None, orig_a, para_a).ratio() * 100
        # Lexical edit distance drops below 50% despite identical meaning
        self.assertLess(lex_sim_a, 50.0)

        # Scenario B: Negation swap (Meaning INVERTED, Lexical almost same)
        orig_b = "म तिमीलाई धेरै माया गर्छु"
        neg_b = "म तिमीलाई पटक्कै माया गर्दिन"
        lex_sim_b = SequenceMatcher(None, orig_b, neg_b).ratio() * 100
        # Lexical similarity stays falsely high (> 70%) despite meaning inversion
        self.assertGreater(lex_sim_b, 70.0)

        # Scenario E: Perspective swap (1st person -> 3rd person)
        orig_e = "मैले आफ्नो पसिनाले यो साम्राज्य बनाएँ"
        third_e = "उसले आफ्नो पसिनाले यो साम्राज्य बनायो"
        lex_sim_e = SequenceMatcher(None, orig_e, third_e).ratio() * 100
        self.assertGreater(lex_sim_e, 85.0)

    def test_nepali_pronunciation_stress_scenarios(self):
        """Test 5: Stress test conjunct friction and breath hazards."""
        # 1. Smooth line should have low friction
        smooth = "मेरो माया मुटुमा छ"
        fric_smooth = self.prosody_eng.calculate_friction_index(smooth)
        self.assertLess(fric_smooth, 30.0)

        # 2. Harsh Sanskritized conjunct line should have high friction
        harsh = "दृष्टान्तको प्रस्थान र द्वन्द्वको कष्ट"
        fric_harsh = self.prosody_eng.calculate_friction_index(harsh)
        self.assertGreaterEqual(fric_harsh, 80.0)

        # 3. Excessive syllable breath hazard line (>30 syllables without break)
        long_phrase = "काठमाडौँको चिसो सडकमा हिँड्दै गर्दा सम्झिएँ मैले मेरा ती पुराना दिनहरू जब हामी सँगै थियौं"
        sing_report = self.vocal_engine.evaluate_singability(long_phrase, persona=VocalPersona.SOLO)
        self.assertTrue(any("Extended phrase" in w for w in sing_report["warnings"]))

    def test_hook_quality_five_variations(self):
        """Test 7: Benchmark 5 hook variations across quantitative metrics."""
        hooks = [
            # Var 1: Stadium Chant
            ["हामी शून्यबाट उठ्यौं, अब शिखरमा पुग्छौं", "जति हुरी आए पनि हामी कहिल्यै झुक्दैनौं"],
            # Var 2: Melodic Soulful
            ["रातको कालो च्यातेर उदाउँछ घाम", "छातीभित्र बलिरहन्छ मेरो आफ्नै नाम"],
            # Var 3: Boom Bap Punchline
            ["खरानीको थुप्रोभित्र ब्युँझिएको अंगार म", "हुरीसँग जुधेर उभिएको हिमालको चट्टान म"],
            # Var 4: Folk-Rap Fusion
            ["अचानोको चोट सही खुकुरीको धार भयो", "पसिनाको थोपा थोपा मोतीको हार भयो"],
            # Var 5: Minimalist Micro-Hook
            ["शून्य देखि शिखर, हामी झुक्दैनौं", "आगोभित्र हिँड्छौं, कहिल्यै रोकिन्नौं"]
        ]

        scores = []
        for h in hooks:
            m = self.mukhada_studio.evaluate_hook_metrics(h)
            scores.append(m["overall_hook_score"])
            self.assertGreater(m["catchiness_score"], 60.0)
            self.assertGreater(m["singability_score"], 60.0)

        # All 5 variations should score above baseline 75.0
        self.assertTrue(all(s >= 75.0 for s in scores))


if __name__ == "__main__":
    unittest.main()
