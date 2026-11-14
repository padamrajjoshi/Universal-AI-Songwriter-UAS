"""Advanced Prosody and Phonetic Syllable Engine.

Provides deep phonetic prosody analysis:
1. Spoken vs written syllable counting (Schwa deletion rules for Hindi and Nepali).
2. Consonant cluster friction index & tongue-twister detection (0-100).
3. Vowel duration weights and transition friction.
4. Word stress and downbeat musical placement.
5. Explicit pronunciation ambiguity indicators (distinguishing classical Chhanda vs modern rap cadence).
"""

from typing import List, Dict, Any, Tuple, Optional
import re
import unicodedata
from uas.intelligence.synonyms import AlternativeWordSuggester
from uas.languages.english import EnglishLanguageModule


class AdvancedProsodyEngine:
    """Computes phonetic prosody, spoken schwa-deleted syllable counts, and articulation friction."""

    DEVANAGARI_VOWELS = set("अआइईउऊऋएऐओऔअंअः")
    LONG_VOWELS = set("आईऊएऐओऔाीूेैोौ")
    SHORT_VOWELS = set("अइउऋिुृ")
    CONSONANTS = set("कखगघङचछजझञटठडढणतथदधनपफबभमयरलवशषसहक़ख़ग़ज़ड़ढ़फ़")
    VIRAMA = "्"
    ANUSVARA = "ं"
    CHANDRABINDU = "ँ"

    def __init__(self):
        self.synonym_suggester = AlternativeWordSuggester()
        self.english_module = EnglishLanguageModule()

    def analyze_line_prosody(
        self,
        line: str,
        language: str = "nepali",
        spoken_mode: bool = True,
        bpm: int = 92
    ) -> Dict[str, Any]:
        """
        Deep prosodic analysis of a single lyrical line.
        Returns spoken syllable count, written akshara count, schwa deletion occurrences,
        friction index (0-100), structured breath requirements, suggested articulation,
        pronunciation risk categorization, and syllable-matched alternative words.
        """
        clean_line = line.strip()
        if not clean_line:
            return {
                "text": "",
                "written_aksharas": 0,
                "spoken_syllables": 0,
                "syllable_estimate": {"written_aksharas": 0, "spoken_syllables": 0, "rap_cadence": 0},
                "friction_index": 0.0,
                "pronunciation_risk": "LOW_RISK",
                "breath_urgency": "low",
                "breath_requirement": {
                    "urgency": "LOW",
                    "duration_sec": 0.0,
                    "bars_at_bpm": 0.0,
                    "suggested_marker": "[Catch-breath]"
                },
                "suggested_articulation": "Normal vocal delivery.",
                "alternative_words": [],
                "pronunciation_ambiguities": [],
                "syllable_tokens": []
            }

        words = clean_line.split()
        total_written = 0
        total_spoken = 0
        schwa_deletions = []
        syllable_tokens = []
        ambiguities = []

        is_hindi = "hindi" in language.lower()

        for w in words:
            clean_w = re.sub(r'[^\w\u0900-\u097F]', '', w)
            if not clean_w:
                continue

            word_analysis = self._analyze_word_prosody(clean_w, is_hindi=is_hindi, spoken_mode=spoken_mode)
            total_written += word_analysis["written_count"]
            total_spoken += word_analysis["spoken_count"]
            syllable_tokens.extend(word_analysis["syllables"])

            if word_analysis.get("schwa_deleted"):
                schwa_deletions.extend(word_analysis["schwa_deleted"])
            if word_analysis.get("ambiguity"):
                ambiguities.append(word_analysis["ambiguity"])

        # Friction index (consonant clusters and harsh phonemes)
        friction = self.calculate_friction_index(clean_line)

        # Precise timing calculation (seconds and bars at selected BPM)
        sec_per_beat = 60.0 / max(30, bpm)
        sec_per_bar = sec_per_beat * 4.0
        # Line duration approx: ~0.5 beat per spoken syllable in standard delivery
        duration_sec = round((total_spoken * 0.5 * 60.0) / max(30, bpm), 2)
        bars_at_bpm = round(duration_sec / sec_per_bar, 2)

        # Breath requirement structuring
        if total_spoken >= 18 or (total_spoken >= 14 and friction >= 65):
            breath_urgency = "HIGH (Requires designated [BREATH] or [QUICK BREATH] tag)"
            urgency_level = "HIGH"
            suggested_marker = "[साँस / Breath]"
        elif total_spoken >= 13 or duration_sec >= 2.0:
            breath_urgency = "MODERATE (Comfortable 1-bar pocket at 85-95 BPM)"
            urgency_level = "MODERATE"
            suggested_marker = "[विश्राम / Rest]"
        else:
            breath_urgency = "LOW (Ample breathing room, suitable for laid-back delivery)"
            urgency_level = "LOW"
            suggested_marker = "[Catch-breath]"

        breath_requirement = {
            "urgency": urgency_level,
            "duration_sec": duration_sec,
            "bars_at_bpm": bars_at_bpm,
            "suggested_marker": suggested_marker
        }

        # Pronunciation Risk Categorization
        if friction >= 75.0:
            pronunciation_risk = "GENUINE_DIFFICULTY"
        elif friction >= 50.0 and total_spoken >= 15:
            pronunciation_risk = "FAST_TEMPO_HAZARD"
        elif any("Colloquial" in a.get("note", "") for a in ambiguities) or any("खान्न" in clean_line or "गर्दिन" in clean_line for a in ambiguities):
            pronunciation_risk = "STYLISTIC_CHOICE"
        elif total_written > total_spoken:
            pronunciation_risk = "INTENTIONAL_POETIC_COMPRESSION"
        else:
            pronunciation_risk = "LOW_RISK"

        # Suggested Articulation Guidance
        if friction < 35.0:
            suggested_articulation = "Legato phrasing with continuous vowel support (मींड / Slur)."
        elif 35.0 <= friction < 60.0:
            suggested_articulation = "Balanced speech-level singing; crisp consonants with open vowel release."
        else:
            suggested_articulation = "Staccato delivery or rhythmic breath pause recommended to avoid articulatory collision."

        # Fetch syllable-matched alternative synonyms for key words
        lang_key = "hindi" if is_hindi else "nepali"
        alt_words = []
        for concept in ("love", "sorrow", "pride_struggle", "time_destiny"):
            found = self.synonym_suggester.suggest_alternatives(concept, target_syllables=2, language=lang_key)
            if found:
                alt_words.extend(found[:2])

        return {
            "text": clean_line,
            "written_aksharas": total_written,
            "spoken_syllables": total_spoken,
            "syllable_estimate": {
                "written_aksharas": total_written,
                "spoken_syllables": total_spoken,
                "rap_cadence": total_spoken
            },
            "schwa_deleted_count": total_written - total_spoken,
            "schwa_deletions": schwa_deletions,
            "friction_index": friction,
            "pronunciation_risk": pronunciation_risk,
            "breath_urgency": breath_urgency,
            "breath_requirement": breath_requirement,
            "suggested_articulation": suggested_articulation,
            "alternative_words": alt_words[:4],
            "syllable_tokens": syllable_tokens,
            "pronunciation_ambiguities": ambiguities
        }

    def _analyze_word_prosody(self, word: str, is_hindi: bool = False, spoken_mode: bool = True) -> Dict[str, Any]:
        """Analyze individual word with schwa deletion logic."""
        chars = list(word)
        n = len(chars)
        aksharas = []
        i = 0

        while i < n:
            ch = chars[i]
            if ch in self.DEVANAGARI_VOWELS:
                token = ch
                i += 1
                while i < n and chars[i] in (self.ANUSVARA, self.CHANDRABINDU):
                    token += chars[i]
                    i += 1
                aksharas.append({"text": token, "has_vowel": True, "vowel_type": "independent"})
            elif ch in self.CONSONANTS:
                token = ch
                i += 1
                # Check for conjuncts
                while i < n and chars[i] == self.VIRAMA:
                    token += chars[i]
                    i += 1
                    if i < n and chars[i] in self.CONSONANTS:
                        token += chars[i]
                        i += 1
                    else:
                        break

                # Check for dependent matra
                has_matra = False
                if i < n and (chars[i] in "ािीुूृेैोौ"):
                    token += chars[i]
                    has_matra = True
                    i += 1

                while i < n and chars[i] in (self.ANUSVARA, self.CHANDRABINDU):
                    token += chars[i]
                    i += 1

                aksharas.append({
                    "text": token,
                    "has_vowel": has_matra,
                    "is_virama_ended": token.endswith(self.VIRAMA)
                })
            elif re.match(r'[a-zA-Z]', ch):
                latin_token = ""
                while i < n and re.match(r'[a-zA-Z]', chars[i]):
                    latin_token += chars[i]
                    i += 1
                syl_count = self.english_module.count_syllables_english(latin_token) if hasattr(self.english_module, "count_syllables_english") else self.english_module.count_syllables(latin_token)
                syl_count = max(1, syl_count)
                for s_idx in range(syl_count):
                    part = latin_token if syl_count == 1 else f"{latin_token}_{s_idx+1}"
                    aksharas.append({
                        "text": part,
                        "has_vowel": True,
                        "is_virama_ended": False
                    })
            else:
                i += 1

        written_count = len(aksharas)
        spoken_syllables = [ak["text"] for ak in aksharas]
        schwa_deleted = []
        ambiguity = None

        if spoken_mode and written_count >= 2:
            # 1. Hindi Schwa Deletion Rule
            # In Hindi words like 'करना' (ka-ra-naa), the medial inherent 'a' is suppressed -> 'kar-naa' (2 syl)
            # In 'सपना' (sa-pa-naa) -> 'sap-naa' (2 syl)
            if is_hindi and written_count == 3:
                # If 1st akshara has inherent a, 2nd has inherent a, and 3rd has long matra:
                if not aksharas[0].get("has_vowel") and not aksharas[1].get("has_vowel") and aksharas[2].get("has_vowel"):
                    spoken_syllables = [aksharas[0]["text"] + aksharas[1]["text"], aksharas[2]["text"]]
                    schwa_deleted.append(f"Medial schwa deleted in '{word}' ({aksharas[1]['text']} attached to {aksharas[0]['text']})")

            # 2. Terminal Schwa Deletion in Spoken / Rap Performance
            # Colloquial words ending in inherent 'a' (e.g. 'रात' -> written 2 aksharas 'रा' + 'त', but spoken as 1 syllable 'रात्')
            if written_count >= 2 and not aksharas[-1].get("has_vowel") and not aksharas[-1].get("is_virama_ended"):
                # Classical singing pronounces full akshara, but rap/colloquial speech closes the syllable
                ambiguity = {
                    "word": word,
                    "classical_chhanda": written_count,
                    "spoken_rap_cadence": max(1, written_count - 1),
                    "note": f"Word '{word}' has terminal inherent 'a'. In classical Chhanda it is {written_count} aksharas; in spoken rap cadence it is pronounced with terminal schwa deletion as {max(1, written_count - 1)} syllable(s)."
                }
                # Attach terminal consonant to preceding syllable for spoken count
                merged = spoken_syllables[:-2] + [spoken_syllables[-2] + spoken_syllables[-1]]
                spoken_syllables = merged
                schwa_deleted.append(f"Terminal schwa deleted in '{word}'")

        spoken_count = len(spoken_syllables)

        return {
            "written_count": written_count,
            "spoken_count": spoken_count,
            "syllables": spoken_syllables,
            "schwa_deleted": schwa_deleted,
            "ambiguity": ambiguity
        }

    def calculate_friction_index(self, text: str) -> float:
        """
        Calculate consonant friction index (0 to 100).
        High scores (>60) mean tongue-twisting consonant clusters or rapid plosive transitions
        that impede fast vocal delivery or high-speed rap flows.
        Differentiates harsh obstruent clusters from smooth geminates (न्न, म्म, ल्ल) and
        liquid glides (य, र, ल, व) to prevent false-positive singability penalties.
        """
        all_clusters = re.findall(r'([क-ह])्([क-ह])', text)
        harsh_clusters = 0
        smooth_clusters = 0

        for c1, c2 in all_clusters:
            # Check geminates (e.g. न्न, म्म, ल्ल, स्स)
            if c1 == c2 and c1 in ("न", "म", "ल", "स"):
                smooth_clusters += 1
            # Check liquid glides / semivowels (e.g. च्या, ब्यु, स्यो, क्र, प्र, द्व)
            elif c2 in ("य", "व", "ल"):
                smooth_clusters += 1
            elif c2 == "र" and c1 in ("प", "क", "ग", "भ", "द"):
                smooth_clusters += 1
            else:
                harsh_clusters += 1

        # Count harsh retroflex consonants (ट, ठ, ड, ढ, ण, ष)
        retroflex = len(re.findall(r'[टठडढणष]', text))
        # Count sibilants (श, ष, स) and aspirates (ख, घ, छ, झ, ठ, ढ, थ, ध, फ, भ)
        sibilants_aspirates = len(re.findall(r'[शषसखघछझठढथधफभ]', text))

        words = len(text.split()) or 1
        density = (harsh_clusters * 20.0 + smooth_clusters * 4.0 + retroflex * 5.0 + sibilants_aspirates * 3.5) / words
        return round(min(100.0, max(5.0, density * 6.5)), 1)
