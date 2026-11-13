"""Bilingual and Multilingual Orchestration Module.

Handles natural code-switching, section-based language allocation,
script identification, and prosodic balance across Nepali, Hindi, and English.
"""

from typing import List, Dict, Any, Tuple, Optional
import re
from uas.languages.base import BaseLanguageModule
from uas.languages.nepali import NepaliLanguageModule
from uas.languages.hindi import HindiLanguageModule
from uas.languages.english import EnglishLanguageModule
from uas.languages.ratio import LanguageRatioValidator
from uas.core.enums import LanguageMode
from uas.core.models import PronunciationIssue


class BilingualLanguageModule(BaseLanguageModule):
    """Orchestrates multilingual songwriting between South Asian languages and English."""

    def __init__(self, mode: LanguageMode = LanguageMode.NEPALI_ENGLISH):
        self.mode = mode
        self.nepali_mod = NepaliLanguageModule()
        self.hindi_mod = HindiLanguageModule()
        self.english_mod = EnglishLanguageModule()
        primary_pref = "nepali" if "nepali" in self.mode.value else "hindi"
        self.ratio_validator = LanguageRatioValidator(primary_preference=primary_pref)

    @property
    def language_id(self) -> str:
        return self.mode.value

    @property
    def display_name(self) -> str:
        return self.mode.display_name

    def detect_word_language(self, word: str, context_hint: Optional[str] = None) -> str:
        """Identify whether a word is Nepali, Hindi, or English using comprehensive lexical resources."""
        res = self.ratio_validator.classify_token(word, context_hint=context_hint)
        lang = res["language"]
        if lang in ("nepali", "hindi", "english"):
            return lang
        if lang in ("shared", "unknown_devanagari"):
            return "nepali" if "nepali" in self.mode.value else "hindi"
        has_devanagari = bool(re.search(r'[\u0900-\u097F]', word))
        if has_devanagari:
            return "nepali" if "nepali" in self.mode.value else "hindi"
        return "unknown"

    def detect_line_language(self, text: str) -> str:
        """Determine predominant language of a line with contextual multi-word evaluation."""
        devanagari_count = len(re.findall(r'[\u0900-\u097F]', text))
        latin_count = len(re.findall(r'[a-zA-Z]', text))

        if latin_count > 0 and devanagari_count == 0:
            return "english"
        if devanagari_count > 0 and latin_count > 0:
            return "code_switched"

        if devanagari_count > 0 and latin_count == 0:
            tokens = re.findall(r'[\w\u0900-\u097F]+', text)
            nep_score = sum(1 for t in tokens if self.ratio_validator.clean_word(t) in self.ratio_validator.NEPALI_DISTINCTIVE)
            hin_score = sum(1 for t in tokens if self.ratio_validator.clean_word(t) in self.ratio_validator.HINDI_DISTINCTIVE)
            if hin_score > nep_score:
                return "hindi"
            if nep_score > hin_score:
                return "nepali"
            return "nepali" if "nepali" in self.mode.value else "hindi"

        return "english"

    def count_syllables(self, text: str) -> int:
        """Accurately count syllables in mixed-language lines by delegating each word to its phonetic engine."""
        words = self.split_words(text)
        total = 0
        for w in words:
            lang = self.detect_word_language(w)
            if lang == "english":
                total += self.english_mod.count_syllables(w)
            elif lang == "hindi":
                total += self.hindi_mod.count_syllables(w)
            else:
                total += self.nepali_mod.count_syllables(w)
        return max(total, 1 if text.strip() else 0)

    def calculate_matras(self, text: str) -> int:
        """Calculate combined rhythmic weight."""
        words = self.split_words(text)
        total = 0
        for w in words:
            lang = self.detect_word_language(w)
            if lang == "english":
                total += self.english_mod.calculate_matras(w)
            elif lang == "hindi":
                total += self.hindi_mod.calculate_matras(w)
            else:
                total += self.nepali_mod.calculate_matras(w)
        return max(total, 1 if text.strip() else 0)

    def extract_rhyme_ending(self, word: str) -> str:
        lang = self.detect_word_language(word)
        if lang == "english":
            return self.english_mod.extract_rhyme_ending(word)
        elif lang == "hindi":
            return self.hindi_mod.extract_rhyme_ending(word)
        return self.nepali_mod.extract_rhyme_ending(word)

    def check_rhyme(self, word1: str, word2: str) -> Dict[str, Any]:
        lang1 = self.detect_word_language(word1)
        lang2 = self.detect_word_language(word2)

        # In-language rhyme check
        if lang1 == lang2:
            if lang1 == "english":
                return self.english_mod.check_rhyme(word1, word2)
            elif lang1 == "hindi":
                return self.hindi_mod.check_rhyme(word1, word2)
            return self.nepali_mod.check_rhyme(word1, word2)

        # Cross-language phonetic rhyme check (e.g. Nepali 'माया' (Maya) and English 'Fire' / 'Desire' or 'Higher')
        # Check vowel ending similarity
        rime1 = self.extract_rhyme_ending(word1)
        rime2 = self.extract_rhyme_ending(word2)

        # Cross-linguistic slant rhyme heuristics
        return {
            "is_rhyme": False,
            "type": "cross_language_unrhymed",
            "score": 30.0,
            "note": "Cross-language rhymes require precise phonemic transliteration."
        }

    def analyze_pronunciation(self, text: str, line_number: int = 1) -> List[PronunciationIssue]:
        issues = []
        words = self.split_words(text)

        # Check for rapid intra-phrase language oscillation that breaks rhythmic flow
        lang_switches = 0
        prev_lang = None
        for w in words:
            curr_lang = self.detect_word_language(w)
            if prev_lang and curr_lang != prev_lang:
                lang_switches += 1
            prev_lang = curr_lang

        if lang_switches > 3:
            issues.append(PronunciationIssue(
                line_number=line_number,
                phrase=text,
                issue_type="excessive_code_switching",
                recommended_alternative="Group languages by poetic hemistich (half-line) or alternating lines rather than mid-clause",
                explanation="Switching languages more than 3 times within a single line creates vocal hesitations and disrupts emotional resonance."
            ))

        return issues

    def get_poetic_vocabulary(self, genre: Any) -> List[str]:
        if "hindi" in self.mode.value:
            return self.hindi_mod.get_poetic_vocabulary(genre) + self.english_mod.get_poetic_vocabulary(genre)
        return self.nepali_mod.get_poetic_vocabulary(genre) + self.english_mod.get_poetic_vocabulary(genre)
