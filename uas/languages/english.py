"""English Linguistic, Prosodic, and Rhyming Module.

Provides English syllable calculation, meter detection (Iambic/Trochaic),
phonetic rhyming (perfect, slant, assonance, consonance), and vocal singability analysis.
"""

from typing import List, Dict, Any, Tuple
import re
from uas.languages.base import BaseLanguageModule
from uas.core.enums import Genre
from uas.core.models import PronunciationIssue


class EnglishLanguageModule(BaseLanguageModule):
    """Linguistic and prosodic engine for native-sounding English songwriting."""

    @property
    def language_id(self) -> str:
        return "english"

    @property
    def display_name(self) -> str:
        return "English"

    GENRE_VOCABULARY = {
        Genre.POP: [
            "Catch my breath", "Neon lights", "Midnight drive", "Gravity",
            "Echo in the dark", "Electric touch", "Fade to gold", "Unstoppable"
        ],
        Genre.ROCK: [
            "Thunder rolling", "Shattered glass", "Edge of the cliff", "Raging fire",
            "Burn it down", "Chains unbroken", "Highway ghosts", "Rebel soul"
        ],
        Genre.INDIE: [
            "Flickering streetlight", "Vintage photographs", "Autumn leaves", "Whispered secret",
            "Paper airplanes", "Coffee stains", "Quiet corners", "Melancholy sky"
        ],
        Genre.ROMANTIC: [
            "Forever in your eyes", "Heartbeat rhythm", "Safe haven", "Tangled up in you",
            "Unconditional", "Golden sunrise", "Anchor in the storm", "Soul entwined"
        ],
        Genre.SAD: [
            "Empty hallway", "Cold silence", "Tears like rain", "Ghost of yesterday",
            "Pieces of my heart", "Unanswered calls", "Shadows on the wall", "Fading memories"
        ],
        Genre.CINEMATIC: [
            "Echoes of eternity", "Rising from the ashes", "Horizon calls", "Fate written in stars",
            "Symphony of hope", "Endless abyss", "Standing at the gates", "Final dawn"
        ]
    }

    # Irregular or common word syllable overrides
    SYLLABLE_OVERRIDES = {
        "fire": 1,
        "wire": 1,
        "hire": 1,
        "hour": 1,
        "our": 1,
        "flower": 2,
        "power": 2,
        "tower": 2,
        "shower": 2,
        "every": 2,
        "different": 2,
        "family": 2,
        "memory": 3,
        "chocolate": 2,
        "business": 2,
        "camera": 2,
        "rhythm": 2,
        "world": 1,
        "girl": 1,
        "real": 1,
        "feel": 1,
        "quiet": 2,
        "poem": 2,
        "poetry": 3,
    }

    def _count_word_syllables(self, word: str) -> int:
        """Calculate syllables in an individual English word using morphological rules."""
        w = word.lower().strip()
        if not w:
            return 0

        # Remove non-alpha
        w = re.sub(r'[^a-z]', '', w)
        if not w:
            return 1

        if w in self.SYLLABLE_OVERRIDES:
            return self.SYLLABLE_OVERRIDES[w]

        # Base case: very short words
        if len(w) <= 3:
            return 1

        # Check for silent endings
        # -ed ending: 'wanted' = 2, 'walked' = 1
        sub_ed = 0
        if w.endswith("ed"):
            if not (w.endswith("ted") or w.endswith("ded")):
                sub_ed = 1

        # -e ending: 'hope' = 1, 'game' = 1, except -le after consonant ('table' = 2)
        sub_e = 0
        if w.endswith("e") and not w.endswith("le"):
            if not w.endswith("ee") and not w.endswith("ye"):
                sub_e = 1
        elif w.endswith("le") and len(w) > 2 and w[-3] not in "aeiouy":
            # Consonant + le like table, apple -> counts as syllable
            pass

        # -es ending: 'kisses' = 2, 'makes' = 1
        sub_es = 0
        if w.endswith("es"):
            if not (w.endswith("ses") or w.endswith("shes") or w.endswith("ches") or w.endswith("xes") or w.endswith("zes")):
                sub_es = 1

        # Count vowel groups
        vowel_groups = re.findall(r'[aeiouy]+', w)
        count = len(vowel_groups) - sub_ed - sub_e - sub_es

        # Special diphthongs and vowels
        if "ia" in w or "io" in w:
            count += 1

        return max(1, count)

    def count_syllables(self, text: str) -> int:
        words = self.split_words(text)
        return sum(self._count_word_syllables(w) for w in words)

    # Deterministic alias for cross-module prosody engines
    count_syllables_english = count_syllables

    def calculate_matras(self, text: str) -> int:
        """In English songwriting, beats/metrical feet are mapped 1-to-1 to stressed/unstressed syllables."""
        return self.count_syllables(text)

    def extract_rhyme_ending(self, word: str) -> str:
        """
        Extract the phonetic rhyme key (rime = vowel nucleus + coda).
        E.g. 'night' -> 'ight', 'bright' -> 'ight', 'sing' -> 'ing', 'trees'/'breeze' -> 'eeze'.
        """
        w = re.sub(r'[^a-z]', '', word.lower().strip())
        if not w:
            return ""

        # If silent 'e' at end (e.g. breeze, freeze, stone, make, time)
        m_silent = re.search(r'([aeiouy]+[^aeiouy]+)e$', w)
        if m_silent and not w.endswith(('ee', 'ye', 'le')):
            rime = m_silent.group(1) + 'e'
        else:
            match = re.search(r'([aeiouy]+[^aeiouy]*)$', w)
            rime = match.group(1) if match else (w[-3:] if len(w) >= 3 else w)

        # Normalize common English spelling variations with identical phonetics
        rime = re.sub(r'^(ee|ea)s$', r'\1ze', rime)
        rime = re.sub(r'^ease$', 'eeze', rime)
        rime = re.sub(r'^ite$', 'ight', rime)
        rime = re.sub(r'^ey$', 'ay', rime)
        rime = re.sub(r'^ai$', 'ay', rime)
        rime = re.sub(r'eign$', 'ain', rime)
        rime = re.sub(r'ane$', 'ain', rime)
        rime = re.sub(r'one$', 'own', rime)
        return rime

    def check_rhyme(self, word1: str, word2: str) -> Dict[str, Any]:
        w1 = re.sub(r'[^a-z]', '', word1.lower().strip())
        w2 = re.sub(r'[^a-z]', '', word2.lower().strip())

        if not w1 or not w2:
            return {"is_rhyme": False, "type": "none", "score": 0.0}

        if w1 == w2:
            return {"is_rhyme": True, "type": "identical", "score": 100.0}

        rime1 = self.extract_rhyme_ending(w1)
        rime2 = self.extract_rhyme_ending(w2)

        # 1. Perfect Rhyme
        if rime1 == rime2 and len(rime1) > 1:
            return {
                "is_rhyme": True,
                "type": "perfect_rhyme",
                "score": 95.0,
                "shared_rime": rime1,
            }

        # 2. Slant / Near Rhyme (matching vowel nucleus, compatible consonant coda)
        vowel1 = re.findall(r'[aeiouy]+', rime1)
        vowel2 = re.findall(r'[aeiouy]+', rime2)

        if vowel1 and vowel2 and vowel1[0] == vowel2[0]:
            # Same vowel sound, slight coda variance (e.g. time / shine, soul / hold)
            return {
                "is_rhyme": True,
                "type": "slant_rhyme",
                "score": 80.0,
                "shared_rime": vowel1[0],
            }

        # 3. Assonance (vowel match anywhere in final syllable)
        if vowel1 and vowel2 and set(vowel1[0]).intersection(set(vowel2[0])):
            return {
                "is_rhyme": True,
                "type": "assonance",
                "score": 65.0,
                "shared_rime": vowel1[0],
            }

        return {"is_rhyme": False, "type": "no_rhyme", "score": 20.0}

    def analyze_pronunciation(self, text: str, line_number: int = 1) -> List[PronunciationIssue]:
        issues = []
        words = self.split_words(text)

        # Check for awkward consonant collisions between adjacent words
        for i in range(len(words) - 1):
            curr_word = words[i].lower()
            next_word = words[i + 1].lower()

            # Heavy stop consonant collision at boundary (e.g. -kt to t-, -pt to p-)
            if (curr_word.endswith(("ct", "pt", "ked", "ped")) and next_word.startswith(("t", "d", "p", "b", "k", "g"))):
                issues.append(PronunciationIssue(
                    line_number=line_number,
                    phrase=f"{words[i]} {words[i+1]}",
                    issue_type="consonant_collision",
                    recommended_alternative="Smooth out the transition with a vowel or continuant (e.g. s, m, l, r)",
                    explanation=f"The transition between '{words[i]}' and '{words[i+1]}' creates a hard stop that is clumsy to sing smoothly at speed."
                ))

        return issues

    def get_poetic_vocabulary(self, genre: Genre) -> List[str]:
        return self.GENRE_VOCABULARY.get(genre, self.GENRE_VOCABULARY[Genre.POP])
