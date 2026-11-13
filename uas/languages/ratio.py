"""Language Ratio Validation Module for Universal AI Songwriter.

Calculates and validates multilingual ratios across four distinct, transparent counting methods:
1. WORD-based ratio
2. LINE-based ratio
3. BAR-based ratio (musical 4/4 meter bars)
4. SECTION-based ratio

Identifies ambiguous shared vocabulary, code-switching boundaries, and loanwords.
Never reports an exact ratio without disclosing the underlying calculation method.
"""

from typing import List, Dict, Any, Optional, Set
from enum import Enum
import re
import unicodedata


class RatioMethod(str, Enum):
    WORD = "word"
    LINE = "line"
    BAR = "bar"
    SECTION = "section"


class LanguageRatioValidator:
    """Rigorous language ratio validator for South Asian and English songwriting."""

    # Words unique or strongly characteristic of Nepali
    NEPALI_DISTINCTIVE: Set[str] = {
        "छ", "छैन", "थियो", "थिएन", "गर्छ", "हुनेछ", "भयो", "गयो", "आयो", "भने",
        "माया", "मुटु", "पिरती", "तिमी", "हामी", "तपाईँ", "म", "मेरो", "हाम्रो",
        "तिम्रो", "उसको", "बाटो", "डाँडा", "काँडा", "चौतारी", "सुसेली", "लालीगुराँस",
        "मादल", "झरी", "हुरी", "अचानो", "खुकुरी", "पौरख", "अगेनु", "सिँढी", "शिर",
        "धुलो", "भुइँ", "रित्तो", "खल्ती", "कुवा", "बगेन", "पसिना", "बेचें", "लेखें", "सिकिनँ",
        "सोध्छ", "हेर", "भन्छ", "सक्छु", "सक्दैन", "दरो", "मिठो", "साह्रै", "अति",
        # Expanded for v2.3 & v2.4
        "गरेँ", "लडेँ", "गयौँ", "जान्छौ", "भएँ", "छौ", "छौँ", "गर्छौ", "गर्यौ", "गर्थ्यो",
        "गर्दै", "भन्दै", "बस्दै", "गर्दिन", "गर्दिनँ", "खान्न", "खान्नँ", "हुन्न", "हुँदैन",
        "सक्दिनँ", "भएन", "थिएनौ", "थिएनन्", "पर्खाल", "सडक", "खोला", "झाडी", "सिउलिँदो",
        "ब्युँझियो", "ब्युँझिएको", "हाँस्यो", "खस्यो", "हल्लियो", "चल्यो", "कुँदेर", "मेटिन्न",
        "अल्झिन्छन्", "टल्किन्छन्", "गाउँ", "सधैं", "सधैँ", "आफ्नै", "कसैको", "मैले",
        "गर्न", "हुन", "खानु", "बोल्नु", "जानु", "आउनु", "बस्नु", "हिँड्नु",
        "गरेको", "गरेकी", "गरेका", "भएको", "भएकी", "भएका", "आएको", "गएको",
        "गर्दैछु", "गर्दैछन्", "गर्थेँ", "गर्थ्यौ", "गर्थिन्", "गर्नुभयो", "गर्यौँ",
        "बस्छु", "बस्छ", "बस्छन्", "लाई", "मा", "बाट", "देखि", "सित", "सँग", "किन", "कसरी", "आफैं", "आफैँ"
    }

    # Words unique or strongly characteristic of Hindi / Urdu
    HINDI_DISTINCTIVE: Set[str] = {
        "है", "हैं", "था", "थी", "थे", "करता", "करती", "करते", "होता", "होती", "होते",
        "होगा", "होगी", "होंगे", "गया", "गई", "गए", "प्यार", "इश्क़", "मोहब्बत", "दिल",
        "तुम", "हम", "आप", "मेरा", "मेरी", "मेरे", "तुम्हारा", "उसका", "रास्ता",
        "ज़मीन", "आसमां", "ख़्वाब", "तन्हाई", "महफ़िल", "खंजर", "नक़ाब", "ज़मीर", "तराशी",
        "सल्तनत", "शोहरत", "कौड़ी", "शिकारी", "शिकार", "सिफ़र", "मुक़द्दर", "तक़दीर",
        "क़ाफ़िला", "जुस्तजू", "जुदाई", "शिकवा", "अश्क", "बस्ती", "घोपा", "ओढ़े", "बिके",
        "गिराने", "उदासी", "जबीन", "सिक्का", "राज़", "में", "से", "ने", "का", "के", "की",
        "पीठ", "को", "पर", "नहीं", "बिकना", "आए", "उठे",
        # Expanded for v2.3 & v2.4 (Pronouns, Infinitives, Adverbs, Rap Lexicon)
        "मुझे", "तुझे", "हमें", "तुम्हें", "उन्हें", "इसे", "उसे", "हमारे", "तुम्हारे", "उनके", "इनके",
        "खुद", "स्वयं", "कौन", "क्या", "कोई", "सब", "सभी", "जो", "जिसने", "जिसपे", "जिसपर", "उसी", "इसी", "इन", "उन",
        "करना", "होना", "देना", "लेना", "जाना", "आना", "कहना", "सुनना", "देखना", "चलना", "रहना",
        "सिखाया", "सिखाता", "सिखाती", "कहा", "सुना", "देखा", "किया", "किए", "दिए", "लिए",
        "गूँजेगा", "गूँजेगी", "बने", "बना", "बनी", "बनाया", "लड़े", "हँस", "निकल", "जाएँ", "जाएं", "बदल",
        "सकता", "सकती", "सकते", "सकूँ", "पाया", "पाई", "पाए", "चाहिए", "पड़ेगा", "हूँ",
        "वक़्त", "ज़िंदगी", "जिंदगी", "ज़िन्दगी", "हथियार", "काफ़िले", "काफिला", "सरदार", "खामोशी",
        "तमाशा", "तमाशे", "लाचार", "रुख", "दरिया", "सौदा", "बाज़ार", "बाज़ारों", "हज़ार", "हज़ारों",
        "आवाज़", "ज़ख़्म", "जख्म", "गुलामी", "पहचान", "इतिहास", "वार", "कमाल", "गोली", "बन्दूक", "बन्दुक",
        "मंज़िल", "मंजिल", "साहिल", "जुर्म", "इंसाफ़", "इंसाफ", "असर", "रखती", "निकलती",
        "तक", "सिर्फ़", "सिर्फ", "भी", "तो", "अगर", "मगर", "लेकिन", "क्योंकि", "या", "और", "तथा",
        "कभी", "करूँगा", "करूँगी", "करेंगे", "करेगा", "करेगी", "जाएगा", "जाएगी", "जाएंगे",
        "आएगा", "आएगी", "आएंगे", "मुझको", "तुझको", "उसको", "उनको", "हमको", "आपको", "किसको", "जिसको",
        "चाहे", "ज़माना", "जमाना", "लाख", "रूठे", "रूठा", "रूठी", "टूटेगा", "छूटेगा", "टूटी", "टूटा"
    }

    # Shared / Ambiguous vocabulary in South Asian languages
    SHARED_AMBIGUOUS: Set[str] = {
        "सपना", "रात", "दिन", "मन", "घर", "आँखा", "आँख", "आँसू", "आँसु", "नाम",
        "गीत", "धुन", "जीवन", "संसार", "दुनिया", "दर्द", "याद", "आवाज", "आवाज़",
        "अंगार", "अङ्गार", "राख", "साँझ", "बिहान", "फूल", "काँडा", "हवा", "पानी",
        "चोट", "सफर", "सफ़र", "साथ", "सत्य", "आगो", "आग", "काल", "समय", "देश",
        "यहाँ", "वहाँ", "कहाँ", "जहाँ", "अब", "कब", "जब", "तब"
    }

    def __init__(self, primary_preference: str = "nepali"):
        self.primary_preference = primary_preference.lower()

    def clean_word(self, token: str) -> str:
        """Strip punctuation and normalize Unicode."""
        clean = re.sub(r'[^\w\u0900-\u097F]', '', token)
        return unicodedata.normalize("NFC", clean.strip())

    def classify_token(self, token: str, context_hint: Optional[str] = None) -> Dict[str, Any]:
        """
        Classify a single word token by script and language with context awareness.
        Distinguishes script identification from language classification.
        """
        w = self.clean_word(token)
        if not w:
            return {"language": "empty", "script": "none", "confidence": 1.0, "is_ambiguous": False}

        # Check Latin alphabet (English)
        if re.search(r'[a-zA-Z]', w) and not re.search(r'[\u0900-\u097F]', w):
            return {"language": "english", "script": "latin", "confidence": 0.95, "is_ambiguous": False, "word": w}

        script = "devanagari" if re.search(r'[\u0900-\u097F]', w) else "other"

        # Check distinctively Nepali
        if w in self.NEPALI_DISTINCTIVE:
            return {"language": "nepali", "script": script, "confidence": 0.95, "is_ambiguous": False, "word": w}

        # Check distinctively Hindi
        if w in self.HINDI_DISTINCTIVE:
            return {"language": "hindi", "script": script, "confidence": 0.95, "is_ambiguous": False, "word": w}

        # Check shared / ambiguous vocabulary with contextual resolution
        if w in self.SHARED_AMBIGUOUS:
            # If contextual hint exists, resolve decisively
            if context_hint in ("nepali", "hindi"):
                return {
                    "language": context_hint,
                    "script": script,
                    "confidence": 0.85,
                    "is_ambiguous": True,
                    "is_shared": True,
                    "word": w,
                    "note": f"Word '{w}' is common to both languages; contextually resolved to '{context_hint}'."
                }
            # Fallback to primary preference but record ambiguity
            return {
                "language": self.primary_preference,
                "script": script,
                "confidence": 0.50,
                "is_ambiguous": True,
                "is_shared": True,
                "word": w,
                "note": f"Word '{w}' is common to both Nepali and Hindi; attributed to primary preference '{self.primary_preference}'."
            }

        # Check morphology clues
        # Nepali verb inflection markers & postpositions
        if any(w.endswith(sfx) for sfx in ("छ", "छन्", "थिए", "गएँ", "यौ", "नुभयो", "दै", "एर", "ेको", "ेका", "ेकी", "लाई", "सँग", "ेँ", "्यौँ")):
            return {"language": "nepali", "script": script, "confidence": 0.85, "is_ambiguous": False, "word": w}

        # Hindi verb inflection markers & auxiliaries (both dependent matra and independent vowel forms)
        if any(w.endswith(sfx) for sfx in ("ेगा", "ेगी", "ेंगे", "ूंगा", "ूंगी", "ुंगा", "ुंगी", "एगा", "एगी", "करती", "करता", "जाता", "जाती", "गए", "गईं", "रहा", "रही", "रहे")):
            return {"language": "hindi", "script": script, "confidence": 0.85, "is_ambiguous": False, "word": w}

        # Context-based resolution for unrecognized Devanagari words
        if script == "devanagari":
            if context_hint in ("nepali", "hindi"):
                return {
                    "language": context_hint,
                    "script": script,
                    "confidence": 0.70,
                    "is_ambiguous": True,
                    "word": w,
                    "note": f"Devanagari word '{w}' classified via surrounding line context as {context_hint}."
                }
            return {
                "language": self.primary_preference,
                "script": script,
                "confidence": 0.55,
                "is_ambiguous": True,
                "is_unknown_devanagari": True,
                "word": w,
                "note": f"Devanagari word '{w}' has no definitive lexical/morphological marker; defaulted to {self.primary_preference}."
            }

        return {"language": "unknown", "script": script, "confidence": 0.0, "is_ambiguous": True, "word": w}

    def validate_ratio(
        self,
        lyrics: str,
        method: RatioMethod = RatioMethod.WORD,
        lines_per_bar: float = 1.0,
        bars_per_section: int = 8
    ) -> Dict[str, Any]:
        """
        Compute language distribution across the requested calculation method.
        Returns multi-level ratios (word, line, bar, section), ambiguous percentage,
        unknown percentage, and overall classification confidence.
        """
        lines = [l.strip() for l in lyrics.strip().split("\n") if l.strip()]
        if not lines:
            return {
                "method": method.value,
                "nepali_percentage": 0.0,
                "hindi_percentage": 0.0,
                "english_percentage": 0.0,
                "word_ratio": {"nepali": 0.0, "hindi": 0.0, "english": 0.0, "shared": 0.0, "unknown": 0.0},
                "line_ratio": {"nepali": 0.0, "hindi": 0.0, "english": 0.0, "mixed": 0.0},
                "bar_ratio": {"nepali": 0.0, "hindi": 0.0, "english": 0.0},
                "section_ratio": {"nepali": 0.0, "hindi": 0.0, "english": 0.0},
                "ambiguous_word_percentage": 0.0,
                "unknown_word_percentage": 0.0,
                "classification_confidence": 0.0,
                "ambiguous_words": [],
                "explanation": "No lyrical lines provided."
            }

        ambiguous_tokens: List[Dict[str, str]] = []
        code_switch_points = 0
        total_confidence = 0.0
        total_tokens_count = 0
        ambiguous_tokens_count = 0
        unknown_devanagari_count = 0

        # Step 1: Pre-scan lines to determine line-level contextual orientation
        line_token_lists = []
        line_contexts = []
        for line in lines:
            tokens = re.findall(r'[\w\u0900-\u097F]+', line)
            line_token_lists.append(tokens)
            nep_score = sum(1 for t in tokens if self.clean_word(t) in self.NEPALI_DISTINCTIVE)
            hin_score = sum(1 for t in tokens if self.clean_word(t) in self.HINDI_DISTINCTIVE)
            if nep_score > hin_score and nep_score > 0:
                line_contexts.append("nepali")
            elif hin_score > nep_score and hin_score > 0:
                line_contexts.append("hindi")
            else:
                line_contexts.append(self.primary_preference)

        # 1. WORD-BASED RATIO
        word_counts = {"nepali": 0, "hindi": 0, "english": 0, "other": 0}
        total_valid_words = 0
        classified_lines = []
        prev_lang = None

        for line_idx, tokens in enumerate(line_token_lists):
            ctx_hint = line_contexts[line_idx]
            line_classifications = []

            for t in tokens:
                c = self.classify_token(t, context_hint=ctx_hint)
                lang = c["language"]
                conf = c.get("confidence", 0.5)
                total_confidence += conf
                total_tokens_count += 1

                if c.get("is_ambiguous"):
                    ambiguous_tokens_count += 1
                if c.get("is_unknown_devanagari"):
                    unknown_devanagari_count += 1

                if lang in word_counts:
                    word_counts[lang] += 1
                    total_valid_words += 1
                else:
                    word_counts["other"] += 1

                if c.get("is_ambiguous"):
                    ambiguous_tokens.append({"word": t, "assigned": lang, "reason": c.get("note", "Common root")})

                if prev_lang and lang != prev_lang and lang in ("nepali", "hindi", "english") and prev_lang in ("nepali", "hindi", "english"):
                    code_switch_points += 1
                prev_lang = lang
                line_classifications.append(lang)

            classified_lines.append(line_classifications)

        # 2. LINE-BASED RATIO
        line_counts = {"nepali": 0, "hindi": 0, "english": 0, "mixed": 0}
        for cl in classified_lines:
            if not cl:
                continue
            nep = cl.count("nepali")
            hin = cl.count("hindi")
            eng = cl.count("english")
            tot = len(cl)

            if nep > hin and nep > eng and (nep / tot >= 0.50):
                line_counts["nepali"] += 1
            elif hin > nep and hin > eng and (hin / tot >= 0.50):
                line_counts["hindi"] += 1
            elif eng > nep and eng > hin and (eng / tot >= 0.50):
                line_counts["english"] += 1
            else:
                line_counts["mixed"] += 1

        # 3. BAR-BASED RATIO
        total_bars = max(1, round(len(lines) / lines_per_bar))
        denom_lines = max(1, len(lines))
        bar_counts = {
            "nepali": round(total_bars * (line_counts["nepali"] / denom_lines)),
            "hindi": round(total_bars * (line_counts["hindi"] / denom_lines)),
            "english": round(total_bars * (line_counts["english"] / denom_lines)),
        }
        # Distribute unassigned / mixed lines according to word counts
        sum_assigned = sum(bar_counts.values())
        if sum_assigned < total_bars:
            remainder = total_bars - sum_assigned
            tot_w = max(1, word_counts["nepali"] + word_counts["hindi"] + word_counts["english"])
            nep_add = round(remainder * (word_counts["nepali"] / tot_w))
            hin_add = remainder - nep_add
            bar_counts["nepali"] += nep_add
            bar_counts["hindi"] += hin_add

        # 4. SECTION-BASED RATIO
        total_sections = max(1, round(len(lines) / bars_per_section))
        nep_sections = round(total_sections * (line_counts["nepali"] / denom_lines))
        hin_sections = total_sections - nep_sections

        # Multi-level breakdown dictionaries
        w_denom = max(1, total_valid_words)
        w_nep_pct = (word_counts["nepali"] / w_denom) * 100
        w_hin_pct = (word_counts["hindi"] / w_denom) * 100
        w_eng_pct = (word_counts["english"] / w_denom) * 100

        l_denom = max(1, len(lines))
        l_nep_pct = (line_counts["nepali"] / l_denom) * 100
        l_hin_pct = (line_counts["hindi"] / l_denom) * 100
        l_eng_pct = (line_counts["english"] / l_denom) * 100
        l_mix_pct = (line_counts["mixed"] / l_denom) * 100

        b_denom = max(1, total_bars)
        b_nep_pct = (bar_counts["nepali"] / b_denom) * 100
        b_hin_pct = (bar_counts["hindi"] / b_denom) * 100
        b_eng_pct = (bar_counts["english"] / b_denom) * 100

        s_nep_pct = (nep_sections / total_sections) * 100
        s_hin_pct = (hin_sections / total_sections) * 100

        tok_denom = max(1, total_tokens_count)
        ambiguous_word_pct = (ambiguous_tokens_count / tok_denom) * 100
        unknown_word_pct = (unknown_devanagari_count / tok_denom) * 100
        avg_confidence = total_confidence / tok_denom

        # Output per chosen method
        if method == RatioMethod.WORD:
            nep_pct = w_nep_pct
            hin_pct = w_hin_pct
            eng_pct = w_eng_pct
            explanation = f"Calculated by counting distinct word tokens ({total_valid_words} total words: {word_counts['nepali']} Nepali, {word_counts['hindi']} Hindi, {word_counts['english']} English)."

        elif method == RatioMethod.LINE:
            nep_pct = l_nep_pct
            hin_pct = l_hin_pct
            eng_pct = l_eng_pct
            explanation = f"Calculated by line classification ({len(lines)} total lines: {line_counts['nepali']} Nepali lines, {line_counts['hindi']} Hindi lines, {line_counts['english']} English lines, {line_counts['mixed']} mixed lines)."

        elif method == RatioMethod.BAR:
            nep_pct = b_nep_pct
            hin_pct = b_hin_pct
            eng_pct = b_eng_pct
            explanation = f"Calculated across musical bars ({total_bars} total 4/4 bars: {bar_counts['nepali']} Nepali bars, {bar_counts['hindi']} Hindi bars, {bar_counts['english']} English bars)."

        else: # SECTION
            nep_pct = s_nep_pct
            hin_pct = s_hin_pct
            eng_pct = 0.0
            explanation = f"Calculated across {total_sections} major song sections ({nep_sections} predominantly Nepali, {hin_sections} Hindi)."

        return {
            "method": method.value,
            "nepali_percentage": round(nep_pct, 1),
            "hindi_percentage": round(hin_pct, 1),
            "english_percentage": round(eng_pct, 1),
            "word_ratio": {
                "nepali": round(w_nep_pct, 1),
                "hindi": round(w_hin_pct, 1),
                "english": round(w_eng_pct, 1),
                "shared": round(ambiguous_word_pct, 1),
                "unknown": round(unknown_word_pct, 1)
            },
            "line_ratio": {
                "nepali": round(l_nep_pct, 1),
                "hindi": round(l_hin_pct, 1),
                "english": round(l_eng_pct, 1),
                "mixed": round(l_mix_pct, 1)
            },
            "bar_ratio": {
                "nepali": round(b_nep_pct, 1),
                "hindi": round(b_hin_pct, 1),
                "english": round(b_eng_pct, 1)
            },
            "section_ratio": {
                "nepali": round(s_nep_pct, 1),
                "hindi": round(s_hin_pct, 1),
                "english": 0.0
            },
            "ambiguous_word_percentage": round(ambiguous_word_pct, 1),
            "unknown_word_percentage": round(unknown_word_pct, 1),
            "classification_confidence": round(avg_confidence, 2),
            "word_counts": word_counts,
            "line_counts": line_counts,
            "bar_counts": bar_counts,
            "total_lines": len(lines),
            "total_words": total_valid_words,
            "code_switch_points": code_switch_points,
            "ambiguous_tokens_count": len(ambiguous_tokens),
            "sample_ambiguous": ambiguous_tokens[:5],
            "explanation": explanation
        }
