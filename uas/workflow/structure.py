"""Professional Song Structure Engine.

Provides standard, classical, Bollywood, folk, and modern pop song architectures,
with custom section customization and dynamic flow mapping.
"""

from typing import List, Dict, Any, Optional
from uas.core.enums import SongSectionType, Genre, LanguageMode


class StructureEngine:
    """Manages structural layouts and musical blueprints."""

    PRESET_STRUCTURES = {
        "bollywood_adhunik": [
            SongSectionType.INTRO,
            SongSectionType.CHORUS,        # मुखडा (Mukhada)
            SongSectionType.VERSE_1,       # पहिलो अंतरा (Antara 1)
            SongSectionType.CHORUS,        # मुखडा (Mukhada)
            SongSectionType.VERSE_2,       # दोस्रो अंतरा (Antara 2)
            SongSectionType.BRIDGE,        # सङ्गम (Bridge)
            SongSectionType.CHORUS,        # मुखडा (Mukhada)
            SongSectionType.OUTRO,         # समापन
        ],
        "western_pop": [
            SongSectionType.INTRO,
            SongSectionType.VERSE_1,
            SongSectionType.PRE_CHORUS,
            SongSectionType.CHORUS,
            SongSectionType.VERSE_2,
            SongSectionType.PRE_CHORUS,
            SongSectionType.CHORUS,
            SongSectionType.BRIDGE,
            SongSectionType.HOOK,
            SongSectionType.CHORUS,
            SongSectionType.OUTRO,
        ],
        "ghazal": [
            SongSectionType.CHORUS,        # मतला (Matla - Opening rhyming couplet AA)
            SongSectionType.VERSE_1,       # शेर १ (Sher 1 - BA)
            SongSectionType.VERSE_2,       # शेर २ (Sher 2 - CA)
            SongSectionType.VERSE_3,       # शेर ३ / मक़्ता (Maqta - DA with poet's signature)
        ],
        "folk_dohori": [
            SongSectionType.INTRO,
            SongSectionType.CHORUS,        # स्थायी (Mukhada / Sthayi)
            SongSectionType.VERSE_1,       # पहिलो भाका (Male / Call)
            SongSectionType.VERSE_2,       # दोस्रो भाका (Female / Response)
            SongSectionType.CHORUS,        # साझा स्थायी (Shared Mukhada)
            SongSectionType.HOOK,          # छिटो टुक्का (Fast Hook / Chutki)
            SongSectionType.OUTRO,
        ],
        "acoustic_ballad": [
            SongSectionType.INTRO,
            SongSectionType.VERSE_1,
            SongSectionType.CHORUS,
            SongSectionType.VERSE_2,
            SongSectionType.CHORUS,
            SongSectionType.BRIDGE,
            SongSectionType.OUTRO,
        ],
    }

    def get_structure_for_genre(
        self,
        genre: Genre,
        language_mode: LanguageMode = LanguageMode.NEPALI
    ) -> List[SongSectionType]:
        """Suggest optimal song structure based on genre and language tradition."""
        if genre == Genre.GHAZAL:
            return self.PRESET_STRUCTURES["ghazal"]
        if genre == Genre.FOLK:
            return self.PRESET_STRUCTURES["folk_dohori"]
        if genre in (Genre.ACOUSTIC, Genre.INDIE):
            return self.PRESET_STRUCTURES["acoustic_ballad"]
        if language_mode in (LanguageMode.NEPALI, LanguageMode.HINDI, LanguageMode.NEPALI_HINDI):
            return self.PRESET_STRUCTURES["bollywood_adhunik"]
        return self.PRESET_STRUCTURES["western_pop"]

    def create_custom_structure(self, section_names: List[str]) -> List[SongSectionType]:
        """Convert arbitrary section strings into validated SongSectionType list."""
        result = []
        name_map = {
            "intro": SongSectionType.INTRO,
            "verse": SongSectionType.VERSE_1,
            "verse 1": SongSectionType.VERSE_1,
            "verse 2": SongSectionType.VERSE_2,
            "verse 3": SongSectionType.VERSE_3,
            "pre-chorus": SongSectionType.PRE_CHORUS,
            "prechorus": SongSectionType.PRE_CHORUS,
            "chorus": SongSectionType.CHORUS,
            "mukhada": SongSectionType.CHORUS,
            "मुखडा": SongSectionType.CHORUS,
            "स्थायी": SongSectionType.CHORUS,
            "antara": SongSectionType.VERSE_1,
            "अंतरा": SongSectionType.VERSE_1,
            "bridge": SongSectionType.BRIDGE,
            "hook": SongSectionType.HOOK,
            "outro": SongSectionType.OUTRO,
        }
        for name in section_names:
            key = name.strip().lower()
            result.append(name_map.get(key, SongSectionType.CUSTOM))
        return result
