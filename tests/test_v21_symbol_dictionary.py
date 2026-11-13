"""Tests for Unified Symbol Dictionary in UAS v2.1."""

import unittest
from uas.notation.models import NotationSystem
from uas.notation.dictionary import UnifiedSymbolDictionary, SymbolDefinition


class TestUnifiedSymbolDictionary(unittest.TestCase):

    def setUp(self):
        self.dict = UnifiedSymbolDictionary()

    def test_lookup_bhatkhande_symbols(self):
        komal = self.dict.lookup("_", NotationSystem.BHATKHANDE)
        self.assertTrue(len(komal) >= 1)
        self.assertEqual(komal[0].official_name, "Komal Swara Underline (कोमल स्वर रेखा)")
        self.assertIn("Sa or Pa", komal[0].validation_rules[0])

    def test_disambiguation_dot_symbol(self):
        # Dot '.' exists in both Bhatkhande (Mandra saptak) and Western (Staccato)
        bhat_dot = self.dict.disambiguate(".", NotationSystem.BHATKHANDE)
        west_dot = self.dict.disambiguate(".", NotationSystem.WESTERN)

        self.assertIsNotNone(bhat_dot)
        self.assertIsNotNone(west_dot)
        self.assertIn("Mandra Saptak", bhat_dot.official_name)
        self.assertIn("Staccato", west_dot.official_name)

    def test_vocal_symbol_registration(self):
        breath = self.dict.lookup("[BREATH]", NotationSystem.VOCAL_PERFORMANCE)
        self.assertTrue(len(breath) >= 1)
        self.assertEqual(breath[0].notation_system, NotationSystem.VOCAL_PERFORMANCE)

        belt = self.dict.lookup("[BELT]", NotationSystem.VOCAL_PERFORMANCE)
        self.assertTrue(len(belt) >= 1)
        self.assertIn("passaggio", belt[0].musical_meaning)

    def test_paluskar_symbols(self):
        pal_sam = self.dict.disambiguate("1", NotationSystem.PALUSKAR)
        self.assertIsNotNone(pal_sam)
        self.assertIn("Paluskar Sam", pal_sam.official_name)

        pal_plus = self.dict.disambiguate("+", NotationSystem.PALUSKAR)
        self.assertIsNotNone(pal_plus)
        self.assertIn("Quarter-Matra", pal_plus.official_name)


if __name__ == "__main__":
    unittest.main()
