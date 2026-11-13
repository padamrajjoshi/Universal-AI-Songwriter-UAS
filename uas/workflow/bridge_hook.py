"""Bridge and Hook Development Module.

Creates dynamic musical transitions, high-impact emotional bridges (सङ्गम),
and memorable vocal hooks / catchphrases for peak listener retention.
"""

from typing import List, Dict, Any, Optional
from uas.languages import get_language_module
from uas.core.enums import LanguageMode, Genre, SongSectionType, VocalCue
from uas.core.models import SongSection, LyricLine


class BridgeHookStudio:
    """Specialized studio for crafting impactful bridges and unforgettable hooks."""

    def generate_bridge(
        self,
        language_mode: LanguageMode = LanguageMode.NEPALI,
        genre: Genre = Genre.ROMANTIC,
        vocal_assignment: VocalCue = VocalCue.BOTH
    ) -> SongSection:
        """Create a climax-building bridge that departs harmonically and lyrically."""
        module = get_language_module(language_mode)

        if language_mode == LanguageMode.NEPALI:
            lines_text = [
                "यदि कहिल्यै हुरी आएर बाटो भुले पनि",
                "मेरो हात नछोड्नु तिमी संसार रोए पनि",
                "यो धड्कन तिम्रो, यो श्वास तिम्रो, सबै तिम्रै नाममा",
                "उज्यालो बनौँ हामी दुई आज यो साँझमा!"
            ]
        elif language_mode == LanguageMode.HINDI:
            lines_text = [
                "चाहे लाख ज़माना रूठे, साथ न छूटेगा",
                "दिल का ये नाज़ुक धागा कभी न टूटेगा",
                "मेरी हर इक धड़कन तुझसे, मेरी हर इक दुआ तुझसे",
                "अब जुदा न कर सकेगी ये दुनिया मुझको तुझसे!"
            ]
        elif language_mode == LanguageMode.ENGLISH:
            lines_text = [
                "When the world tries to pull us both into the storm",
                "I will wrap you in my arms and keep you safe and warm",
                "No higher mountain, no ocean too deep or wide",
                "Nothing can tear me away from your side!"
            ]
        else:
            # Bilingual
            lines_text = [
                "संसार सारा बिरानो भए पनि, I won't let go",
                "तिम्रै काखमा बिसाउँछु म my every joy and woe",
                "Through the darkest night we will rise above the pain",
                "हाम्रो चोखो माया will bloom like flowers after rain!"
            ]

        lyric_lines = [
            LyricLine(
                text=l,
                language=language_mode.value,
                vocal_cue=vocal_assignment,
                syllable_count=module.count_syllables(l),
                matra_count=module.calculate_matras(l),
            )
            for l in lines_text
        ]

        return SongSection(
            section_type=SongSectionType.BRIDGE,
            custom_title="Bridge (सङ्गम / Climax)",
            vocal_assignment=vocal_assignment,
            language=language_mode.value,
            lines=lyric_lines,
            performance_notes="Dynamic vocal peak. Drums build to a crescendo; vocals swell with emotional vulnerability and power before dropping into the final Chorus."
        )

    def generate_hooks(
        self,
        concept: str,
        language_mode: LanguageMode = LanguageMode.NEPALI
    ) -> List[Dict[str, str]]:
        """Generate 5 distinct hook archetypes (Anthem, Staccato, Conversational, Call-Response, Hypnotic)."""
        if language_mode == LanguageMode.NEPALI:
            return [
                {
                    "archetype": "Melodic Anthem Hook",
                    "type": "Melodic Anthem",
                    "text": "उड्छु म आज आकाशमा, रोक्दैन यो बतासले, जित्छौँ हामी संसार!",
                    "vocal_direction": "Soaring, chest-dominant mix with wide vocal leaps on 'आकाशमा'."
                },
                {
                    "archetype": "Rhythmic Staccato Hook",
                    "type": "Rhythmic Staccato",
                    "text": "उठ, लड, जित, हिँड / रोक्ने जति सबैलाई भित्तामा भिड!",
                    "vocal_direction": "Punchy 16th-note pocket, percussive consonants (ट, ड), sharp transients."
                },
                {
                    "archetype": "Conversational Raw Hook",
                    "type": "Conversational Raw",
                    "text": "साँच्चै भनूँ भने, मलाई पनि डर लाग्छ कहिलेकाहीँ...",
                    "vocal_direction": "Intimate, close-mic speech-level vulnerability, low resonance."
                },
                {
                    "archetype": "Call-and-Response Hook",
                    "type": "Call-and-Response",
                    "text": "Lead: हाम्रो देश? / Backing: हाम्रो शान! / Lead: हाम्रो माटो? / Backing: हाम्रो स्वाभिमान!",
                    "vocal_direction": "Anthemic lead prompt followed by explosive gang vocal response."
                },
                {
                    "archetype": "Minimalist Hypnotic Hook",
                    "type": "Minimalist Hypnotic",
                    "text": "रात ढल्यो... मन जल्यो... फेरि पनि... रात ढल्यो...",
                    "vocal_direction": "Trance-like circular repetition with heavy reverb and delay tail."
                }
            ]
        elif language_mode == LanguageMode.HINDI:
            return [
                {
                    "archetype": "Melodic Anthem Hook",
                    "type": "Bollywood Anthem Hook",
                    "text": "तू ही मेरी धड़कन, तू ही मेरा जहाँ, आसमां छू लेंगे हम!",
                    "vocal_direction": "Lush melodic extension on 'जहाँ', full dynamic belt."
                },
                {
                    "archetype": "Rhythmic Staccato Hook",
                    "type": "Rhythmic Staccato",
                    "text": "रोक सके तो रोक ले, आज चला ये कारवाँ, काट दे ज़ंजीरें!",
                    "vocal_direction": "Aggressive syncopated cadence, sharp consonant attacks."
                },
                {
                    "archetype": "Conversational Raw Hook",
                    "type": "Sufi Lyrical Hook",
                    "text": "सच कहूँ तो आज भी दिल तेरी राह तकता है ख़ामोशी में...",
                    "vocal_direction": "Tender conversational confession, subtle vocal fry and breath."
                },
                {
                    "archetype": "Call-and-Response Hook",
                    "type": "Call-and-Response",
                    "text": "Lead: कौन है यहाँ? / Backing: हम हैं यहाँ! / Lead: किसका है जहाँ? / Backing: अपना जहाँ!",
                    "vocal_direction": "Staccato shout lead answered by stadium choir backing."
                },
                {
                    "archetype": "Minimalist Hypnotic Hook",
                    "type": "Pop Dance Catchphrase",
                    "text": "दिल धड़क धड़क बोले... बस तेरा नाम... बस तेरा नाम...",
                    "vocal_direction": "Repetitive rhythmic pulse with hypnotic sub-bass groove."
                }
            ]
        elif language_mode == LanguageMode.ENGLISH:
            return [
                {
                    "archetype": "Melodic Anthem Hook",
                    "type": "Melodic Anthem",
                    "text": "Forever starts tonight, right where we stand under the open sky!",
                    "vocal_direction": "Wide register lift, sustained pure vowels."
                },
                {
                    "archetype": "Rhythmic Staccato Hook",
                    "type": "Rhythmic Staccato",
                    "text": "Run it back, break the track, never look behind!",
                    "vocal_direction": "Crisp plosives, tight on-beat groove."
                },
                {
                    "archetype": "Conversational Raw Hook",
                    "type": "Indie Hook",
                    "text": "Truth is, I still check my phone hoping it's your name...",
                    "vocal_direction": "Whispered near-spoken delivery, zero vibrato."
                },
                {
                    "archetype": "Call-and-Response Hook",
                    "type": "Call-and-Response",
                    "text": "Lead: Who got the fire? / Backing: We got the fire! / Lead: Higher! / Backing: Louder!",
                    "vocal_direction": "Interactive chant dynamic."
                },
                {
                    "archetype": "Minimalist Hypnotic Hook",
                    "type": "Pop Earworm Hook",
                    "text": "In the dark... with the spark... in the dark... with the spark...",
                    "vocal_direction": "Mesmerizing circular groove."
                }
            ]
        else:
            return [
                {
                    "archetype": "Melodic Anthem Hook",
                    "type": "Bilingual Anthem Hook",
                    "text": "मेरो मुटुको धड्कन, you're the only one I see under this sky!",
                    "vocal_direction": "Seamless code-switch on melodic crest."
                },
                {
                    "archetype": "Rhythmic Staccato Hook",
                    "type": "Rhythmic Staccato",
                    "text": "उठ, लड, don't stop, let the whole world drop!",
                    "vocal_direction": "Rapid bilingual code-switching cadence."
                },
                {
                    "archetype": "Conversational Raw Hook",
                    "type": "Conversational Raw",
                    "text": "साँच्चै भनूँ भने, I still miss the days we talked all night...",
                    "vocal_direction": "Intimate acoustic vocal tone."
                },
                {
                    "archetype": "Call-and-Response Hook",
                    "type": "Call-and-Response",
                    "text": "Lead: हाम्रो देश? / Backing: Our pride! / Lead: हाम्रो शान? / Backing: Worldwide!",
                    "vocal_direction": "Bilingual stadium crowd dynamic."
                },
                {
                    "archetype": "Minimalist Hypnotic Hook",
                    "type": "Minimalist Hypnotic",
                    "text": "रात ढल्यो... fade away... रात ढल्यो... stay awake...",
                    "vocal_direction": "Trance-inducing alternating chant."
                }
            ]
