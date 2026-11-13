"""Music Notation Formatting Engine for Universal AI Songwriter v2.0.

Renders lyrics alongside Indian Sargam and Western staff note representations.
"""

from typing import List, Dict, Any, Optional
from uas.music.theory import MusicTheory


class NotationEngine:
    """Formats melody contours into clean Sargam and Western text score formats."""

    def format_sargam_score(
        self,
        lyrics_line: str,
        sargam_notes: List[str],
        taal_beats: int = 8
    ) -> str:
        """Align words with corresponding Sargam notes in traditional Indian notation layout."""
        words = lyrics_line.strip().split()
        if not words:
            return ""

        # Pad or fit notes
        n = max(len(words), len(sargam_notes))
        padded_words = words + ["-"] * (n - len(words))
        padded_notes = sargam_notes + ["-"] * (n - len(sargam_notes))

        note_row = "  ".join(f"{s:<10}" for s in padded_notes)
        word_row = "  ".join(f"{w:<10}" for w in padded_words)

        return (
            f"स्वर (Notes) : {note_row}\n"
            f"बोल (Lyrics): {word_row}\n"
        )
