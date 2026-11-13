"""Advanced Rhyming Intelligence for Universal AI Songwriter.

Supports end rhymes, internal rhymes, multisyllabic rhymes,
slant rhymes, assonance, Tukbandi, and Ghazal Qafiya/Radeef detection.
"""

from typing import List, Dict, Any, Optional
import re
from uas.languages import get_language_module
from uas.core.enums import LanguageMode
from uas.core.models import RhymeAnalysisResult


class RhymeEngine:
    """Rhyming intelligence engine supporting multilingual rhyme schemes."""

    # Built-in high-quality lyrical rhyming families for instant songwriting assistance
    NEPALI_RHYME_FAMILIES = {
        "आ (aa)": ["माया (Maya)", "छाया (Chhaya)", "काया (Kaaya)", "तारा (Taara)", "सहारा (Sahara)", "धारा (Dhaara)", "भाका (Bhaaka)", "आँखा (Aankha)"],
        "ई (ee)": ["जुनेली (Juneli)", "सुसेली (Suseli)", "पहेली (Paheli)", "बोली (Boli)", "डोली (Doli)", "खोली (Kholi)", "गीत (Geet)", "मीत (Meet)"],
        "ए (e)": ["सपनीमा (Sapanima)", "विपनीमा (Vipanima)", "आँखैमा (Aankhaima)", "मनैमा (Manaima)", "सम्झेर (Samjhera)", "भुलेर (Bhulera)"],
        "अन (an)": ["मन (Man)", "वन (Wan)", "जीवन (Jeewan)", "धड्कन (Dhadkan)", "सपना (Sapana)", "बिपना (Bipana)"],
        "आत (aat)": ["रात (Raat)", "बात (Baat)", "साथ (Saath)", "हात (Haat)", "प्रभात (Prabhaat)"],
    }

    HINDI_RHYME_FAMILIES = {
        "आना (aana)": ["दीवाना (Deewana)", "फ़साना (Fasaana)", "ज़माना (Zamaana)", "परवाना (Parwaana)", "जाना (Jaana)", "आना (Aana)"],
        "ई (ee)": ["तन्हाई (Tanhaai)", "रुसवाई (Ruswaai)", "जुदाई (Judaai)", "गहराई (Gahraai)", "चाँदनी (Chandni)", "रागिनी (Ragini)"],
        "उल (ool)": ["धूल (Dhool)", "फूल (Phool)", "क़बूल (Qabool)", "फ़िज़ूल (Fizool)", "भूल (Bhool)"],
        "अर (ar)": ["असर (Asar)", "मगर (Magar)", "सफ़र (Safar)", "नज़र (Nazar)", "जिगर (Jigar)", "शहर (Shahar)"],
        "आब (aab)": ["ख़्वाब (Khwaab)", "गुलाब (Gulaab)", "जवाब (Jawaab)", "हिसाब (Hisaab)", "शबाब (Shabaab)"],
    }

    ENGLISH_RHYME_FAMILIES = {
        "ight": ["night", "bright", "light", "sight", "fight", "white", "hold tight", "ignite"],
        "ain": ["rain", "pain", "remain", "chain", "insane", "again", "explain"],
        "ire": ["fire", "desire", "wire", "higher", "aspire"],
        "art": ["heart", "start", "apart", "art", "smart"],
        "ound": ["sound", "found", "ground", "bound", "profound", "around"],
        "own": ["down", "town", "brown", "drown", "crown"],
    }

    def __init__(self, default_language: LanguageMode = LanguageMode.NEPALI):
        self.default_language = default_language

    def find_rhymes_for_word(self, word: str, language_mode: Optional[LanguageMode] = None) -> List[str]:
        """Suggest rich lyrical rhyming alternatives for a given word."""
        lang = language_mode or self.default_language
        module = get_language_module(lang)
        rime = module.extract_rhyme_ending(word)

        results = []
        if lang == LanguageMode.NEPALI:
            for fam, words in self.NEPALI_RHYME_FAMILIES.items():
                for w in words:
                    if module.check_rhyme(word, w)["is_rhyme"] and w.lower() != word.lower():
                        results.append(w)
        elif lang == LanguageMode.HINDI:
            for fam, words in self.HINDI_RHYME_FAMILIES.items():
                for w in words:
                    if module.check_rhyme(word, w)["is_rhyme"] and w.lower() != word.lower():
                        results.append(w)
        else:
            for fam, words in self.ENGLISH_RHYME_FAMILIES.items():
                for w in words:
                    if module.check_rhyme(word, w)["is_rhyme"] and w.lower() != word.lower():
                        results.append(w)

        return results[:8]

    def analyze_stanza_rhymes(
        self,
        lines: List[str],
        language_mode: Optional[LanguageMode] = None
    ) -> RhymeAnalysisResult:
        """Analyze the rhyme scheme and pair quality of a stanza."""
        lang = language_mode or self.default_language
        module = get_language_module(lang)

        clean_lines = [l.strip() for l in lines if l.strip()]
        if len(clean_lines) < 2:
            return RhymeAnalysisResult(
                detected_scheme="Insufficient lines",
                rhyme_pairs=[],
                internal_rhymes=[],
                slant_rhymes=[],
                tukbandi_qafiya_quality=50.0,
                critique="Provide at least 2 lines to analyze rhyming structure.",
                suggestions=[]
            )

        # Extract end words
        end_words = []
        for line in clean_lines:
            words = module.split_words(line)
            end_words.append(words[-1] if words else "")

        # Pairwise end rhyme checks
        rhyme_pairs = []
        slant_rhymes = []
        n = len(end_words)
        rhyme_matrix = [[False] * n for _ in range(n)]

        for i in range(n):
            for j in range(i + 1, n):
                w1, w2 = end_words[i], end_words[j]
                if w1 and w2:
                    check = module.check_rhyme(w1, w2)
                    if check["is_rhyme"]:
                        rhyme_matrix[i][j] = True
                        rhyme_matrix[j][i] = True
                        pair_info = {
                            "lines": (i + 1, j + 1),
                            "words": (w1, w2),
                            "type": check["type"],
                            "score": check.get("score", 90.0),
                        }
                        if "slant" in check["type"] or "assonance" in check["type"]:
                            slant_rhymes.append(pair_info)
                        else:
                            rhyme_pairs.append(pair_info)

        # Detect scheme labels (A, B, C...)
        letters = ["A", "B", "C", "D", "E", "F", "G", "H"]
        assigned = {}
        scheme_list = []
        current_letter_idx = 0

        for i in range(n):
            matched = False
            for prev_idx in range(i):
                if rhyme_matrix[prev_idx][i]:
                    scheme_list.append(assigned[prev_idx])
                    assigned[i] = assigned[prev_idx]
                    matched = True
                    break
            if not matched:
                letter = letters[current_letter_idx % len(letters)]
                assigned[i] = letter
                scheme_list.append(letter)
                current_letter_idx += 1

        detected_scheme = "".join(scheme_list)

        # Ghazal check: in a ghazal, AA BA CA DA
        if len(clean_lines) >= 4 and scheme_list[0] == scheme_list[1] and len(set(scheme_list[1::2])) == 1:
            detected_scheme += " (Ghazal / Qafiya-Radeef Structure)"

        # Check for internal rhymes in each line
        internal_rhymes = []
        for idx, line in enumerate(clean_lines, start=1):
            words = module.split_words(line)
            if len(words) >= 4:
                # check if mid-word rhymes with end-word
                end_w = words[-1]
                for mid_w in words[:-1]:
                    chk = module.check_rhyme(mid_w, end_w)
                    if chk["is_rhyme"] and chk["type"] != "identical":
                        internal_rhymes.append({
                            "line": idx,
                            "words": (mid_w, end_w),
                            "type": chk["type"],
                        })

        # Calculate quality score
        if rhyme_pairs:
            avg_pair_score = sum(p["score"] for p in rhyme_pairs) / len(rhyme_pairs)
        elif slant_rhymes:
            avg_pair_score = sum(p["score"] for p in slant_rhymes) / len(slant_rhymes)
        else:
            avg_pair_score = 40.0

        suggestions = []
        if not rhyme_pairs and not slant_rhymes:
            suggestions.append("No end rhymes detected. For traditional Mukhada/Chorus, consider an AABB or ABAB rhyme scheme.")
            for w in end_words[:2]:
                if w:
                    suggestions.append(f"Words rhyming with '{w}': {', '.join(self.find_rhymes_for_word(w, lang))}")

        return RhymeAnalysisResult(
            detected_scheme=detected_scheme,
            rhyme_pairs=rhyme_pairs,
            internal_rhymes=internal_rhymes,
            slant_rhymes=slant_rhymes,
            tukbandi_qafiya_quality=round(avg_pair_score, 1),
            critique=f"Detected scheme: {detected_scheme}. Found {len(rhyme_pairs)} full rhyme(s) and {len(slant_rhymes)} slant rhyme(s).",
            suggestions=suggestions
        )
