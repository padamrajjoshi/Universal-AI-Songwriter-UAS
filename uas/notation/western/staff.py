"""Western Staff Visualizer and ABC Formatter for UAS v2.1.

Generates multi-measure 5-line staff visual representations and ABC notation.
"""

from typing import List, Dict, Any, Optional
from uas.notation.models import (
    NotationMeasure, NotationNote, ClefType, AccidentalType
)
from uas.notation.western.elements import WesternElements


class StaffVisualizer:
    """Renders textual 5-line musical staff and ABC notation."""

    # Pitch mapping to staff lines (Treble Clef: 0 = C4 ledger line, 1 = D4 space, 2 = E4 line, ...)
    # 2 = E4 (line 1), 4 = G4 (line 2), 6 = B4 (line 3), 8 = D5 (line 4), 10 = F5 (line 5)
    TREBLE_STAFF_POSITIONS = {
        "C4": 0, "D4": 1, "E4": 2, "F4": 3, "G4": 4, "A4": 5, "B4": 6,
        "C5": 7, "D5": 8, "E5": 9, "F5": 10, "G5": 11, "A5": 12, "B5": 13, "C6": 14
    }

    @classmethod
    def render_ascii_staff(
        cls,
        measures: List[NotationMeasure],
        clef: ClefType = ClefType.TREBLE,
        key: str = "C",
        time_sig: str = "4/4"
    ) -> str:
        """
        Renders a clean multi-line score representation with clef, pitch positions,
        bar lines, aligned lyrics, and dynamics.
        """
        lines = []
        glyph = WesternElements.CLEF_GLYPHS.get(clef, "𝄞")
        lines.append(f"{glyph} Key: {key} | Time: {time_sig} | Clef: {clef.value.title()}")
        lines.append("=" * 72)

        # Process in groups of 2-3 measures per system
        system_size = 2
        for sys_idx in range(0, len(measures), system_size):
            chunk = measures[sys_idx:sys_idx + system_size]

            # Construct row headers
            l_notes = ["Notes  : |"]
            l_dur =   ["Dur    : |"]
            l_lyrics =["Lyrics : |"]
            l_dyn =   ["Dynamics: |"]

            for m in chunk:
                for note in m.notes:
                    pitch_str = "R" if note.is_rest else note.pitch_western
                    dur_str = f"{note.beats:.1f}b"
                    lyric_str = note.lyric_word or "-"
                    dyn_str = note.dynamic.value if note.dynamic else " "

                    col_w = max(len(pitch_str), len(dur_str), len(lyric_str), 5) + 1
                    l_notes.append(f" {pitch_str:<{col_w}}")
                    l_dur.append(f" {dur_str:<{col_w}}")
                    l_lyrics.append(f" {lyric_str:<{col_w}}")
                    l_dyn.append(f" {dyn_str:<{col_w}}")

                # Measure end bar
                bar_char = "||" if m.is_double_bar else "|"
                l_notes.append(f"{bar_char}")
                l_dur.append(f"{bar_char}")
                l_lyrics.append(f"{bar_char}")
                l_dyn.append(f"{bar_char}")

            lines.append("".join(l_notes))
            lines.append("".join(l_dur))
            lines.append("".join(l_lyrics))
            if any(c.strip() for c in "".join(l_dyn).split("|")):
                lines.append("".join(l_dyn))
            lines.append("-" * 72)

        return "\n".join(lines)

    @classmethod
    def export_to_abc(
        cls,
        measures: List[NotationMeasure],
        title: str = "UAS Song",
        composer: str = "Universal AI Songwriter",
        key: str = "C",
        meter: str = "4/4",
        tempo: int = 90
    ) -> str:
        """
        Export measures into standard ABC notation format for 3rd-party notation visualizers.
        """
        abc_lines = [
            "X:1",
            f"T:{title}",
            f"C:{composer}",
            f"M:{meter}",
            f"L:1/4",
            f"Q:1/4={tempo}",
            f"K:{key}",
        ]

        music_line = []
        lyric_line = ["w:"]

        for m in measures:
            for note in m.notes:
                if note.is_rest:
                    note_tok = "z"
                else:
                    # Clean pitch to ABC syntax (e.g. C4 -> C, C5 -> c, C3 -> C,)
                    p = note.pitch_western
                    pitch_class = p[0]
                    acc = "#" if "#" in p else ("b" if "b" in p else "")
                    acc_abc = "^" if acc == "#" else ("_" if acc == "b" else "")

                    octave = 4
                    import re
                    m_oct = re.search(r'\d+', p)
                    if m_oct:
                        octave = int(m_oct.group(0))

                    if octave >= 5:
                        abc_pitch = pitch_class.lower() + ("'" * (octave - 5))
                    elif octave == 4:
                        abc_pitch = pitch_class.upper()
                    else:
                        abc_pitch = pitch_class.upper() + ("," * (4 - octave))

                    note_tok = f"{acc_abc}{abc_pitch}"

                # Append duration multiplier
                if note.beats != 1.0:
                    if note.beats == 2.0:
                        note_tok += "2"
                    elif note.beats == 4.0:
                        note_tok += "4"
                    elif note.beats == 0.5:
                        note_tok += "/2"
                    elif note.beats == 0.25:
                        note_tok += "/4"
                    elif note.beats == 1.5:
                        note_tok += "3/2"
                    elif note.beats == 3.0:
                        note_tok += "3"

                music_line.append(note_tok)
                w = note.lyric_word or "_"
                lyric_line.append(w)

            music_line.append("|")

        abc_lines.append(" ".join(music_line))
        abc_lines.append(" ".join(lyric_line))

        return "\n".join(abc_lines)
