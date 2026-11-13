"""Bhatkhande Notation Parser and Renderer for Universal AI Songwriter v2.1.

Implements the classical Pandit Vishnu Narayan Bhatkhande notation system:
- Shuddha swaras: S, R, G, M, P, D, N
- Komal swaras: Horizontal line directly beneath the swara (e.g. <u>R</u> or रे॒)
- Tivra Madhyam: Vertical stroke directly above Ma (म॑ or M')
- Mandra Saptak: Dot directly beneath swara (प्̣ or .P)
- Taar Saptak: Dot directly above swara (सा॑ or S')
- Duration & Matra: Avagraha 'ऽ' or '-' for sustained matras
- Meend: Curved arc ⌒ connecting swaras
- Kan Swara: Small prefix superscript grace note
- Murki: Bracketed cluster (R S N)
- Taal Divisions: Vibhag '|', Sam 'X', Tali '2, 3, 4', Khali '0'
- Row-aligned lyrics underneath swaras
"""

import re
from typing import List, Dict, Any, Optional, Tuple
from uas.notation.models import (
    NotationNote, NotationMeasure, NotationScore,
    Octave, SargamSwara, Ornament, BreathMark
)


class BhatkhandeEngine:
    """Parser and renderer for Pandit Bhatkhande Hindustani music notation."""

    DEVANAGARI_SWARAS = {
        "सा": "Sa",
        "रे॒": "re", "रे": "Re",
        "ग॒": "ga", "ग": "Ga",
        "म": "Ma", "म॑": "ma'", "मॅ": "ma'",
        "प": "Pa",
        "ध॒": "dha", "ध": "Dha",
        "नि॒": "ni", "नि": "Ni",
    }

    SWARA_TO_DEVANAGARI = {
        "Sa": "सा",
        "re": "रे॒", "Re": "रे",
        "ga": "ग॒", "Ga": "ग",
        "Ma": "म", "ma'": "म॑",
        "Pa": "प",
        "dha": "ध॒", "Dha": "ध",
        "ni": "नि॒", "Ni": "नि",
    }

    SWARA_SEMITONES = {
        "Sa": 0, "re": 1, "Re": 2, "ga": 3, "Ga": 4,
        "Ma": 5, "ma'": 6, "Pa": 7, "dha": 8, "Dha": 9,
        "ni": 10, "Ni": 11
    }

    @classmethod
    def render_swara(cls, swara: str, octave: Octave = Octave.MADHYA, use_devanagari: bool = True) -> str:
        """Render a single swara with appropriate Komal/Tivra and Saptak indicators."""
        clean_sw = swara.strip()
        base = cls.SWARA_TO_DEVANAGARI.get(clean_sw, clean_sw) if use_devanagari else clean_sw

        # Apply octave indicators
        if octave == Octave.TAAR:
            # Dot above: Unicode combining dot above U+0307 or apostrophe
            return f"{base}̇" if use_devanagari else f"{base}'"
        elif octave == Octave.MANDRA:
            # Dot below: Unicode combining dot below U+0323 or leading dot
            return f"{base}̣" if use_devanagari else f".{base}"
        elif octave == Octave.ATI_TAAR:
            return f"{base}̈" if use_devanagari else f"{base}''"
        elif octave == Octave.ATI_MANDRA:
            return f"{base}̤" if use_devanagari else f"..{base}"
        return base

    @classmethod
    def parse_token(cls, token: str) -> Optional[NotationNote]:
        """
        Parse a single Bhatkhande notation token (e.g. 'सा', 'रे॒', 'म॑', 'S', 'r', 'G'', '.P', 'ऽ', '-').
        """
        tok = token.strip()
        if not tok:
            return None

        # Check for Avagraha or rest
        if tok in ("ऽ", "-", "_"):
            return NotationNote(
                pitch_sargam="-",
                is_rest=True,
                beats=1.0,
                lyric_word=None
            )

        # Detect Tivra Ma first
        is_tivra = False
        if "म॑" in tok or "मॅ" in tok or tok in ("ma'", "m'"):
            is_tivra = True
            tok = tok.replace("॑", "").replace("मॅ", "म")

        # Detect Octave
        octave = Octave.MADHYA
        if "'" in tok or "̇" in tok or tok.endswith("^") or ("॑" in tok and "म" not in tok):
            octave = Octave.TAAR
            tok = tok.replace("'", "").replace("̇", "").replace("^", "").replace("॑", "")
        elif tok.startswith(".") or "̣" in tok or tok.endswith(","):
            octave = Octave.MANDRA
            tok = tok.replace(".", "").replace("̣", "").replace(",", "")

        # Detect Komal
        is_komal = False
        if "॒" in tok or "<u>" in tok or tok.endswith("_") or tok in ("re", "ga", "dha", "ni", "r", "g", "d", "n"):
            is_komal = True
            tok = tok.replace("॒", "").replace("<u>", "").replace("</u>", "").replace("_", "")

        # Normalize swara name
        dev_map = {"सा": "Sa", "रे": "Re", "ग": "Ga", "म": "Ma", "प": "Pa", "ध": "Dha", "नि": "Ni"}
        norm_sw = dev_map.get(tok, tok)

        # Standardize single-letter and capitalization
        single_map = {"S": "Sa", "R": "Re", "G": "Ga", "M": "Ma", "P": "Pa", "D": "Dha", "N": "Ni"}
        norm_sw = single_map.get(norm_sw.upper(), norm_sw.capitalize())

        if is_komal and norm_sw in ("Re", "Ga", "Dha", "Ni"):
            norm_sw = norm_sw.lower()
        elif is_tivra and norm_sw == "Ma":
            norm_sw = "ma'"

        # Compute MIDI number (assuming Sa = C4 = 60)
        semis = cls.SWARA_SEMITONES.get(norm_sw, 0)
        midi_pitch = 60 + semis + (int(octave) * 12)

        return NotationNote(
            pitch_sargam=norm_sw,
            midi_number=midi_pitch,
            octave=octave,
            beats=1.0,
            is_rest=False
        )

    @classmethod
    def render_bhatkhande_score(
        cls,
        measures: List[NotationMeasure],
        taal_name: str = "Keharwa",
        use_devanagari: bool = True
    ) -> str:
        """
        Renders a full Bhatkhande score with Vibhags, Sam/Tali/Khali markers, Swaras, and Lyrics.
        """
        lines = []
        lines.append(f"ताल (Taal): {taal_name}")
        lines.append("=" * 70)

        for m_idx, m in enumerate(measures, start=1):
            vibhag_mark = m.taal_marker if m.taal_marker else ("X" if m_idx == 1 else " ")
            bol_str = m.bol or ""

            # Swaras
            swara_cells = []
            lyric_cells = []
            ornament_cells = []

            for note in m.notes:
                if note.is_rest:
                    sw_text = "ऽ" if use_devanagari else "-"
                else:
                    sw_text = cls.render_swara(note.pitch_sargam, note.octave, use_devanagari)

                if note.kan_note:
                    sw_text = f"({note.kan_note}){sw_text}"

                w_text = note.lyric_word or "-"
                orn_text = ",".join(o.value for o in note.ornaments) if note.ornaments else ""

                width = max(len(sw_text), len(w_text), len(orn_text), 6) + 2
                swara_cells.append(f"{sw_text:^{width}}")
                lyric_cells.append(f"{w_text:^{width}}")
                ornament_cells.append(f"{orn_text:^{width}}")

            swara_row = " ".join(swara_cells)
            lyric_row = " ".join(lyric_cells)
            orn_row = " ".join(ornament_cells)

            lines.append(f"विभाग {m_idx} [चिह्न: {vibhag_mark}] (बोल: {bol_str})")
            lines.append(f"स्वर (Notes) : | {swara_row} |")
            lines.append(f"बोल (Lyrics): | {lyric_row} |")
            if any(cell.strip() for cell in ornament_cells):
                lines.append(f"अंग (Orn)   : | {orn_row} |")
            lines.append("-" * 70)

        return "\n".join(lines)
