"""Hindi Linguistic, Prosodic, and Ghazal/Bollywood Module.

Provides Devanagari syllable counting (Aksharas), Matra analysis (Laghu 1 / Guru 2),
Qafiya and Radeef extraction, Ghazal and Bollywood tukbandi, and Hindustani/Sufi poetic vocabulary.
"""

from typing import List, Dict, Any, Optional
import re
import unicodedata
from uas.languages.base import BaseLanguageModule
from uas.core.enums import Genre
from uas.core.models import PronunciationIssue


class HindiLanguageModule(BaseLanguageModule):
    """Linguistic and prosodic engine for pure Hindi, Bollywood, and Ghazal songwriting."""

    @property
    def language_id(self) -> str:
        return "hindi"

    @property
    def display_name(self) -> str:
        return "Hindi (हिन्दी)"

    # Unicode constants
    INDEPENDENT_VOWELS = set("अआइईउऊऋएऐओऔअंअः")
    SHORT_VOWELS = set("अइउऋ")
    LONG_VOWELS = set("आईऊएऐओऔ")

    CONSONANTS = set("कखगघङचछजझञटठडढणतथदधनपफबभमयरलवशषसहक़ख़ग़ज़ड़ढ़फ़")
    DEPENDENT_MATRAS = set("ािीुूृेैोौ")
    SHORT_MATRAS = set("िुृ")
    LONG_MATRAS = set("ाीूेैोौ")

    VIRAMA = "्"      # Halant
    ANUSVARA = "ं"    # Bindi
    CHANDRABINDU = "ँ"
    VISARGA = "ः"
    NUKTA = "़"

    GENRE_VOCABULARY = {
        Genre.ROMANTIC: [
            "इश्क़ (Ishq)", "मोहब्बत (Mohabbat)", "धड़कन (Dhadkan)", "दीवानगी (Deewangi)",
            "चाँदनी (Chandni)", "रूह (Rooh)", "नैन (Nain)", "सवेरा (Savera)",
            "आफ़रीन (Afreen)", "कायनात (Kainaat)", "खुशबू (Khushboo)", "राब्ता (Raabta)"
        ],
        Genre.GHAZAL: [
            "क़ाफ़िला (Qafila)", "जुस्तजू (Justuju)", "ख़्वाब (Khwaab)", "सोज़ (Soz)",
            "तन्हाई (Tanhaai)", "फ़लक (Falak)", "दामन (Daaman)", "अश्क (Ashk)",
            "साक़ी (Saaqi)", "दीवाना (Deewana)", "महफ़िल (Mehfil)", "बेज़ुबान (Bezubaan)"
        ],
        Genre.SAD: [
            "फ़ासले (Faasle)", "जुदाई (Judaai)", "शिकवा (Shikwa)", "दर्द (Dard)",
            "वीरानी (Veerani)", "अधूरा (Adhoora)", "टूटे ख़्वाब (Toote Khwaab)",
            "तड़प (Tadap)", "ख़ामोशी (Khamoshi)", "आँसू (Aansoo)"
        ],
        Genre.DEVOTIONAL: [
            "भक्ति (Bhakti)", "समर्पण (Samarpan)", "कृपा (Kripa)", "चरण (Charan)",
            "दर्शन (Darshan)", "आनंद (Aanand)", "परमात्मा (Parmatma)", "प्रार्थना (Prarthana)"
        ],
        Genre.CINEMATIC: [
            "मंज़िल (Manzil)", "राही (Raahi)", "तूफ़ान (Toofan)", "परवाज़ (Parwaaz)",
            "हौसला (Hausla)", "तक़दीर (Taqdeer)", "जुनून (Junoon)", "सितारे (Sitaare)"
        ],
        Genre.POP: [
            "रंग (Rang)", "हवा (Hawa)", "दिलरुबा (Dilruba)", "झूम (Jhoom)",
            "धड़क (Dhadak)", "रात भर (Raat Bhar)", "साया (Saaya)", "बेपरवाह (Beparwah)"
        ]
    }

    def _tokenize_aksharas(self, word: str) -> List[Dict[str, Any]]:
        """
        Tokenize Hindi Devanagari text into linguistic syllables (Aksharas)
        and determine Laghu/Guru prosodic weight.
        """
        word = unicodedata.normalize("NFC", word.strip())
        if not word:
            return []

        aksharas = []
        i = 0
        n = len(word)

        while i < n:
            ch = word[i]

            if ch in " \t\n.,!?;:\"'()[]{}–—":
                i += 1
                continue

            # Independent vowel
            if ch in self.INDEPENDENT_VOWELS:
                akshara_text = ch
                i += 1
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

            # Consonant (with optional nukta)
            if ch in self.CONSONANTS:
                akshara_text = ch
                i += 1
                if i < n and word[i] == self.NUKTA:
                    akshara_text += word[i]
                    i += 1

                # Consume conjuncts
                while i < n and word[i] == self.VIRAMA:
                    akshara_text += word[i]
                    i += 1
                    if i < n and word[i] in self.CONSONANTS:
                        akshara_text += word[i]
                        i += 1
                        if i < n and word[i] == self.NUKTA:
                            akshara_text += word[i]
                            i += 1
                    else:
                        break

                matra = ""
                if i < n and word[i] in self.DEPENDENT_MATRAS:
                    matra = word[i]
                    akshara_text += matra
                    i += 1

                nasal = False
                while i < n and word[i] in (self.ANUSVARA, self.CHANDRABINDU, self.VISARGA):
                    akshara_text += word[i]
                    nasal = True
                    i += 1

                has_virama = akshara_text.endswith(self.VIRAMA)
                if has_virama:
                    is_guru = False
                    matra_count = 0
                else:
                    if matra:
                        is_guru = (matra in self.LONG_MATRAS) or nasal
                    else:
                        is_guru = nasal
                    matra_count = 2 if is_guru else 1

                aksharas.append({
                    "text": akshara_text,
                    "is_guru": is_guru,
                    "matra": matra_count,
                    "has_virama": has_virama,
                })
                continue

            i += 1

        # Chhanda rule: Syllable preceding a conjunct becomes Guru
        for k in range(len(aksharas) - 1):
            curr = aksharas[k]
            next_ak = aksharas[k + 1]
            if not curr["is_guru"] and (self.VIRAMA in next_ak["text"] or next_ak.get("has_virama")):
                curr["is_guru"] = True
                curr["matra"] = 2

        # Combine standalone virama fragments
        clean = []
        for ak in aksharas:
            if ak["matra"] == 0 and clean:
                clean[-1]["text"] += ak["text"]
                clean[-1]["is_guru"] = True
                clean[-1]["matra"] = 2
            else:
                clean.append(ak)

        return clean

    def count_syllables(self, text: str) -> int:
        words = self.split_words(text)
        total = 0
        for w in words:
            total += len(self._tokenize_aksharas(w))
        return max(total, 1 if text.strip() else 0)

    def calculate_matras(self, text: str) -> int:
        words = self.split_words(text)
        total_matras = 0
        for w in words:
            aksharas = self._tokenize_aksharas(w)
            for ak in aksharas:
                total_matras += ak["matra"]
        return max(total_matras, 1 if text.strip() else 0)

    def extract_qafiya_and_radeef(self, line1: str, line2: str) -> Tuple[Optional[str], Optional[str]]:
        """
        Identify Ghazal Qafiya (rhyming word) and Radeef (repeating refrain).
        Example:
        Line 1: "दिल से जो बात निकलती है असर रखती है"
        Line 2: "पर नहीं ताक़त-ए-परवाज़ मगर रखती है"
        Radeef = "रखती है"
        Qafiya = ("असर", "मगर")
        """
        w1 = self.split_words(line1)
        w2 = self.split_words(line2)

        if not w1 or not w2:
            return None, None

        # Find matching trailing words (Radeef)
        radeef_words = []
        i = 1
        while i <= min(len(w1), len(w2)):
            if w1[-i] == w2[-i]:
                radeef_words.insert(0, w1[-i])
                i += 1
            else:
                break

        radeef = " ".join(radeef_words) if radeef_words else None

        # The word immediately preceding the Radeef is the Qafiya candidate
        idx1 = len(w1) - len(radeef_words) - 1
        idx2 = len(w2) - len(radeef_words) - 1

        if idx1 >= 0 and idx2 >= 0:
            qafiya_pair = f"{w1[idx1]} / {w2[idx2]}"
            return qafiya_pair, radeef

        return None, radeef

    def extract_rhyme_ending(self, word: str) -> str:
        aksharas = self._tokenize_aksharas(word)
        if not aksharas:
            return word[-3:] if len(word) >= 3 else word
        last_ak = aksharas[-1]["text"]
        if len(aksharas) >= 2:
            return aksharas[-2]["text"][-2:] + last_ak
        return last_ak

    def check_rhyme(self, word1: str, word2: str) -> Dict[str, Any]:
        w1 = self.clean_text(word1).strip()
        w2 = self.clean_text(word2).strip()

        if not w1 or not w2:
            return {"is_rhyme": False, "type": "none", "score": 0.0}

        if w1 == w2:
            return {"is_rhyme": True, "type": "radeef_refrain", "score": 100.0}

        ak1 = self._tokenize_aksharas(w1)
        ak2 = self._tokenize_aksharas(w2)

        if not ak1 or not ak2:
            return {"is_rhyme": False, "type": "none", "score": 0.0}

        last1 = ak1[-1]["text"]
        last2 = ak2[-1]["text"]

        if last1 == last2:
            score = 95.0
            if len(ak1) >= 2 and len(ak2) >= 2 and ak1[-2]["text"][-1] == ak2[-2]["text"][-1]:
                score = 100.0
            return {
                "is_rhyme": True,
                "type": "perfect_tukbandi_qafiya",
                "score": score,
                "shared_rime": last1,
            }

        # Vowel assonance check
        def get_vowel_sign(ak: str) -> str:
            for ch in ak:
                if ch in self.DEPENDENT_MATRAS or ch in self.INDEPENDENT_VOWELS:
                    return ch
            return "अ"

        v1 = get_vowel_sign(last1)
        v2 = get_vowel_sign(last2)

        if v1 == v2 and v1 != "अ":
            return {
                "is_rhyme": True,
                "type": "qafiya_assonance",
                "score": 80.0,
                "shared_rime": v1,
            }

        return {"is_rhyme": False, "type": "no_rhyme", "score": 20.0}

    def analyze_pronunciation(self, text: str, line_number: int = 1) -> List[PronunciationIssue]:
        issues = []
        words = self.split_words(text)

        # Detect excessive consonant clusters
        cluster_pattern = re.compile(r'[' + "".join(self.CONSONANTS) + r']्[' + "".join(self.CONSONANTS) + r']्[' + "".join(self.CONSONANTS) + r']')
        for word in words:
            if cluster_pattern.search(word):
                issues.append(PronunciationIssue(
                    line_number=line_number,
                    phrase=word,
                    issue_type="harsh_consonant_cluster",
                    recommended_alternative="Use a melodically softer Hindustani equivalent with fewer joined consonants",
                    explanation=f"'{word}' has multiple joined consonants that can sound harsh or clipped when sung legato."
                ))

        return issues

    def get_poetic_vocabulary(self, genre: Genre) -> List[str]:
        return self.GENRE_VOCABULARY.get(genre, self.GENRE_VOCABULARY[Genre.ROMANTIC])
