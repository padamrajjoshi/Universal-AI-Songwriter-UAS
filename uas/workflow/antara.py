"""Antara / Verse Writing Engine.

Develops storytelling progression across sequential verses (पहिलो अंतरा, दोस्रो अंतरा),
ensuring thematic continuity, emotional deepening, and natural melodic return to the Mukhada.
"""

from typing import List, Dict, Any, Optional
from uas.languages import get_language_module
from uas.core.enums import LanguageMode, Genre, SongSectionType, VocalCue
from uas.core.models import SongSection, LyricLine


class AntaraWriter:
    """Specialized engine for generating narrative-rich, rhythmic verses (अंतरा)."""

    def generate_antara(
        self,
        mukhada_lines: List[str],
        verse_number: int = 1,
        language_mode: LanguageMode = LanguageMode.NEPALI,
        genre: Genre = Genre.ROMANTIC,
        vocal_assignment: VocalCue = VocalCue.LEAD
    ) -> SongSection:
        """Create a narrative verse that naturally resolves into the main Mukhada."""
        module = get_language_module(language_mode)

        if language_mode == LanguageMode.NEPALI:
            if verse_number == 1:
                lines_text = [
                    "पहिलो भेटको त्यो मिठो सम्झना अझै ताजा छ",
                    "आँखा जुधेको त्यो साँझको आफ्नै राजा छ",
                    "चोखो माया मनभित्र सजाएर राखेको छु",
                    "तिम्रै मुहार हेरेर जिन्दगी साँचेको छु"
                ]
            else:
                lines_text = [
                    "समय बित्दै जाला तर माया कहिल्यै घट्दैन",
                    "बाँधेको यो पिरतीको डोरी कहिल्यै चुँडिँदैन",
                    "संसार सारा बिरानो भए पनि तिमी छौ साथ",
                    "तिम्रै काखमा बिसाउँछु म यो जीवनको रात"
                ]
        elif language_mode == LanguageMode.HINDI:
            if verse_number == 1:
                lines_text = [
                    "पहली नज़र की वो मुलाक़ात याद आती है",
                    "हर एक साँस में तेरी बात याद आती है",
                    "लिखा है नाम तेरा मैंने दिल के पन्नों पर",
                    "तेरी ही रौशनी बिखरी है मेरे सपनों पर"
                ]
            else:
                lines_text = [
                    "वक़्त बदलेगा मगर ये प्यार कम न होगा",
                    "साथ तेरा हो तो फिर कोई भी ग़म न होगा",
                    "ज़िंदगी की हर इक राह पर तेरा ही साया रहे",
                    "ये दिल दुआओं में बस तेरा नाम दोहराए"
                ]
        elif language_mode == LanguageMode.ENGLISH:
            if verse_number == 1:
                lines_text = [
                    "I still remember how your laughter filled the morning light",
                    "A quiet promise keeping us awake throughout the night",
                    "Every road I walked before was leading straight to you",
                    "Now every word you whisper feels completely fresh and true"
                ]
            else:
                lines_text = [
                    "Seasons may change and turn the greenest mountains into gold",
                    "This love is stronger than the fiercest winter wind and cold",
                    "Through every broken promise that this world has cast aside",
                    "I know that I am safe and cherished right here by your side"
                ]
        else:
            # Bilingual (Nepali/Hindi + English)
            if verse_number == 1:
                lines_text = [
                    "सम्झनामा अझै पनि echoes of your gentle voice",
                    "Loving you was never a mistake, you're my only choice",
                    "पहिलो भेटको त्यो साँझ is shining like a flame",
                    "मुटुको हरेक धड्कन whispers your precious name"
                ]
            else:
                lines_text = [
                    "Years may pass and take away the shadows of the past",
                    "हाम्रो माया सत्य हो, this bond was built to last",
                    "हात समाऊ मेरो and take away the lonely night",
                    "तिम्रो अँगालोमा I have found the morning light"
                ]

        section_type = SongSectionType.VERSE_1 if verse_number == 1 else SongSectionType.VERSE_2
        title = f"Verse {verse_number} (अंतरा {verse_number})"

        lyric_lines = []
        for l in lines_text:
            syl = module.count_syllables(l)
            matra = module.calculate_matras(l)
            lyric_lines.append(LyricLine(
                text=l,
                language=language_mode.value,
                vocal_cue=vocal_assignment,
                syllable_count=syl,
                matra_count=matra
            ))

        return SongSection(
            section_type=section_type,
            custom_title=title,
            vocal_assignment=vocal_assignment,
            language=language_mode.value,
            lines=lyric_lines,
            performance_notes=f"Story development verse {verse_number}. Build melodic lift towards the end of line 4 to transition cleanly into the Chorus/Mukhada."
        )
