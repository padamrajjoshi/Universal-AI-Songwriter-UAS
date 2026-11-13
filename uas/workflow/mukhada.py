"""Mukhada Creation Studio Module.

Generates multiple professionally differentiated Mukhada (Chorus / स्थायी) variations
across distinct lyrical archetypes, complete with syllable counts, matras,
rhyme schemes, and singability evaluation.
"""

from typing import List, Dict, Any, Optional
from uas.languages import get_language_module
from uas.core.enums import LanguageMode, Genre
from uas.core.models import MukhadaVariation
from uas.intelligence.syllables import SyllableAnalyzer
from uas.intelligence.rhymes import RhymeEngine
from uas.intelligence.pronunciation import PronunciationAnalyzer


class MukhadaStudio:
    """Specialized studio engine for generating and refining song refrains and hooks."""

    ARCHETYPES = [
        {
            "id": 1,
            "archetype": "Hook-First Pop Punch",
            "desc": "High-energy, memorable hook line right from bar 1, designed for instant earworm recall."
        },
        {
            "id": 2,
            "archetype": "Sugam Sangeet / Classical Soul",
            "desc": "Deep literary poetic beauty, graceful melodic phrasing, and rich emotional imagery."
        },
        {
            "id": 3,
            "archetype": "Cinematic Storyteller / Intimate Question",
            "desc": "Thought-provoking emotional inquiry that draws the listener deep into the narrative."
        },
        {
            "id": 4,
            "archetype": "Acoustic Minimalist / Gentle Groove",
            "desc": "Conversational, understated, tender vocal phrasing suitable for acoustic guitar or piano."
        }
    ]

    def __init__(self, default_language: LanguageMode = LanguageMode.NEPALI):
        self.default_language = default_language
        self.syllable_analyzer = SyllableAnalyzer(default_language)
        self.rhyme_engine = RhymeEngine(default_language)
        self.pronunciation_analyzer = PronunciationAnalyzer(default_language)

    def generate_variations(
        self,
        concept: str,
        language_mode: LanguageMode = LanguageMode.NEPALI,
        genre: Genre = Genre.ROMANTIC
    ) -> List[MukhadaVariation]:
        """Generate 4 distinct, production-quality Mukhada variations."""
        module = get_language_module(language_mode)
        variations: List[MukhadaVariation] = []

        # Curated archetypal templates based on language
        if language_mode == LanguageMode.NEPALI:
            template_bank = [
                {
                    "title": "तिमी नै मेरो माया (Hook-First Pop)",
                    "lines": [
                        "तिमी नै मेरो माया, तिमी नै मेरो धड्कन",
                        "जुनेली रातमा हाँस्छ तिम्रै मीठो यो जीवन",
                        "आऊ न नजिकै बस, बोल न मीठो भाका",
                        "सधैंलाई तिम्रै नाममा खोल्छु म दुई आँखा"
                    ],
                    "tip": "Sing with upbeat syncopation on 'तिमी नै मेरो'. Keep the rhythm punchy."
                },
                {
                    "title": "मनको बाँसुरी (Sugam Sangeet Classical)",
                    "lines": [
                        "मेरो मनको बाँसुरीमा तिम्रै मीठो धुन छ",
                        "तिमी बिना यो मुटु आज किन शून्य हुन्छ?",
                        "बादलपारिको डाँडामा साँझको घाम झैं",
                        "तिमी नै हौ मेरो संसार मायालु तिमी नै"
                    ],
                    "tip": "Deliver with warm chest voice, allowing the melody to linger on 'धून छ' and 'हुन्छ'."
                },
                {
                    "title": "कता हरायो त्यो सपना (Cinematic Storyteller)",
                    "lines": [
                        "बतासले सोध्छ मलाई तिम्रो खबर आज",
                        "कता हरायो त्यो सपना, कता पुग्यो साँझ?",
                        "छाया मात्रै बाँकी रह्यो यो मुटुको बगरमा",
                        "तिम्रै यादमा रुमल्लिन्छु हरेक नयाँ शहरमा"
                    ],
                    "tip": "Introspective, dynamic vocal build; start with an intimate whisper and open up on line 3."
                },
                {
                    "title": "साँझको छहारी (Acoustic Minimalist)",
                    "lines": [
                        "तिमी छौ र त यो जीवन सुन्दर लाग्छ",
                        "तिम्रो हात समाउँदा डर सबै भाग्छ",
                        "चौतारीको शीतल हावा जस्तै तिम्रो साथ",
                        "बिती जाओस् तिम्रै काखमा मेरो जुनेली रात"
                    ],
                    "tip": "Fingerpicked acoustic guitar accompaniment. Keep vocal breathy and close to the mic."
                }
            ]
        elif language_mode == LanguageMode.HINDI:
            template_bank = [
                {
                    "title": "तू ही मेरी आरज़ू (Hook-First Pop)",
                    "lines": [
                        "तू ही मेरी आरज़ू है, तू ही मेरी धड़कन",
                        "तेरे बिना सूना लागे ये सारा जीवन",
                        "थाम ले तू हाथ मेरा, कह दे दिल की बात",
                        "तेरे संग ही गुज़रेगी अब मेरी हर इक रात"
                    ],
                    "tip": "Punchy vocal delivery on 'तू ही मेरी', modern contemporary pop beat."
                },
                {
                    "title": "इश्क़ का कारवाँ (Ghazal / Sufi Soul)",
                    "lines": [
                        "तेरी आँखों के समंदर में उतरना है मुझे",
                        "तेरे पहलू में बिखरना है, सँवरना है मुझे",
                        "ज़िंदगी नाम तेरे मैंने लिख दी है सनम",
                        "तेरे साए में हर इक लम्हा गुज़ारना है मुझे"
                    ],
                    "tip": "Sing with delicate meend (glides) and emotional vulnerability."
                },
                {
                    "title": "ख़्वाबों का शहर (Cinematic Storyteller)",
                    "lines": [
                        "क्या यही वो राह है जो तेरी ओर जाती है?",
                        "हवा भी जब गुज़रती है तेरी खुशबू लाती है",
                        "एक अजब सा सोज़ है दिल की हर इक धड़कन में",
                        "तेरी तस्वीर ही अब मेरी नज़र में आती है"
                    ],
                    "tip": "Cinematic strings backing. Begin softly, build dynamics towards the hook."
                },
                {
                    "title": "चाँदनी की ओट में (Acoustic Minimalist)",
                    "lines": [
                        "तू मिले तो हर अंधेरा रोशनी बन जाता है",
                        "दर्द भी तेरे करम से ज़िंदगी बन जाता है",
                        "बस यूँ ही बैठे रहो तुम सामने मेरे सदा",
                        "देखकर तुझको मेरा दिल सादगी बन जाता है"
                    ],
                    "tip": "Pure acoustic vibe; tender vocal tone with gentle vocal vibrato on endings."
                }
            ]
        elif language_mode == LanguageMode.ENGLISH:
            template_bank = [
                {
                    "title": "Gravity & Light (Hook-First Pop)",
                    "lines": [
                        "You’re the gravity that pulls me through the dark",
                        "You’re the fire, you’re the ever-burning spark",
                        "Hold on tight, never let the rhythm fade away",
                        "I am yours, forever standing here today"
                    ],
                    "tip": "High energy chorus punch; open chest voice hitting the downbeat."
                },
                {
                    "title": "Echoes in the Rain (Cinematic Ballad)",
                    "lines": [
                        "Whispers in the silence calling out your name",
                        "Standing by the window watching winter rain",
                        "Every single memory etched into my skin",
                        "Tell me where does healing end and love begin?"
                    ],
                    "tip": "Intimate vocal tone, dynamic swell into the fourth line."
                },
                {
                    "title": "Midnight Drive (Indie / Acoustic)",
                    "lines": [
                        "Two headlights cutting through the midnight fog",
                        "Singing all the words to an old nostalgic song",
                        "I don't need a map when you are by my side",
                        "Just you and me along this golden highway ride"
                    ],
                    "tip": "Laid-back, conversational indie phrasing with natural speech rhythm."
                },
                {
                    "title": "Safe Haven (Acoustic Soul)",
                    "lines": [
                        "You are my shelter when the tempest starts to roar",
                        "You are the anchor on this quiet, peaceful shore",
                        "Take my hand, we will face the storm together now",
                        "I’ll protect this love, I make this solemn vow"
                    ],
                    "tip": "Warm, resonant tone with gentle acoustic guitar strumming."
                }
            ]
        else:
            # Bilingual (Nepali/Hindi + English)
            template_bank = [
                {
                    "title": "माया in My Heart (Bilingual Pop Hook)",
                    "lines": [
                        "मेरो मुटुको धड्कन तिमी, you are my only light",
                        "अँध्यारो यो रातमा you make the stars shine bright",
                        "आऊ न बस नजिकै, don't let me slip away",
                        "सधैंभरि तिम्रै साथ, forever and a day"
                    ],
                    "tip": "Seamless transitions between Nepali and English; keep the tempo upbeat and playful."
                },
                {
                    "title": "तेरे बिना (Hindi-English Fusion)",
                    "lines": [
                        "तेरे बिना ये ज़िंदगी feels like an empty room",
                        "तेरी हँसी से खिल उठता my garden into bloom",
                        "Don't say goodbye, just hold me through the night",
                        "तू ही मेरी सुबह है, my everlasting light"
                    ],
                    "tip": "Smooth urban R&B feel with soulful delivery."
                },
                {
                    "title": "देउराली र तिमी (Folk-Indie Blend)",
                    "lines": [
                        "डाँडापारि घाम झुल्यो, shadows fall across the hill",
                        "तिमी बिना मेरो मन is standing quiet and still",
                        "Call my name across the valley, सुनिने छ भाका",
                        "खोजी रहन्छ तिमीलाई नै यी मेरा दुई आँखा"
                    ],
                    "tip": "Folk flute and acoustic guitar blending into a global indie groove."
                },
                {
                    "title": "Forever & Ever (Harmonized Bilingual)",
                    "lines": [
                        "तिम्रै मायाले बाँधेको छ मेरो यो संसार",
                        "In your eyes I found my home, my true and only star",
                        "साथ कहिल्यै नछुटोस्, through sunshine and through rain",
                        "तिम्रै काखमा मेटिन्छ my every sorrow and pain"
                    ],
                    "tip": "Dual vocal harmony on the English tags."
                }
            ]

        for idx, item in enumerate(template_bank):
            lines = item["lines"]
            arch_meta = self.ARCHETYPES[idx % len(self.ARCHETYPES)]

            syl_counts = [module.count_syllables(l) for l in lines]
            matra_counts = [module.calculate_matras(l) for l in lines]
            rhyme_res = self.rhyme_engine.analyze_stanza_rhymes(lines, language_mode)
            pron_res = self.pronunciation_analyzer.analyze_singability(lines, language_mode)

            variations.append(MukhadaVariation(
                variation_id=arch_meta["id"],
                title=item["title"],
                archetype=arch_meta["archetype"],
                lines=lines,
                syllable_counts=syl_counts,
                matra_counts=matra_counts,
                rhyme_scheme=rhyme_res.detected_scheme,
                emotional_resonance=arch_meta["desc"],
                singability_score=pron_res.singability_index,
                vocal_tip=item["tip"],
            ))

        return variations

    def evaluate_hook_metrics(
        self,
        lines: List[str],
        language_mode: LanguageMode = LanguageMode.NEPALI
    ) -> Dict[str, Any]:
        """
        Evaluate hook/mukhada lines quantitatively across 5 key dimensions:
        Catchiness, Simplicity, Emotional Impact, Repetition Quality, and Singability.
        """
        clean_lines = [l.strip() for l in lines if l.strip()]
        if not clean_lines:
            return {
                "overall_hook_score": 0.0,
                "catchiness_score": 0.0,
                "simplicity_score": 0.0,
                "emotional_impact": 0.0,
                "repetition_quality": 0.0,
                "singability_score": 0.0,
                "strengths": [],
                "weaknesses": ["No hook lines provided."]
            }

        module = get_language_module(language_mode)
        syl_counts = [module.count_syllables(l) for l in clean_lines]
        pron_res = self.pronunciation_analyzer.analyze_singability(clean_lines, language_mode)
        rhyme_res = self.rhyme_engine.analyze_stanza_rhymes(clean_lines, language_mode)

        # 1. Simplicity: Ideal hook lines are between 8 and 14 syllables with low variance
        avg_syl = sum(syl_counts) / len(syl_counts)
        simplicity_penalty = abs(avg_syl - 11.0) * 4.0
        simplicity = max(40.0, min(100.0, 100.0 - simplicity_penalty))

        # 2. Catchiness: High rhyme quality + rhythmic uniformity
        catchiness = (rhyme_res.tukbandi_qafiya_quality * 0.6) + (simplicity * 0.4)

        # 3. Repetition Quality: Check repeated words, phonetic refrains
        all_words = []
        for l in clean_lines:
            all_words.extend(l.split())
        unique_words = set(all_words)
        repeat_ratio = 1.0 - (len(unique_words) / max(1, len(all_words)))
        # Ideal repetition is between 15% and 35%
        repetition_quality = 90.0 if 0.15 <= repeat_ratio <= 0.40 else (75.0 if repeat_ratio < 0.15 else 60.0)

        # 4. Emotional Impact: Based on vocabulary richness and rhyme strength
        emotional_impact = min(100.0, 70.0 + (rhyme_res.tukbandi_qafiya_quality * 0.3))

        # 5. Singability: From pronunciation analyzer
        singability = pron_res.singability_index

        # Overall weighted hook score
        overall = round(
            (catchiness * 0.30) +
            (simplicity * 0.20) +
            (emotional_impact * 0.20) +
            (repetition_quality * 0.15) +
            (singability * 0.15),
            1
        )

        strengths = []
        weaknesses = []

        if catchiness >= 80:
            strengths.append("High earworm potential with clean rhyme resolution.")
        else:
            weaknesses.append("Hook could benefit from tighter end rhymes.")

        if simplicity >= 80:
            strengths.append("Syllable length is concise and easily memorable.")
        else:
            weaknesses.append("Lines are somewhat wordy for maximum crowd recall.")

        if singability >= 80:
            strengths.append("Effortless vocal phrasing with open vowels.")
        else:
            weaknesses.append("Contains consonant clusters that may hinder fast vocal delivery.")

        return {
            "overall_hook_score": overall,
            "catchiness_score": round(catchiness, 1),
            "simplicity_score": round(simplicity, 1),
            "emotional_impact": round(emotional_impact, 1),
            "repetition_quality": round(repetition_quality, 1),
            "singability_score": round(singability, 1),
            "strengths": strengths,
            "weaknesses": weaknesses
        }
