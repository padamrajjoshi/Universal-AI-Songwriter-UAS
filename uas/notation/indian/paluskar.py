"""Pandit Vishnu Digambar Paluskar Notation Parser and Renderer for UAS v2.1.

Implements the classical Paluskar Hindustani music notation system:
- Komal Swaras: Marked with downward slant stroke (\\)
- Tivra Madhyam: Marked with upward stroke (/)
- Mandra Saptak: Marked with horizontal dash under swara
- Taar Saptak: Marked with vertical stroke above swara
- Duration Symbols:
  * 1 Matra: Plain swara
  * 1/2 Matra: Under-curve or hook (⌒)
  * 1/4 Matra: Plus symbol (+)
  * 1/8 Matra: Circle (o)
  * 2 Matras: Extended dash (-)
- Taal Rhythmic Markers:
  * Sam: Marked with digit '1' (Beat 1)
  * Tali: Marked with exact beat number (e.g. 5, 9, 13)
  * Khali: Marked with '+' symbol
"""

from typing import List, Dict, Any, Optional, Tuple
from uas.notation.models import (
    NotationNote, NotationMeasure, Octave, SargamSwara
)


class PaluskarEngine:
    """Parser and renderer for Vishnu Digambar Paluskar notation."""

    SWARA_SEMITONES = {
        "Sa": 0, "re": 1, "Re": 2, "ga": 3, "Ga": 4,
        "Ma": 5, "ma'": 6, "Pa": 7, "dha": 8, "Dha": 9,
        "ni": 10, "Ni": 11
    }

    @classmethod
    def render_swara(cls, swara: str, octave: Octave = Octave.MADHYA, beats: float = 1.0) -> str:
        """Render a swara in Paluskar format with pitch and duration markings."""
        clean = swara.strip()
        is_komal = clean in ("re", "ga", "dha", "ni", "r", "g", "d", "n")
        is_tivra = clean in ("ma'", "m'")

        base_name = clean.capitalize()
        if is_komal:
            prefix = "\\"
        elif is_tivra:
            prefix = "/"
        else:
            prefix = ""

        # Octave markers
        if octave == Octave.TAAR:
            oct_suffix = "|"
        elif octave == Octave.MANDRA:
            oct_suffix = "_"
        else:
            oct_suffix = ""

        # Duration mark
        dur_mark = ""
        b = round(beats, 2)
        if b == 0.5:
            dur_mark = "⌒"
        elif b == 0.25:
            dur_mark = "+"
        elif b == 0.125:
            dur_mark = "o"
        elif b == 2.0:
            dur_mark = "-"
        elif b >= 3.0:
            dur_mark = "--"

        return f"{prefix}{base_name}{oct_suffix}{dur_mark}"

    @classmethod
    def parse_token(cls, token: str) -> Optional[NotationNote]:
        """Parse a Paluskar token (e.g. '\\R', '/M|', 'S+', 'P-', '1')."""
        tok = token.strip()
        if not tok or tok in ("|", "||"):
            return None

        if tok in ("-", "ऽ"):
            return NotationNote(pitch_sargam="-", is_rest=True, beats=1.0)

        # Duration detection
        beats = 1.0
        if "+" in tok:
            beats = 0.25
            tok = tok.replace("+", "")
        elif "⌒" in tok or "(" in tok:
            beats = 0.5
            tok = tok.replace("⌒", "").replace("(", "").replace(")", "")
        elif "o" in tok:
            beats = 0.125
            tok = tok.replace("o", "")
        elif tok.endswith("--"):
            beats = 3.0
            tok = tok[:-2]
        elif tok.endswith("-"):
            beats = 2.0
            tok = tok[:-1]

        # Komal / Tivra detection
        is_komal = False
        is_tivra = False
        if tok.startswith("\\"):
            is_komal = True
            tok = tok[1:]
        elif tok.startswith("/"):
            is_tivra = True
            tok = tok[1:]

        # Octave detection
        octave = Octave.MADHYA
        if "|" in tok:
            octave = Octave.TAAR
            tok = tok.replace("|", "")
        elif "_" in tok:
            octave = Octave.MANDRA
            tok = tok.replace("_", "")

        # Normalize single-letter swara
        single_map = {"S": "Sa", "R": "Re", "G": "Ga", "M": "Ma", "P": "Pa", "D": "Dha", "N": "Ni"}
        swara_name = single_map.get(tok.upper(), tok.capitalize())

        if is_komal and swara_name in ("Re", "Ga", "Dha", "Ni"):
            swara_name = swara_name.lower()
        elif is_tivra and swara_name == "Ma":
            swara_name = "ma'"

        semis = cls.SWARA_SEMITONES.get(swara_name, 0)
        midi_num = 60 + semis + (int(octave) * 12)

        return NotationNote(
            pitch_sargam=swara_name,
            midi_number=midi_num,
            octave=octave,
            beats=beats,
            is_rest=False
        )

    @classmethod
    def render_paluskar_score(
        cls,
        measures: List[NotationMeasure],
        taal_name: str = "Keharwa"
    ) -> str:
        """Render complete score in Paluskar layout."""
        lines = []
        lines.append(f"पलुस्कर पद्धति (Paluskar Notation) — {taal_name}")
        lines.append("चिह्न: \\ = कोमल, / = तीव्र, | = तार, _ = मन्द्र, + = पाव मात्रा (1/4), ⌒ = अर्ध मात्रा (1/2)")
        lines.append("=" * 70)

        for m_idx, m in enumerate(measures, start=1):
            # In Paluskar, Sam is 1, Khali is +
            marker = "1" if m_idx == 1 else (m.taal_marker or " ")
            if marker == "X":
                marker = "1"
            elif marker == "0":
                marker = "+"

            sw_cells = []
            lyric_cells = []

            for note in m.notes:
                if note.is_rest:
                    sw_text = "-"
                else:
                    sw_text = cls.render_swara(note.pitch_sargam, note.octave, note.beats)

                w_text = note.lyric_word or "-"
                width = max(len(sw_text), len(w_text), 6) + 2
                sw_cells.append(f"{sw_text:^{width}}")
                lyric_cells.append(f"{w_text:^{width}}")

            lines.append(f"विभाग {m_idx} (ताल चिह्न: {marker})")
            lines.append(f"स्वर : | {' '.join(sw_cells)} |")
            lines.append(f"बोल : | {' '.join(lyric_cells)} |")
            lines.append("-" * 70)

        return "\n".join(lines)
