"""Alternative Word Suggestion Engine for Rhythmic Fitting.

When a word or phrase violates the desired syllable count or creates metric instability,
this engine provides context-sensitive, meaning-preserving synonym alternatives
categorized by exact syllable lengths (1, 2, 3, 4 syllables) for Nepali and Hindi.
"""

from typing import List, Dict, Any, Optional
import unicodedata


class AlternativeWordSuggester:
    """Finds syllable-matched lyrical synonyms to resolve metric and rhythm clashes."""

    # Curated Thesaurus categorized by concept, language, and spoken syllable length
    LYRICAL_THESAURUS: Dict[str, Dict[str, Dict[int, List[Dict[str, str]]]]] = {
        "nepali": {
            "love": {
                1: [
                    {"word": "प्रित", "nuance": "Folk, classic affectionate bond", "rhyme_key": "it"},
                    {"word": "स्नेह", "nuance": "Pure, tender affection", "rhyme_key": "eh"}
                ],
                2: [
                    {"word": "माया", "nuance": "Universal, emotional Nepali love", "rhyme_key": "aya"},
                    {"word": "पिरती", "nuance": "Folk, heartfelt romance", "rhyme_key": "ti"},
                    {"word": "चाहना", "nuance": "Longing, desire", "rhyme_key": "na"}
                ],
                3: [
                    {"word": "आकर्षण", "nuance": "Magnetic allure", "rhyme_key": "an"},
                    {"word": "अनुराग", "nuance": "Deep classical devotion", "rhyme_key": "ag"},
                    {"word": "सद्भाव", "nuance": "Mutual warmth and harmony", "rhyme_key": "av"}
                ],
                4: [
                    {"word": "अगाध माया", "nuance": "Boundless, fathomless love", "rhyme_key": "aya"},
                    {"word": "हृदयको भाव", "nuance": "Direct poetic emotion of the heart", "rhyme_key": "av"}
                ]
            },
            "sorrow": {
                1: [
                    {"word": "शोक", "nuance": "Heavy mourning", "rhyme_key": "ok"},
                    {"word": "पिर", "nuance": "Heartache, folk sorrow", "rhyme_key": "ir"},
                    {"word": "खत", "nuance": "Wound, scar", "rhyme_key": "at"}
                ],
                2: [
                    {"word": "आँसु", "nuance": "Tears, physical crying", "rhyme_key": "su"},
                    {"word": "पीडा", "nuance": "Deep emotional or physical anguish", "rhyme_key": "da"},
                    {"word": "व्यथा", "nuance": "Poetic lamentation, untold grief", "rhyme_key": "tha"},
                    {"word": "विरह", "nuance": "Longing of separation", "rhyme_key": "ah"}
                ],
                3: [
                    {"word": "एक्लोपन", "nuance": "Solitude, loneliness", "rhyme_key": "an"},
                    {"word": "छटपटी", "nuance": "Restlessness, despair", "rhyme_key": "ti"},
                    {"word": "उदासी", "nuance": "Gloomy melancholy", "rhyme_key": "si"}
                ],
                4: [
                    {"word": "घाइते मुटु", "nuance": "Severely wounded heart", "rhyme_key": "tu"},
                    {"word": "निराशाको बादल", "nuance": "Dark cloud of hopelessness", "rhyme_key": "al"}
                ]
            },
            "pride_struggle": {
                1: [
                    {"word": "शिर", "nuance": "Head held high, dignity", "rhyme_key": "ir"},
                    {"word": "जोस", "nuance": "Youthful fire, vigor", "rhyme_key": "os"},
                    {"word": "दम", "nuance": "Breath, physical stamina", "rhyme_key": "am"}
                ],
                2: [
                    {"word": "अंगार", "nuance": "Smoldering ember, latent fire", "rhyme_key": "ar"},
                    {"word": "चट्टान", "nuance": "Mountain granite, unbending", "rhyme_key": "an"},
                    {"word": "पौरख", "nuance": "Hard toil, earned triumph", "rhyme_key": "akh"},
                    {"word": "खुकुरी", "nuance": "Gurkha blade, lethal courage", "rhyme_key": "ri"}
                ],
                3: [
                    {"word": "स्वाभिमान", "nuance": "Uncompromised self-respect", "rhyme_key": "an"},
                    {"word": "सङ्घर्ष", "nuance": "Prolonged historic struggle", "rhyme_key": "sha"},
                    {"word": "बलिदान", "nuance": "Supreme sacrifice", "rhyme_key": "an"}
                ],
                4: [
                    {"word": "अविचलित", "nuance": "Unshaken, rock-steady", "rhyme_key": "it"},
                    {"word": "शून्य देखि शिखर", "nuance": "From zero to the pinnacle", "rhyme_key": "ar"}
                ]
            }
        },
        "hindi": {
            "love": {
                1: [
                    {"word": "प्यार", "nuance": "Everyday romantic warmth", "rhyme_key": "ar"},
                    {"word": "इश्क़", "nuance": "Intense, Urdu-rooted passion", "rhyme_key": "shq"},
                    {"word": "रूह", "nuance": "Spiritual, soul connection", "rhyme_key": "ooh"}
                ],
                2: [
                    {"word": "चाहत", "nuance": "Yearning, tender longing", "rhyme_key": "at"},
                    {"word": "उल्फ़त", "nuance": "Poetic, vintage romantic affection", "rhyme_key": "at"},
                    {"word": "राब्ता", "nuance": "Unspoken soulful bond", "rhyme_key": "ta"}
                ],
                3: [
                    {"word": "मोहब्बत", "nuance": "Grand Bollywood devotion", "rhyme_key": "at"},
                    {"word": "दीवानगी", "nuance": "Feverish obsession, madness", "rhyme_key": "gi"},
                    {"word": "आफ़रीन", "nuance": "Breathtaking praise", "rhyme_key": "in"}
                ]
            },
            "pride_struggle": {
                1: [
                    {"word": "ताश", "nuance": "House of cards / gamble", "rhyme_key": "ash"},
                    {"word": "ताज", "nuance": "Crown, sovereignty", "rhyme_key": "aaj"},
                    {"word": "ख़ार", "nuance": "Thorn, hostile obstacle", "rhyme_key": "aar"}
                ],
                2: [
                    {"word": "ज़मीर", "nuance": "Conscience, moral soul", "rhyme_key": "eer"},
                    {"word": "खंजर", "nuance": "Curved dagger, betrayal", "rhyme_key": "ar"},
                    {"word": "सिफ़र", "nuance": "Absolute zero, cipher", "rhyme_key": "ar"},
                    {"word": "राज़", "nuance": "Rule / reign or mystery", "rhyme_key": "aaz"}
                ],
                3: [
                    {"word": "सल्तनत", "nuance": "Sovereign kingdom, legacy", "rhyme_key": "at"},
                    {"word": "मुक़द्दर", "nuance": "Predestined fate", "rhyme_key": "ar"},
                    {"word": "हौसला", "nuance": "Courage, fortitude", "rhyme_key": "la"}
                ]
            }
        }
    }

    def suggest_alternatives(
        self,
        target_concept: str,
        target_syllables: int,
        language: str = "nepali"
    ) -> List[Dict[str, Any]]:
        """
        Suggest words that match the desired syllable count while preserving conceptual essence.
        """
        lang_key = "hindi" if "hindi" in language.lower() else "nepali"
        thesaurus = self.LYRICAL_THESAURUS.get(lang_key, {})

        matched_words = []
        concept_key = target_concept.lower()

        # Search matching concept or all concepts if broad
        for c_name, syl_dict in thesaurus.items():
            if concept_key in c_name or c_name in concept_key or concept_key == "all":
                candidates = syl_dict.get(target_syllables, [])
                for cand in candidates:
                    matched_words.append({
                        "word": cand["word"],
                        "syllables": target_syllables,
                        "concept": c_name,
                        "nuance": cand["nuance"],
                        "rhyme_key": cand["rhyme_key"],
                        "language": lang_key
                    })

        # Fallback to neighboring syllable counts (+/- 1) if exact match not found
        if not matched_words:
            for delta in (1, -1):
                alt_syl = target_syllables + delta
                for c_name, syl_dict in thesaurus.items():
                    candidates = syl_dict.get(alt_syl, [])
                    for cand in candidates:
                        matched_words.append({
                            "word": cand["word"],
                            "syllables": alt_syl,
                            "concept": c_name,
                            "nuance": f"{cand['nuance']} (Note: {alt_syl} syllables, off by {delta})",
                            "rhyme_key": cand["rhyme_key"],
                            "language": lang_key
                        })

        return matched_words

    suggest_synonyms = suggest_alternatives
