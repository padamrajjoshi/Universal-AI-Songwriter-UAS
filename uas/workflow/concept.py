"""Song Concept Development Module.

Translates seeds of an idea into rich musical themes, storytelling perspectives,
audience targeting, and multi-option song titles.
"""

from typing import List, Dict, Any, Optional
from uas.core.enums import LanguageMode, Genre


class ConceptDeveloper:
    """Expands initial creative ideas into structured song concepts."""

    TITLE_IDEAS = {
        LanguageMode.NEPALI: {
            Genre.ROMANTIC: ["जुनेली माया (Juneli Maya)", "मुटुको धड्कन (Mutuko Dhadkan)", "सपनीमा तिमी (Sapanima Timi)", "सिमसिमे माया (Simsime Maya)"],
            Genre.SAD: ["अधुरो यात्रा (Adhuro Yaatra)", "आँसुको बगर (Aansuko Bagar)", "छाडेर जानेलाई (Chhadera Jaanelai)", "शून्य साँझ (Shoonya Saanjh)"],
            Genre.FOLK: ["देउरालीको भाका (Deuraliko Bhaaka)", "डाँडापारि घाम (Dandapaari Gham)", "मादलको तालैमा (Madalko Taolaima)"],
            Genre.POP: ["तिम्रो र मेरो कथा (Timro Ra Mero Katha)", "उड्न देऊ (Udna Deu)", "आवाज (Aawaj)"],
        },
        LanguageMode.HINDI: {
            Genre.ROMANTIC: ["तेरे बिना (Tere Bina)", "इश्क़ सुफ़ियाना (Ishq Sufiyana)", "रूह की सदा (Rooh Ki Sada)", "चाँदनी रातें (Chandni Raatein)"],
            Genre.SAD: ["तन्हा रात (Tanha Raat)", "ख़ामोशियाँ (Khamoshiyan)", "टूटे ख़्वाब (Toote Khwaab)", "फ़ासले (Faasle)"],
            Genre.GHAZAL: ["सोज़-ए-दिल (Soz-e-Dil)", "महफ़िल-ए-ख़्वाब (Mehfil-e-Khwaab)", "ज़िक्र तुम्हारा (Zikr Tumhara)"],
            Genre.POP: ["धड़कन (Dhadkan)", "आवारगी (Aawaargi)", "तू ही तू (Tu Hi Tu)"],
        },
        LanguageMode.ENGLISH: {
            Genre.ROMANTIC: ["Echoes of You", "Midnight Gravity", "Safe in Your Arms", "Golden Hour Love"],
            Genre.SAD: ["Shadows in the Rain", "Empty Hallways", "Fading Photographs", "Before the Silence"],
            Genre.POP: ["Electric Heartbeat", "Neon Skyline", "Chasing Tomorrow", "Higher Than the Stars"],
            Genre.INDIE: ["Paper Airplanes", "Autumn Whispers", "Coffee & Cold Rain", "Quiet Corners"],
        }
    }

    def develop_concept(
        self,
        raw_idea: str,
        language_mode: LanguageMode = LanguageMode.NEPALI,
        primary_genre: Genre = Genre.ROMANTIC,
        perspective: str = "First Person (म / मैं / I)",
        target_audience: str = "Modern Listeners & Streaming Playlists"
    ) -> Dict[str, Any]:
        """Generate structured creative brief from an idea."""
        # Find suggested titles
        lang_titles = self.TITLE_IDEAS.get(language_mode, self.TITLE_IDEAS[LanguageMode.NEPALI])
        genre_titles = lang_titles.get(primary_genre, ["Untitled Masterpiece", "Melody of the Heart"])

        # Determine emotional hook based on raw_idea
        clean_idea = raw_idea.strip() if raw_idea.strip() else "An emotional journey of love and longing"

        core_message = (
            f"A heartfelt musical exploration about '{clean_idea}', capturing the tension between "
            f"deep vulnerability and authentic emotional connection."
        )

        return {
            "raw_idea": clean_idea,
            "language_mode": language_mode.value,
            "primary_genre": primary_genre.value,
            "central_theme": f"Emotional exploration of: {clean_idea}",
            "core_message": core_message,
            "storytelling_perspective": perspective,
            "intended_audience": target_audience,
            "suggested_titles": genre_titles,
            "recommended_structure": "Intro -> Chorus (मुखडा) -> Verse 1 (अंतरा 1) -> Chorus -> Verse 2 (अंतरा 2) -> Bridge -> Chorus -> Outro",
        }
