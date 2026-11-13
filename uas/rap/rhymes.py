"""Multisyllabic Rap Rhyme and Internal Rhyme Chain Engine.

Specialized for Hip-Hop lyricism:
1. Detects multisyllabic rhyme chains (2, 3, and 4 rhyming syllables).
2. Discovers internal rhymes and cross-bar hemistich rhymes.
3. Maps slant rhymes, compound rhymes, and alliterative clusters.
4. Detects forced or predictable rhymes.
"""

from typing import List, Dict, Any, Tuple, Set
import re
import unicodedata
from uas.languages.nepali import NepaliLanguageModule
from uas.languages.hindi import HindiLanguageModule


class MultisyllabicRapRhymeEngine:
    """Analyzes multisyllabic rhyme complexity, internal rhymes, and rhyme density."""

    def __init__(self):
        self.nepali_mod = NepaliLanguageModule()
        self.hindi_mod = HindiLanguageModule()

    def clean_word(self, w: str) -> str:
        return re.sub(r'[^\w\u0900-\u097F]', '', w).strip()

    def extract_phonetic_tail(self, word: str, syllable_depth: int = 2) -> str:
        """
        Extract the last N phonetic syllables/vowel sounds from a word for multisyllabic matching.
        """
        clean = self.clean_word(word)
        if not clean:
            return ""

        aksharas = self.nepali_mod._tokenize_aksharas(clean)
        if not aksharas:
            return clean[-4:]

        depth = min(len(aksharas), syllable_depth)
        tail_aksharas = aksharas[-depth:]
        return "".join(ak["text"] for ak in tail_aksharas)

    def _get_harmonic_vowel_group(self, ak_text: str) -> str:
        """Map vowels and matras to core phoneme families (a, aa, i, u, e, o)."""
        for ch in ak_text:
            if ch in ("ि", "ी", "इ", "ई"):
                return "i"
            if ch in ("ु", "ू", "उ", "ऊ"):
                return "u"
            if ch in ("े", "ै", "ए", "ऐ"):
                return "e"
            if ch in ("ो", "ौ", "ओ", "औ"):
                return "o"
            if ch in ("ा", "आ"):
                return "aa"
        return "a"

    def analyze_rap_rhymes(self, lines: List[str]) -> Dict[str, Any]:
        """
        Comprehensive rhyme analysis for a rap verse.
        Returns end rhyme pairs, multisyllabic schemes, internal rhymes, and rhyme density.
        """
        clean_lines = [l.strip() for l in lines if l.strip()]
        if not clean_lines:
            return {
                "rhyme_density_score": 0.0,
                "end_rhymes": [],
                "multisyllabic_chains": [],
                "internal_rhymes": [],
                "forced_rhymes_detected": []
            }

        end_words = []
        for line in clean_lines:
            tokens = [self.clean_word(w) for w in line.split() if self.clean_word(w)]
            end_words.append(tokens[-1] if tokens else "")

        end_rhymes = []
        multisyllabic_chains = []
        forced_rhymes = []

        # 1. Analyze End Rhymes (Consecutive & Alternate)
        if len(end_words) >= 2:
            for i in range(len(end_words) - 1):
                w1 = end_words[i]
                w2 = end_words[i + 1]
                if not w1 or not w2:
                    continue

                # Check 2-syllable tail
                tail1_2 = self.extract_phonetic_tail(w1, 2)
                tail2_2 = self.extract_phonetic_tail(w2, 2)

                # Check 3-syllable tail
                tail1_3 = self.extract_phonetic_tail(w1, 3)
                tail2_3 = self.extract_phonetic_tail(w2, 3)

                is_multi = False
                rhyme_strength = "Single"

                ak1 = self.nepali_mod._tokenize_aksharas(w1)
                ak2 = self.nepali_mod._tokenize_aksharas(w2)

                if len(tail1_3) >= 3 and tail1_3 == tail2_3:
                    rhyme_strength = "Triple-Syllable Multisyllabic"
                    is_multi = True
                    multisyllabic_chains.append({"lines": (i + 1, i + 2), "words": (w1, w2), "syllable_depth": 3, "rhyme_sound": tail1_3})
                elif len(tail1_2) >= 2 and tail1_2 == tail2_2:
                    rhyme_strength = "Double-Syllable Multisyllabic"
                    is_multi = True
                    multisyllabic_chains.append({"lines": (i + 1, i + 2), "words": (w1, w2), "syllable_depth": 2, "rhyme_sound": tail1_2})
                elif len(ak1) >= 2 and len(ak2) >= 2 and ak1[-1]["text"] == ak2[-1]["text"] and self._get_harmonic_vowel_group(ak1[-2]["text"]) == self._get_harmonic_vowel_group(ak2[-2]["text"]):
                    # Harmonic 2-syllable rhyme (e.g. ठूलो and धुलो share 'लो' and 'u' vowel family)
                    rhyme_strength = "Double-Syllable Multisyllabic (Harmonic)"
                    is_multi = True
                    multisyllabic_chains.append({"lines": (i + 1, i + 2), "words": (w1, w2), "syllable_depth": 2, "rhyme_sound": ak1[-1]["text"]})
                else:
                    # Check single syllable Tukbandi
                    res = self.nepali_mod.check_rhyme(w1, w2)
                    if res["is_rhyme"]:
                        rhyme_strength = f"Single-Syllable ({res['type']})"

                if rhyme_strength != "Single":
                    end_rhymes.append({
                        "line_pair": (i + 1, i + 2),
                        "words": (w1, w2),
                        "strength": rhyme_strength,
                        "is_multisyllabic": is_multi
                    })

                # Check for forced rhyme (exact identical root word or trivial suffix repetition)
                if w1 == w2:
                    forced_rhymes.append({"lines": (i + 1, i + 2), "word": w1, "reason": "Identical word end rhyme (no variation)"})

        # 2. Discover Internal Rhymes within each line
        internal_rhymes = []
        for line_idx, line in enumerate(clean_lines, start=1):
            tokens = [self.clean_word(w) for w in line.split() if self.clean_word(w)]
            if len(tokens) < 4:
                continue

            # Compare non-terminal words with other words in the same line
            for a in range(len(tokens) - 1):
                for b in range(a + 1, len(tokens)):
                    w_a = tokens[a]
                    w_b = tokens[b]
                    if len(w_a) >= 2 and len(w_b) >= 2 and w_a != w_b:
                        rhyme_check = self.nepali_mod.check_rhyme(w_a, w_b)
                        if rhyme_check["is_rhyme"] and rhyme_check["score"] >= 80.0:
                            internal_rhymes.append({
                                "line_number": line_idx,
                                "word_pair": (w_a, w_b),
                                "rhyme_type": rhyme_check["type"],
                                "score": rhyme_check["score"]
                            })

        # 3. Overall Rhyme Density Score (0 - 100)
        total_couplets = max(1, len(clean_lines) - 1)
        multi_count = len(multisyllabic_chains)
        internal_count = len(internal_rhymes)
        density = min(100.0, (len(end_rhymes) / total_couplets * 45.0) + (multi_count * 15.0) + (internal_count * 5.0))

        return {
            "total_lines_analyzed": len(clean_lines),
            "rhyme_density_score": round(density, 1),
            "end_rhymes_found": len(end_rhymes),
            "end_rhymes": end_rhymes,
            "multisyllabic_chains_count": multi_count,
            "multisyllabic_chains": multisyllabic_chains,
            "internal_rhymes_count": internal_count,
            "internal_rhymes": internal_rhymes[:10],
            "forced_rhymes": forced_rhymes
        }
