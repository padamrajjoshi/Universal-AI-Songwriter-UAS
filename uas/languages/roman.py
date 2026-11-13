"""Romanized Nepali & Hindi Transliteration and Syllable Engine.

Provides phonetic parsing, transliteration, and syllable counting for lyrics
written in Roman script (e.g., 'mero mutu maa timro maya chha' or 'raakh se uthe hain').
Supports conversational Hinglish, Roman Nepali, and script conversions.
"""

from typing import List, Dict, Any, Tuple
import re


class RomanTransliterationEngine:
    """Phonetic transliteration and prosodic analyzer for Roman Nepali and Roman Hindi."""

    # Consonant digraphs and single phonemes (ordered by descending length)
    CONSONANTS = [
        ("chhh", "छ"), ("chh", "छ"), ("chha", "छ"),
        ("shh", "ष"), ("khh", "ख़"), ("ghh", "ग़"),
        ("ch", "च"), ("jh", "झ"), ("th", "थ"), ("dh", "ध"),
        ("ph", "फ"), ("bh", "भ"), ("sh", "श"), ("kh", "ख"),
        ("gh", "घ"), ("ng", "ङ"), ("ny", "ञ"),
        ("k", "क"), ("g", "ग"), ("c", "क"),
        ("t", "त"), ("d", "द"), ("n", "न"),
        ("p", "प"), ("b", "ब"), ("m", "म"),
        ("y", "य"), ("r", "र"), ("l", "ल"),
        ("v", "व"), ("w", "व"), ("s", "स"),
        ("h", "ह"), ("z", "ज़"), ("f", "फ़"),
        ("q", "क़"), ("x", "क्स")
    ]

    # Vowels in Roman script
    VOWELS = [
        ("aai", "आई"), ("aau", "आउ"),
        ("aa", "आ"), ("ee", "ई"), ("oo", "ऊ"),
        ("ai", "ऐ"), ("au", "औ"),
        ("a", "अ"), ("i", "इ"), ("u", "उ"),
        ("e", "ए"), ("o", "ओ")
    ]

    # Common Roman Nepali markers
    ROMAN_NEPALI_KEYWORDS = {
        "mero", "timro", "hamro", "mutu", "maya", "pirati", "chha", "chhan", "thiyo",
        "thiyen", "hunchha", "garchha", "garin", "bhaigo", "sathi", "bato", "danda",
        "kanda", "jharyo", "aansu", "aafno", "tapai", "bho", "tyo", "yo", "kasari",
        "kina", "laagi", "bhanda", "sakesamma", "eklo", "pahad", "mitho", "sahrai"
    }

    # Common Roman Hindi keywords
    ROMAN_HINDI_KEYWORDS = {
        "mera", "meri", "mere", "tumhara", "humara", "dil", "pyar", "ishq", "mohabbat",
        "hai", "hain", "tha", "thi", "the", "hoga", "karta", "karti", "karte", "hum",
        "tum", "aap", "zamin", "aasman", "khwaab", "tanhaai", "mehfil", "khanjar",
        "naqab", "zameer", "saltanat", "shohrat", "shikari", "sifar", "muqaddar",
        "kahan", "yahan", "wahan", "kaise", "kyun", "chhod", "gaye", "bhi", "zindagi"
    }

    def detect_roman_language(self, text: str) -> str:
        """Determine whether Roman text is Nepali, Hindi, or English."""
        words = [re.sub(r'[^a-zA-Z]', '', w).lower() for w in text.split() if w.strip()]
        if not words:
            return "unknown"

        nep_score = sum(1 for w in words if w in self.ROMAN_NEPALI_KEYWORDS)
        hin_score = sum(1 for w in words if w in self.ROMAN_HINDI_KEYWORDS)

        # Morphological clues: '-chha', '-ko', '-maa', '-lai' for Nepali
        nep_suffixes = sum(1 for w in words if w.endswith(("chha", "ko", "maa", "lai", "haru")))
        # '-ga', '-gi', '-ge', '-raha', '-rahi' for Hindi
        hin_suffixes = sum(1 for w in words if w.endswith(("ga", "gi", "ge", "raha", "rahi", "gaye")))

        total_nep = nep_score * 2 + nep_suffixes
        total_hin = hin_score * 2 + hin_suffixes

        if total_nep > total_hin and total_nep > 0:
            return "nepali_roman"
        if total_hin > total_nep and total_hin > 0:
            return "hindi_roman"
        return "english_or_ambiguous"

    def count_roman_syllables(self, text: str) -> int:
        """
        Phonetically count syllables in Romanized Nepali or Hindi lyrics.
        Recognizes diphthongs (ai, au, oi, ui) and vowel nuclei (a, e, i, o, u, aa, ee, oo).
        """
        words = text.strip().split()
        if not words:
            return 0

        total = 0
        vowel_regex = re.compile(r'(aai|aau|aa|ee|oo|ai|au|oi|ui|ei|[aeiouy])', re.IGNORECASE)

        for raw_word in words:
            w = re.sub(r'[^a-zA-Z]', '', raw_word).lower()
            if not w:
                continue

            matches = vowel_regex.findall(w)
            count = len(matches)

            # Silent terminal 'e' adjustment (if word ends in consonant + 'e' and length > 3, e.g. 'late', 'rate')
            # But in Nepali/Hindi Roman, 'e' is almost always sounded (e.g. 'bhaage', 'aaye')
            # Only suppress if purely English word ending in 'e' after single consonant
            if w.endswith("e") and len(w) > 4 and count > 1 and not w.endswith(("le", "te", "ne", "re", "ye", "ke", "se")):
                count = max(1, count - 1)

            total += max(1, count)

        return max(total, 1 if text.strip() else 0)

    def roman_to_devanagari_approx(self, roman_word: str) -> str:
        """Heuristic phoneme-to-Devanagari mapping for Roman Nepali and Hindi."""
        w = roman_word.lower()
        res = ""
        i = 0
        n = len(w)

        # Mapping table
        vowel_map = {
            "aa": "ा", "a": "", "ee": "ी", "i": "ि", "oo": "ू", "u": "ु",
            "e": "े", "o": "ो", "ai": "ै", "au": "ौ"
        }
        initial_vowel_map = {
            "aa": "आ", "a": "अ", "ee": "ई", "i": "इ", "oo": "ऊ", "u": "उ",
            "e": "ए", "o": "ओ", "ai": "ऐ", "au": "औ"
        }
        consonant_map = dict(self.CONSONANTS)

        is_initial = True
        while i < n:
            matched = False

            # Try 3-char consonants
            if i + 3 <= n and w[i:i+3] in consonant_map:
                res += consonant_map[w[i:i+3]]
                i += 3
                is_initial = False
                matched = True
            # Try 2-char consonants
            elif i + 2 <= n and w[i:i+2] in consonant_map:
                res += consonant_map[w[i:i+2]]
                i += 2
                is_initial = False
                matched = True
            # Try 1-char consonants
            elif w[i] in consonant_map:
                res += consonant_map[w[i]]
                i += 1
                is_initial = False
                matched = True

            if matched:
                # Check for subsequent vowel
                if i + 2 <= n and w[i:i+2] in vowel_map:
                    res += vowel_map[w[i:i+2]]
                    i += 2
                elif i < n and w[i] in vowel_map:
                    res += vowel_map[w[i]]
                    i += 1
                continue

            # Independent vowel
            if is_initial:
                if i + 2 <= n and w[i:i+2] in initial_vowel_map:
                    res += initial_vowel_map[w[i:i+2]]
                    i += 2
                elif w[i] in initial_vowel_map:
                    res += initial_vowel_map[w[i]]
                    i += 1
                else:
                    i += 1
                is_initial = False
                continue

            i += 1

        return res
