"""Vocal Arrangement Engine.

Structures songs for Male Solo, Female Solo, Duet (Alternating, Q&A Dialogue, Shared Chorus),
Group Harmonies, and Call-and-Response dynamics with grammatically natural gender agreements.
"""

from typing import List, Dict, Any, Optional
from uas.core.enums import VocalArrangementType, VocalCue, LanguageMode, SongSectionType
from uas.core.models import Song, SongSection, LyricLine


class VocalArrangementEngine:
    """Manages multi-vocal distribution, dialogue cues, and gendered grammar rules."""

    def apply_vocal_arrangement(
        self,
        song: Song,
        arrangement_type: VocalArrangementType = VocalArrangementType.DUET_ALTERNATING
    ) -> Song:
        """Assign vocal cues to sections and lines based on the arrangement model."""
        song.vocal_arrangement = arrangement_type

        if arrangement_type == VocalArrangementType.MALE_SOLO:
            for sec in song.sections:
                sec.vocal_assignment = VocalCue.MALE
                for line in sec.lines:
                    line.vocal_cue = VocalCue.MALE
            return song

        if arrangement_type == VocalArrangementType.FEMALE_SOLO:
            for sec in song.sections:
                sec.vocal_assignment = VocalCue.FEMALE
                for line in sec.lines:
                    line.vocal_cue = VocalCue.FEMALE
            return song

        if arrangement_type == VocalArrangementType.DUET_ALTERNATING:
            # Alternating structure:
            # Chorus: Both / Harmonies
            # Verse 1: Male
            # Verse 2: Female
            # Bridge: Call and response (Line 1 Male, Line 2 Female, Lines 3-4 Both)
            for sec in song.sections:
                if sec.section_type in (SongSectionType.CHORUS, SongSectionType.HOOK, SongSectionType.OUTRO):
                    sec.vocal_assignment = VocalCue.BOTH
                    for line in sec.lines:
                        line.vocal_cue = VocalCue.BOTH
                elif sec.section_type == SongSectionType.VERSE_1:
                    sec.vocal_assignment = VocalCue.MALE
                    for line in sec.lines:
                        line.vocal_cue = VocalCue.MALE
                elif sec.section_type == SongSectionType.VERSE_2:
                    sec.vocal_assignment = VocalCue.FEMALE
                    for line in sec.lines:
                        line.vocal_cue = VocalCue.FEMALE
                elif sec.section_type == SongSectionType.BRIDGE:
                    sec.vocal_assignment = VocalCue.BOTH
                    for idx, line in enumerate(sec.lines):
                        if idx % 2 == 0:
                            line.vocal_cue = VocalCue.MALE
                        else:
                            line.vocal_cue = VocalCue.FEMALE
                else:
                    sec.vocal_assignment = VocalCue.LEAD

            return song

        if arrangement_type == VocalArrangementType.DUET_CALL_RESPONSE:
            # Intra-stanza call and response
            for sec in song.sections:
                for idx, line in enumerate(sec.lines):
                    line.vocal_cue = VocalCue.MALE if idx % 2 == 0 else VocalCue.FEMALE
                sec.vocal_assignment = VocalCue.BOTH
            return song

        # Default fallback
        for sec in song.sections:
            sec.vocal_assignment = VocalCue.LEAD

        return song

    def adapt_gender_agreement(
        self,
        text: str,
        target_gender: VocalCue,
        language_mode: LanguageMode = LanguageMode.HINDI
    ) -> str:
        """
        Adjust grammatical verb endings between masculine and feminine where grammatically relevant.
        Preserves poetic meaning while respecting natural gender markers.
        """
        if language_mode == LanguageMode.HINDI:
            import re
            b_pre = r'(?<![^\s,.;:!?\-])'
            b_post = r'(?![^\s,.;:!?\-])'
            if target_gender == VocalCue.FEMALE:
                # Masculine to Feminine
                replacements = [
                    (b_pre + r'करता\s+हूँ' + b_post, 'करती हूँ'),
                    (b_pre + r'सोचता\s+हूँ' + b_post, 'सोचती हूँ'),
                    (b_pre + r'रहता\s+हूँ' + b_post, 'रहती हूँ'),
                    (b_pre + r'दीवाना' + b_post, 'दीवानी'),
                    (b_pre + r'था' + b_post, 'थी'),
                    (b_pre + r'गया' + b_post, 'गयी'),
                    (b_pre + r'आया' + b_post, 'आयी'),
                    (b_pre + r'डूबा' + b_post, 'डूबी'),
                ]
            else:
                # Feminine to Masculine
                replacements = [
                    (b_pre + r'करती\s+हूँ' + b_post, 'करता हूँ'),
                    (b_pre + r'सोचती\s+हूँ' + b_post, 'सोचता हूँ'),
                    (b_pre + r'रहती\s+हूँ' + b_post, 'रहता हूँ'),
                    (b_pre + r'दीवानी' + b_post, 'दीवाना'),
                    (b_pre + r'थी' + b_post, 'था'),
                    (b_pre + r'गयी' + b_post, 'गया'),
                    (b_pre + r'आयी' + b_post, 'आया'),
                    (b_pre + r'डूबी' + b_post, 'डूबा'),
                ]

            adapted = text
            for pattern, repl in replacements:
                adapted = re.sub(pattern, repl, adapted)
            return adapted

        if language_mode == LanguageMode.NEPALI:
            import re
            b_pre = r'(?<![^\s,.;:!?\-])'
            b_post = r'(?![^\s,.;:!?\-])'
            adapted = text
            if target_gender == VocalCue.FEMALE:
                replacements = [
                    (b_pre + r'प्यारो' + b_post, 'प्यारी'),
                    (b_pre + r'सानो' + b_post, 'सानी'),
                    (b_pre + r'राम्रो' + b_post, 'राम्री'),
                    (b_pre + r'गरेको' + b_post, 'गरेकी'),
                ]
            else:
                replacements = [
                    (b_pre + r'प्यारी' + b_post, 'प्यारो'),
                    (b_pre + r'सानी' + b_post, 'सानो'),
                    (b_pre + r'राम्री' + b_post, 'राम्रो'),
                    (b_pre + r'गरेकी' + b_post, 'गरेको'),
                ]
            for pattern, repl in replacements:
                adapted = re.sub(pattern, repl, adapted)
            return adapted

        return text
