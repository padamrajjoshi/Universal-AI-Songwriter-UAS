"""Nepali Linguistic, Prosodic, and Poetic Module.

Provides Devanagari syllabification (Akshara), Matra calculation (Laghu/Guru),
traditional Nepali Tukbandi (Antya Anupras), folk & modern poetic imagery,
and vocal pronunciation analysis.
"""

from typing import List, Dict, Any, Tuple
import re
import unicodedata
from uas.languages.base import BaseLanguageModule
from uas.core.enums import Genre
from uas.core.models import PronunciationIssue


class NepaliLanguageModule(BaseLanguageModule):
    """Linguistic and prosodic engine for pure Nepali songwriting."""

    @property
    def language_id(self) -> str:
        return "nepali"

    @property
    def display_name(self) -> str:
        return "Nepali (नेपाली)"

    # Unicode constants for Devanagari
    INDEPENDENT_VOWELS = set("अआइईउऊऋएऐओऔअंअः")
    SHORT_VOWELS = set("अइउऋ")
    LONG_VOWELS = set("आईऊएऐओऔ")

    CONSONANTS = set("कखगघङचछजझञटठडढणतथदधनपफबभमयरलवशषसह")
    DEPENDENT_MATRAS = set("ािीुूृेैोौ")
    SHORT_MATRAS = set("िुृ")
    LONG_MATRAS = set("ाीूेैोौ")

    VIRAMA = "्"      # Halant
    ANUSVARA = "ं"    # Shirobindu
    CHANDRABINDU = "ँ"
    VISARGA = "ः"

    # Authentic Nepali Lyrical Imagery by Genre
    GENRE_VOCABULARY = {
        Genre.ROMANTIC: [
            "माया (Maya)", "पिरती (Pirati)", "मुटु (Mutu)", "धड्कन (Dhadkan)",
            "जुनेली रात (Juneli Raat)", "तिर्सना (Tirsana)", "आँखा (Aankha)",
            "मुस्कान (Muskaan)", "चौतारी (Chautari)", "सुसेली (Suseli)",
            "मनको मन्दिर (Manko Mandir)", "बाचा (Baacha)", "सपना (Sapana)"
        ],
        Genre.SAD: [
            "आँसु (Aansu)", "वियोग (Viyog)", "बिछोड (Bichhod)", "पीडा (Peeda)",
            "एक्लोपन (Eklopan)", "अधुरो (Adhuro)", "घाइते मन (Ghaite Man)",
            "विरह (Virah)", "बगर (Bagar)", "हुरी (Huri)", "शून्य (Shoonya)"
        ],
        Genre.FOLK: [
            "डाँडाकाँडा (Dandakanda)", "देउराली (Deurali)", "छहरा (Chhahara)",
            "खोलानाला (Kholanala)", "लालीगुराँस (Laligurans)", "मादलको ताल (Madalko Taal)",
            "बाँसुरीको धुन (Bansuriko Dhun)", "सिमसिमे पानी (Simsime Paani)", "घामछायाँ (Ghamchhaya)"
        ],
        Genre.CINEMATIC: [
            "क्षितिज (Kshitij)", "अन्तहीन (Antaheen)", "कथा (Katha)", "यात्रा (Yaatra)",
            "सङ्घर्ष (Sangharsha)", "गन्तव्य (Gantavya)", "स्पन्दन (Spandan)", "प्रतिध्वनि (Pratidhwani)"
        ],
        Genre.POP: [
            "धड्किन्छ (Dhadkinchha)", "तिमी र म (Timi Ra Ma)", "उड्न मन छ (Udna Man Chha)",
            "नयाँ दिन (Naya Din)", "रङ्गहरू (Rangaharu)", "आवाज (Aawaj)"
        ]
    }

    def _tokenize_aksharas(self, word: str) -> List[Dict[str, Any]]:
        """
        Tokenize a Devanagari word into linguistic syllables (Aksharas).
        Each akshara tracks its characters, vowel weight, and whether it's Laghu or Guru.
        """
        word = unicodedata.normalize("NFC", word.strip())
        if not word:
            return []

        aksharas = []
        i = 0
        n = len(word)

        while i < n:
            ch = word[i]

            # Skip punctuation/spaces
            if ch in " \t\n.,!?;:\"'()[]{}–—":
                i += 1
                continue

            # Case 1: Independent vowel
            if ch in self.INDEPENDENT_VOWELS:
                akshara_text = ch
                i += 1
                # Check for anusvara/chandrabindu/visarga
                nasal = False
                while i < n and word[i] in (self.ANUSVARA, self.CHANDRABINDU, self.VISARGA):
                    akshara_text += word[i]
                    nasal = True
                    i += 1

                is_guru = (ch in self.LONG_VOWELS) or nasal
                aksharas.append({
                    "text": akshara_text,
                    "is_guru": is_guru,
                    "matra": 2 if is_guru else 1,
                    "has_virama": False,
                })
                continue

            # Case 2: Consonant cluster (single consonant or conjuncts formed by virama)
            if ch in self.CONSONANTS:
                akshara_text = ch
                i += 1

                # Consume conjunct components (consonant + virama + consonant ...)
                while i < n and word[i] == self.VIRAMA:
                    akshara_text += word[i]
                    i += 1
                    if i < n and word[i] in self.CONSONANTS:
                        akshara_text += word[i]
                        i += 1
                    else:
                        break

                # Now check for dependent matra
                matra = ""
                if i < n and word[i] in self.DEPENDENT_MATRAS:
                    matra = word[i]
                    akshara_text += matra
                    i += 1

                # Check for anusvara/chandrabindu/visarga
                nasal = False
                while i < n and word[i] in (self.ANUSVARA, self.CHANDRABINDU, self.VISARGA):
                    akshara_text += word[i]
                    nasal = True
                    i += 1

                # Determine weight
                # If terminal virama with no vowel, it attaches to previous or is half
                has_virama = akshara_text.endswith(self.VIRAMA)
                if has_virama:
                    is_guru = False
                    matra_count = 0
                else:
                    if matra:
                        is_guru = (matra in self.LONG_MATRAS) or nasal
                    else:
                        # Inherent short 'a'
                        is_guru = nasal

                    matra_count = 2 if is_guru else 1

                aksharas.append({
                    "text": akshara_text,
                    "is_guru": is_guru,
                    "matra": matra_count,
                    "has_virama": has_virama,
                })
                continue

            # Any other character (numbers or symbols)
            i += 1

        # Prosodic Adjustment rule:
        # A short syllable followed by a conjunct (or syllable starting with virama cluster)
        # becomes Guru (2 matras).
        for k in range(len(aksharas) - 1):
            curr = aksharas[k]
            next_ak = aksharas[k + 1]
            if not curr["is_guru"] and (self.VIRAMA in next_ak["text"] or next_ak.get("has_virama")):
                curr["is_guru"] = True
                curr["matra"] = 2

        # Filter out standalone halant fragments that have 0 matras and attach to previous
        clean_aksharas = []
        for ak in aksharas:
            if ak["matra"] == 0 and clean_aksharas:
                clean_aksharas[-1]["text"] += ak["text"]
                clean_aksharas[-1]["is_guru"] = True
                clean_aksharas[-1]["matra"] = 2
            else:
                clean_aksharas.append(ak)

        return clean_aksharas

    def count_syllables(self, text: str) -> int:
        """Count spoken/sung aksharas in Nepali text."""
        words = self.split_words(text)
        total = 0
        for w in words:
            aksharas = self._tokenize_aksharas(w)
            total += len(aksharas)
        return max(total, 1 if text.strip() else 0)

    def calculate_matras(self, text: str) -> int:
        """Calculate total matras (Laghu=1, Guru=2) according to Chhanda prosody."""
        words = self.split_words(text)
        total_matras = 0
        for w in words:
            aksharas = self._tokenize_aksharas(w)
            for ak in aksharas:
                total_matras += ak["matra"]
        return max(total_matras, 1 if text.strip() else 0)

    def extract_rhyme_ending(self, word: str) -> str:
        """
        Extract the phonetic rhyme key (rime) for Nepali words.
        Normalizes vowel endings (e.g. -आ, -ए, -ी, -ओ, -अन, -आर).
        """
        aksharas = self._tokenize_aksharas(word)
        if not aksharas:
            return word[-3:] if len(word) >= 3 else word

        # Take the last akshara and its vowel characteristics
        last_ak = aksharas[-1]["text"]
        # Strip consonant root if matra exists
        vowel_part = ""
        for ch in reversed(last_ak):
            if ch in self.DEPENDENT_MATRAS or ch in self.INDEPENDENT_VOWELS or ch in (self.ANUSVARA, self.CHANDRABINDU):
                vowel_part = ch + vowel_part
            elif ch in self.CONSONANTS:
                # If there's no matra, the vowel is inherent 'a'
                if not vowel_part:
                    vowel_part = "अ" + ch
                break

        # If previous akshara exists and word is 2+ aksharas, use last 2 akshara sound
        if len(aksharas) >= 2:
            return aksharas[-2]["text"][-2:] + last_ak
        return last_ak

    def check_rhyme(self, word1: str, word2: str) -> Dict[str, Any]:
        """
        Evaluate Tukbandi (Antya Anupras) between two Nepali words.
        Returns rhyme type: 'perfect_tukbandi', 'vowel_assonance', 'consonance', or 'no_rhyme'.
        """
        w1 = self.clean_text(word1).strip()
        w2 = self.clean_text(word2).strip()

        if not w1 or not w2:
            return {"is_rhyme": False, "type": "none", "score": 0.0}

        if w1 == w2:
            return {"is_rhyme": True, "type": "identical_refrain", "score": 100.0}

        ak1 = self._tokenize_aksharas(w1)
        ak2 = self._tokenize_aksharas(w2)

        if not ak1 or not ak2:
            return {"is_rhyme": False, "type": "none", "score": 0.0}

        last1 = ak1[-1]["text"]
        last2 = ak2[-1]["text"]

        # 1. Exact match on final akshara (e.g. माया / छाया, तारा / सहारा)
        if last1 == last2:
            score = 95.0
            # If 2 syllables match (e.g. भाकैमा / आँखैमा)
            if len(ak1) >= 2 and len(ak2) >= 2 and ak1[-2]["text"][-1] == ak2[-2]["text"][-1]:
                score = 100.0
            return {
                "is_rhyme": True,
                "type": "perfect_tukbandi",
                "score": score,
                "shared_rime": last1,
            }

        # 2. Vowel harmony check (both end in 'aa', 'e', 'i', etc.)
        def get_vowel_sign(ak: str) -> str:
            for ch in ak:
                if ch in self.DEPENDENT_MATRAS:
                    return ch
                if ch in self.INDEPENDENT_VOWELS:
                    return ch
            return "अ"  # Inherent short a

        v1 = get_vowel_sign(last1)
        v2 = get_vowel_sign(last2)

        if v1 == v2 and v1 != "अ":
            return {
                "is_rhyme": True,
                "type": "vowel_assonance",
                "score": 80.0,
                "shared_rime": v1,
            }

        return {"is_rhyme": False, "type": "no_rhyme", "score": 20.0}

    def analyze_pronunciation(self, text: str, line_number: int = 1) -> List[PronunciationIssue]:
        """
        Detect singing obstacles in Nepali lyrics:
        - Severe consonant clusters (e.g., ३+ सँयुक्त व्यञ्जन) that trip up vocalists
        - Clashing vowel transitions
        - Unnatural Hindi/Urdu grammatical intrusions in pure Nepali mode
        """
        issues = []
        words = self.split_words(text)

        # Check for harsh multi-consonant clusters
        triple_conjunct_pattern = re.compile(r'[' + "".join(self.CONSONANTS) + r']्[' + "".join(self.CONSONANTS) + r']्[' + "".join(self.CONSONANTS) + r']')
        for word in words:
            if triple_conjunct_pattern.search(word):
                issues.append(PronunciationIssue(
                    line_number=line_number,
                    phrase=word,
                    issue_type="harsh_consonant_cluster",
                    recommended_alternative="Consider a softer melodic synonym (e.g. breaking the conjunct or using tadbhava word)",
                    explanation=f"The word '{word}' contains a triple conjunct cluster that can cause vocal strain or articulation fuzziness at fast tempo."
                ))

        # Check for accidental Hindi grammatical markers in Pure Nepali
        hindi_intrusions = [
            ("दिल", "मुटु (Mutu) or मन (Man)"),
            ("होता", "हुन्छ (Hunchha)"),
            ("करता", "गर्छ (Garchha)"),
            ("क्युँकि", "किनकि (Kinaki)"),
            ("प्यार", "माया (Maya) or पिरती (Pirati)"),
            ("यार", "साथी (Saathi) or मित (Mit)"),
            ("अकेला", "एक्लो (Eklo)"),
        ]
        for hindi_word, nepali_alt in hindi_intrusions:
            for word in words:
                if word == hindi_word:
                    issues.append(PronunciationIssue(
                        line_number=line_number,
                        phrase=word,
                        issue_type="unnatural_language_intrusion",
                        recommended_alternative=nepali_alt,
                        explanation=f"'{word}' is a Hindi word. In Pure Nepali songwriting, use '{nepali_alt}' to maintain cultural authenticity."
                    ))

        return issues

    def get_poetic_vocabulary(self, genre: Genre) -> List[str]:
        """Fetch curated imagery for authentic Nepali genres."""
        return self.GENRE_VOCABULARY.get(genre, self.GENRE_VOCABULARY[Genre.ROMANTIC])
