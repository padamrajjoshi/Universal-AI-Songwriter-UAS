"""UAS v2.3 Pillar 1: Language Accuracy Benchmark Suite.

Validates:
1. 70/30, 50/50, and 30/70 bilingual test datasets.
2. Pure Nepali and pure Hindi datasets.
3. Ambiguous shared-word contextual resolution.
4. Native-speaker review dataset.
5. Detection of false positives and false negatives.
"""

import unittest
from uas.languages.ratio import LanguageRatioValidator, RatioMethod
from uas.languages.grammar import GrammarAgreementValidator
from uas.languages.nepali import NepaliLanguageModule
from uas.languages.hindi import HindiLanguageModule


class TestLanguageAccuracyV23(unittest.TestCase):

    def setUp(self):
        self.val = LanguageRatioValidator(primary_preference="nepali")
        self.grammar = GrammarAgreementValidator()
        self.nepali_mod = NepaliLanguageModule()
        self.hindi_mod = HindiLanguageModule()

    def test_70_30_bilingual_dataset(self):
        """Verify exact 70% Nepali / 30% Hindi ratio resolution."""
        # 7 Nepali lines (70%), 3 Hindi lines (30%)
        lines = [
            # Nepali (7 lines)
            "खाली पेट चिसो भुइँ कोठाभित्र निसासिएको धुवाँ",
            "खल्ती रित्तो आँखा रातो आँसुको बगेन यहाँ कुवा",
            "छातीभित्र सपना थियो त्यो पहाडको आगोभन्दा ठूलो",
            "अचानोको चोट सहेर खुकुरीको धार बनेको म",
            "अन्धकारको गल्लीभित्र आफ्नै बाटो खनेको म",
            "सपना बेच्ने बजारमा स्वाभिमान मैले बचाइराखें",
            "कलम मेरो हतियार पानामा हिसाब लेख्छु",
            # Hindi (3 lines)
            "मतलब की बस्ती थी हर चेहरा यहाँ नक़ाब ओढ़े था",
            "जिसपे किया था यक़ीन उसी ने पीठ में खंजर घोपा था",
            "वक़्त ने सिखाया मुझे खामोशी से वार करना"
        ]
        text = "\n".join(lines)
        res = self.val.validate_ratio(text, method=RatioMethod.LINE)
        self.assertEqual(res["line_counts"]["nepali"], 7)
        self.assertEqual(res["line_counts"]["hindi"], 3)
        self.assertEqual(res["nepali_percentage"], 70.0)
        self.assertEqual(res["hindi_percentage"], 30.0)

    def test_50_50_bilingual_dataset(self):
        """Verify balanced 50% Nepali / 50% Hindi ratio resolution."""
        lines = [
            "मेरो माया मुटुमा सधैंभरि रहन्छ",
            "तिमी बिना यो मन कहिल्यै बस्दैन",
            "दिल में दर्द होता है जब तुम नहीं होते",
            "हम तो आशिक़ हैं तुम्हारी यादों के"
        ]
        text = "\n".join(lines)
        res = self.val.validate_ratio(text, method=RatioMethod.LINE)
        self.assertEqual(res["nepali_percentage"], 50.0)
        self.assertEqual(res["hindi_percentage"], 50.0)

    def test_30_70_bilingual_dataset(self):
        """Verify inverted 30% Nepali / 70% Hindi ratio resolution."""
        lines = [
            # Nepali (3 lines)
            "मेरो माया मुटुमा सधैंभरि रहन्छ",
            "तिमी बिना यो मन कहिल्यै बस्दैन",
            "पहाडको हावासँगै सुस्तरी ब्युँझिएँ म",
            # Hindi (7 lines)
            "मतलब की बस्ती थी हर चेहरा यहाँ नक़ाब ओढ़े था",
            "जिसपे किया था यक़ीन उसी ने पीठ में खंजर घोपा था",
            "वक़्त ने सिखाया मुझे खामोशी से वार करना",
            "भीड़ के तमाशे में कभी खुद को न लाचार करना",
            "हम वो नहीं जो हवा के रुख से बदल जाएँ",
            "सौदा नहीं होता यहाँ ज़मीर का बाज़ारों में",
            "नाम मेरा गूँजेगा एक दिन इन हज़ारों में"
        ]
        text = "\n".join(lines)
        res = self.val.validate_ratio(text, method=RatioMethod.LINE)
        self.assertEqual(res["line_counts"]["nepali"], 3)
        self.assertEqual(res["line_counts"]["hindi"], 7)
        self.assertEqual(res["nepali_percentage"], 30.0)
        self.assertEqual(res["hindi_percentage"], 70.0)

    def test_pure_nepali_and_pure_hindi_datasets(self):
        """Verify 100% purity detection on mono-lingual inputs."""
        nepali_pure = "कुहिरोको पर्दा च्यातेर बिहानी हाँस्यो\nनिदाएको डाँडामा फेरि घामको किरण खस्यो"
        res_nep = self.val.validate_ratio(nepali_pure, method=RatioMethod.WORD)
        self.assertEqual(res_nep["nepali_percentage"], 100.0)
        self.assertEqual(res_nep["hindi_percentage"], 0.0)

        hindi_pure = "दिल से जो बात निकलती है असर रखती है\nपर नहीं ताक़त-ए-परवाज़ मगर रखती है"
        val_hin = LanguageRatioValidator(primary_preference="hindi")
        res_hin = val_hin.validate_ratio(hindi_pure, method=RatioMethod.LINE)
        self.assertEqual(res_hin["hindi_percentage"], 100.0)
        self.assertEqual(res_hin["nepali_percentage"], 0.0)

    def test_shared_ambiguous_vocabulary_resolution(self):
        """Ensure shared words (रात, दिन, मन, घर) do not trigger false language shifts."""
        shared_text = "रात र दिन मनमा घरको याद आउँछ"
        # In Nepali context with 'र', 'मा', 'को', 'आउँछ'
        res = self.val.validate_ratio(shared_text, method=RatioMethod.WORD)
        self.assertEqual(res["nepali_percentage"], 100.0)
        self.assertEqual(res["hindi_percentage"], 0.0)

    def test_native_speaker_grammar_and_agreement(self):
        """Validate nuanced subject-verb and gender concord."""
        # Nepali 1st person agreement: म गएँ (Correct) vs म गयो (Colloquial error)
        valid_nep = "म आफ्नो घर गएँ र मीठो खाना खाएँ"
        rep_nep = self.grammar.validate_lyrics(valid_nep, language="nepali")
        self.assertEqual(rep_nep["error_count"], 0)

        invalid_nep = "म आफ्नो घर गयो र तिमी जान्छ"
        rep_inv = self.grammar.validate_lyrics(invalid_nep, language="nepali")
        self.assertGreaterEqual(rep_inv["error_count"], 1)

        # Hindi feminine gender: रात आई (Correct) vs रात आया (Gender violation)
        valid_hin = "काली रात आई और चाँद निकला"
        rep_hin = self.grammar.validate_lyrics(valid_hin, language="hindi")
        self.assertEqual(rep_hin["error_count"], 0)

        invalid_hin = "काली रात आया और चाँद निकली"
        rep_hinv = self.grammar.validate_lyrics(invalid_hin, language="hindi")
        self.assertGreaterEqual(rep_hinv["error_count"], 2)


if __name__ == "__main__":
    unittest.main()
