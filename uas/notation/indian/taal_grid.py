"""Taal Cycle Grid Notation Engine for Universal AI Songwriter v2.1.

Generates structured South Asian rhythmic grids aligning Matras, Vibhags,
Sam/Tali/Khali markings, Theka Bols, Swaras, and Lyrics.
"""

from typing import List, Dict, Any, Optional
from uas.notation.models import NotationMeasure, NotationNote


class TaalGridEngine:
    """Renders tabular Taal cycle notation sheets."""

    TAAL_DEFINITIONS = {
        "keharwa": {
            "name": "Keharwa (कहरवा ताल)",
            "beats": 8,
            "vibhags": [4, 4],
            "bols": ["धा", "गे", "ना", "ती", "ना", "के", "धीं", "ना"],
            "markers": ["X", "0"],
        },
        "dadra": {
            "name": "Dadra (दादरा ताल)",
            "beats": 6,
            "vibhags": [3, 3],
            "bols": ["धा", "धीं", "ना", "धा", "तीं", "ना"],
            "markers": ["X", "0"],
        },
        "teentaal": {
            "name": "Teentaal (तीनताल)",
            "beats": 16,
            "vibhags": [4, 4, 4, 4],
            "bols": [
                "धा", "धिं", "धिं", "धा",
                "धा", "धिं", "धिं", "धा",
                "धा", "तिं", "तिं", "ता",
                "ता", "धिं", "धिं", "धा"
            ],
            "markers": ["X", "2", "0", "3"],
        },
        "rupak": {
            "name": "Rupak (रूपक ताल)",
            "beats": 7,
            "vibhags": [3, 2, 2],
            "bols": ["तीं", "तीं", "ना", "धी", "ना", "धी", "ना"],
            "markers": ["0", "1", "2"],  # Note: Rupak famously starts on Khali (0)
        },
        "jhaptaal": {
            "name": "Jhaptaal (झपताल)",
            "beats": 10,
            "vibhags": [2, 3, 2, 3],
            "bols": ["धी", "ना", "धी", "धी", "ना", "ती", "ना", "धी", "धी", "ना"],
            "markers": ["X", "2", "0", "3"],
        },
        "ektaal": {
            "name": "Ektaal (एकताल)",
            "beats": 12,
            "vibhags": [2, 2, 2, 2, 2, 2],
            "bols": ["धिन", "धिन", "धागे", "तिरकिट", "तू", "ना", "कत्त", "ता", "धागे", "तिरकिट", "धीं", "ना"],
            "markers": ["X", "0", "2", "0", "3", "4"],
        },
        "khemta": {
            "name": "Nepali Khemta (खेम्टा ताल)",
            "beats": 6,
            "vibhags": [3, 3],
            "bols": ["धा", "तिन", "ता", "ता", "धिन", "धा"],
            "markers": ["X", "0"],
        }
    }

    @classmethod
    def generate_taal_sheet(
        cls,
        taal_name: str,
        measures: List[NotationMeasure]
    ) -> str:
        """Create an aligned ASCII rhythmic grid for a complete composition."""
        key = taal_name.lower().split()[0]
        spec = cls.TAAL_DEFINITIONS.get(key, cls.TAAL_DEFINITIONS["keharwa"])

        lines = []
        lines.append(f"ताल चक्र सारणी (Taal Cycle Grid) : {spec['name']}")
        lines.append(f"कुल मात्रा (Total Matras): {spec['beats']} | विभाग (Vibhags): {spec['vibhags']}")
        lines.append("=" * 76)

        # Collect notes across measures
        all_notes: List[NotationNote] = []
        for m in measures:
            all_notes.extend(m.notes)

        # Chunk notes into cycles of spec['beats']
        cycle_len = spec['beats']
        cycle_idx = 1
        note_cursor = 0

        while note_cursor < len(all_notes) or cycle_idx == 1:
            cycle_notes = all_notes[note_cursor:note_cursor + cycle_len]
            note_cursor += cycle_len

            # Pad if needed
            while len(cycle_notes) < cycle_len:
                cycle_notes.append(NotationNote(pitch_sargam="-", is_rest=True, beats=1.0))

            lines.append(f"\n--- आवर्तन {cycle_idx} (Avartan / Cycle {cycle_idx}) ---")

            # Build rows
            matra_cols = []
            bol_cols = []
            mark_cols = []
            swara_cols = []
            lyric_cols = []

            beat_counter = 1
            vibhag_idx = 0
            vibhag_accum = 0

            for i in range(cycle_len):
                beat_num = i + 1
                bol = spec["bols"][i] if i < len(spec["bols"]) else "-"

                # Determine if vibhag starts here
                is_vibhag_start = (i == 0 or vibhag_accum == spec["vibhags"][vibhag_idx])
                if is_vibhag_start and i > 0:
                    vibhag_idx += 1
                    vibhag_accum = 0

                vibhag_accum += 1
                marker = spec["markers"][vibhag_idx] if (is_vibhag_start and vibhag_idx < len(spec["markers"])) else " "

                note = cycle_notes[i]
                swara_str = note.pitch_sargam
                if note.octave == 1:
                    swara_str += "'"
                elif note.octave == -1:
                    swara_str = "." + swara_str
                lyric_str = note.lyric_word or "-"

                w = max(len(bol), len(swara_str), len(lyric_str), len(str(beat_num)), 4) + 1

                prefix = "| " if is_vibhag_start else "  "
                matra_cols.append(f"{prefix}{beat_num:<{w}}")
                mark_cols.append(f"{prefix}{marker:<{w}}")
                bol_cols.append(f"{prefix}{bol:<{w}}")
                swara_cols.append(f"{prefix}{swara_str:<{w}}")
                lyric_cols.append(f"{prefix}{lyric_str:<{w}}")

            lines.append("मात्रा (Beat)  : " + "".join(matra_cols) + " |")
            lines.append("चिह्न (Marker): " + "".join(mark_cols) + " |")
            lines.append("ठेका बोल (Bol) : " + "".join(bol_cols) + " |")
            lines.append("स्वर (Swara)  : " + "".join(swara_cols) + " |")
            lines.append("बोल (Lyrics)  : " + "".join(lyric_cols) + " |")

            cycle_idx += 1
            if note_cursor >= len(all_notes):
                break

        lines.append("=" * 76)
        return "\n".join(lines)
