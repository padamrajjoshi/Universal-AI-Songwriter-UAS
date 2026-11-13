"""Modern Devanagari and Roman Sargam Notation Engine for UAS v2.1.

Provides standardized contemporary Sargam notation widely used in commercial music
production, film studios, and modern pedagogical publications.
"""

from typing import List, Dict, Any, Optional, Tuple
from uas.notation.models import NotationNote, NotationMeasure, Octave


class ModernSargamEngine:
    """Standardized modern Devanagari and Roman Sargam notation."""

    ROMAN_TO_DEVANAGARI = {
        "Sa": "सा", "re": "रे॒", "Re": "रे", "ga": "ग॒", "Ga": "ग",
        "Ma": "म", "ma'": "म॑", "Pa": "प", "dha": "ध॒", "Dha": "ध",
        "ni": "नि॒", "Ni": "नि"
    }

    DEVANAGARI_TO_ROMAN = {v: k for k, v in ROMAN_TO_DEVANAGARI.items()}

    SWARA_SEMITONES = {
        "Sa": 0, "re": 1, "Re": 2, "ga": 3, "Ga": 4,
        "Ma": 5, "ma'": 6, "Pa": 7, "dha": 8, "Dha": 9,
        "ni": 10, "Ni": 11
    }

    @classmethod
    def render_roman(cls, swara: str, octave: Octave = Octave.MADHYA) -> str:
        clean = swara.strip()
        if octave == Octave.TAAR:
            return f"{clean}'"
        elif octave == Octave.MANDRA:
            return f".{clean}"
        elif octave == Octave.ATI_TAAR:
            return f"{clean}''"
        elif octave == Octave.ATI_MANDRA:
            return f"..{clean}"
        return clean

    @classmethod
    def render_devanagari(cls, swara: str, octave: Octave = Octave.MADHYA) -> str:
        clean = swara.strip()
        dev = cls.ROMAN_TO_DEVANAGARI.get(clean, clean)
        if octave == Octave.TAAR:
            return f"{dev}̇"
        elif octave == Octave.MANDRA:
            return f"{dev}̣"
        return dev

    @classmethod
    def parse_sargam_string(cls, text: str) -> List[NotationNote]:
        """
        Parse a sequence of Sargam notes (Devanagari or Roman) separated by spaces.
        e.g. "S R G M P D N S'" or "सा रे ग म प ध नि सा॑"
        """
        tokens = text.strip().split()
        notes = []

        for tok in tokens:
            if not tok or tok in ("|", "||"):
                continue

            if tok in ("-", "ऽ"):
                notes.append(NotationNote(pitch_sargam="-", is_rest=True, beats=1.0))
                continue

            octave = Octave.MADHYA
            if tok.endswith("'") or "̇" in tok:
                octave = Octave.TAAR
                tok = tok.replace("'", "").replace("̇", "")
            elif tok.startswith(".") or "̣" in tok:
                octave = Octave.MANDRA
                tok = tok.replace(".", "").replace("̣", "")

            # Check devanagari
            roman_sw = cls.DEVANAGARI_TO_ROMAN.get(tok, tok)

            # Match standard swara
            is_komal = False
            is_tivra = False
            if "_" in roman_sw or "॒" in roman_sw:
                is_komal = True
                roman_sw = roman_sw.replace("_", "").replace("॒", "")
            if "'" in roman_sw or "॑" in roman_sw:
                is_tivra = True
                roman_sw = roman_sw.replace("'", "").replace("॑", "")

            clean_name = roman_sw.capitalize()
            if (is_komal or roman_sw.islower()) and clean_name in ("Re", "Ga", "Dha", "Ni"):
                clean_name = clean_name.lower()
            elif (is_tivra or roman_sw in ("ma'", "m'")) and clean_name == "Ma":
                clean_name = "ma'"

            semis = cls.SWARA_SEMITONES.get(clean_name, 0)
            midi_num = 60 + semis + (int(octave) * 12)

            notes.append(NotationNote(
                pitch_sargam=clean_name,
                midi_number=midi_num,
                octave=octave,
                beats=1.0,
                is_rest=False
            ))

        return notes

    @classmethod
    def render_modern_sheet(
        cls,
        measures: List[NotationMeasure],
        use_devanagari: bool = True
    ) -> str:
        """Render a clean modern layout with aligned lyrics."""
        lines = []
        for m_idx, m in enumerate(measures, start=1):
            sw_list = []
            w_list = []
            for note in m.notes:
                if note.is_rest:
                    sw_text = "ऽ" if use_devanagari else "-"
                else:
                    sw_text = (cls.render_devanagari(note.pitch_sargam, note.octave)
                               if use_devanagari else
                               cls.render_roman(note.pitch_sargam, note.octave))
                w_text = note.lyric_word or "-"
                col_w = max(len(sw_text), len(w_text), 5) + 1
                sw_list.append(f"{sw_text:<{col_w}}")
                w_list.append(f"{w_text:<{col_w}}")

            lines.append(f"Bar {m_idx:2d} | {' '.join(sw_list)}|")
            lines.append(f"Lyrics | {' '.join(w_list)}|")
            lines.append("")
        return "\n".join(lines)
