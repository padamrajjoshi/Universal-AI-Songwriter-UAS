"""Unit tests for UAS v2.2 Rap Flow, Multisyllabic Rhymes, and Rap Performance."""

import unittest
from uas.rap.genres import RAP_GENRES, get_rap_genre_profile
from uas.rap.flow import RapFlowAnalyzer
from uas.rap.rhymes import MultisyllabicRapRhymeEngine
from uas.rap.performance import RapPerformanceDirector


class TestRapFlowAndRhymes(unittest.TestCase):

    def setUp(self):
        self.flow_analyzer = RapFlowAnalyzer()
        self.rhyme_engine = MultisyllabicRapRhymeEngine()
        self.performance_director = RapPerformanceDirector()

    def test_rap_genres_catalog(self):
        self.assertEqual(len(RAP_GENRES), 12)
        boom_bap = get_rap_genre_profile("boom_bap")
        self.assertEqual(boom_bap.default_bpm, 90)
        self.assertIn("16th-note", boom_bap.pocket_style)
        trap = get_rap_genre_profile("trap")
        self.assertEqual(trap.default_bpm, 140)

    def test_rap_flow_analysis_boom_bap(self):
        bars = [
            "खाली पेट, चिसो भुइँ, कोठाभित्र निसासिएको धुवाँ",
            "खल्ती रित्तो, आँखा रातो, आँसुको बगेन यहाँ कुवा",
            "छातीभित्र सपना थियो त्यो पहाडको आगोभन्दा ठूलो",
            "गर्दिश आयो, साथी भागे, जसरी हावाले उडाउँछ धुलो"
        ]
        res = self.flow_analyzer.analyze_verse_flow(bars, bpm=92, genre_key="boom_bap")
        self.assertEqual(res["total_bars"], 4)
        self.assertEqual(res["bpm"], 92)
        self.assertGreater(res["average_syllables_per_bar"], 10.0)
        self.assertTrue(len(res["bar_analyses"]) == 4)
        # Check that cadence type is identified
        self.assertTrue(any("pocket" in b["cadence_type"].lower() or "16th" in b["cadence_type"].lower() for b in res["bar_analyses"]))

    def test_multisyllabic_rhyme_detection(self):
        lines = [
            "छातीभित्र सपना थियो त्यो पहाडको आगोभन्दा ठूलो",
            "गर्दिश आयो, साथी भागे, जसरी हावाले उडाउँछ धुलो"
        ]
        res = self.rhyme_engine.analyze_rap_rhymes(lines)
        self.assertGreaterEqual(res["end_rhymes_found"], 1)
        self.assertGreaterEqual(res["multisyllabic_chains_count"], 1)
        # 'ठूलो' and 'धुलो' share 2-syllable tail sound
        self.assertTrue(res["end_rhymes"][0]["is_multisyllabic"])

    def test_internal_rhyme_detection(self):
        lines = [
            "खल्ती रित्तो आँखा रातो आँसुको बगेन यहाँ कुवा"
        ]
        # In this line, 'रित्तो' and 'रातो' are internal rhymes
        res = self.rhyme_engine.analyze_rap_rhymes(lines)
        # Check internal rhyme finding
        self.assertTrue(len(res["internal_rhymes"]) >= 1)

    def test_rap_performance_sheet_generation(self):
        bars = [
            "अचानोले चोट सह्यो, तब खुकुरीमा त्यो धार आयो",
            "सौदा अगर ज़मीर का हो, तो हम किसी बाज़ार में बिके नहीं"
        ]
        sheet = self.performance_director.generate_performance_sheet(bars, language="nepali")
        self.assertEqual(len(sheet), 2)
        self.assertIn("vocal_intensity", sheet[0])
        self.assertIn("ad_lib", sheet[0])
        self.assertIn("breath_cue", sheet[0])
        self.assertTrue(sheet[0]["annotated_line"].endswith(sheet[0]["ad_lib"]))


if __name__ == "__main__":
    unittest.main()
