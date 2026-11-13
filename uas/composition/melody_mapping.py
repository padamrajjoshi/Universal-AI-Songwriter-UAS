"""Word-Level Melody, Pitch Direction, and Note Duration Intelligence for UAS v2.0.

Maps every word and syllable of a lyrical line to an exact musical performance plan,
including melody direction, duration in beats and seconds, vowel extension, and performance expression.
"""

from typing import List, Dict, Any, Optional
from dataclasses import dataclass, field
from uas.music.theory import MusicTheory
from uas.composition.note_duration import NoteDurationEngine
from uas.composition.word_stretching import WordStretchingEngine


@dataclass
class WordMelodyUnit:
    """Detailed musical mapping for a single lyrical word."""
    word: str
    melody_direction: str          # e.g., "Sa–Re–Ga", "Ga–Ma", "Pa–Ma–Ga"
    duration_beats: float          # e.g., 2.0 beats
    duration_seconds: float        # e.g., 1.33s at 90 BPM
    performance: str               # e.g., "Gentle", "Slight emphasis", "Sustained"
    ornament: str                  # e.g., "Meend", "Kan Swara", "Vibrato", "Straight"
    vowel_extension: str           # e.g., "मा— या"
    breath_cue: Optional[str] = None


@dataclass
class LineMelodyPlan:
    """Complete musical performance blueprint for an entire lyrical line."""
    line_text: str
    units: List[WordMelodyUnit]
    total_beats: float
    total_seconds: float
    table_markdown: str


class WordLevelMelodyMapper:
    """Translates lyrics into exact note-by-note musical performance plans."""

    def __init__(self):
        self.duration_engine = NoteDurationEngine()
        self.stretching_engine = WordStretchingEngine()

    def map_line_melody(
        self,
        line: str,
        root_key: str = "C",
        scale_type: str = "major",
        bpm: int = 90,
        section_type: str = "chorus"
    ) -> LineMelodyPlan:
        """Map every word of a lyrical line to an explicit musical execution blueprint."""
        words = line.strip().split()
        if not words:
            return LineMelodyPlan(
                line_text="", units=[], total_beats=0.0, total_seconds=0.0, table_markdown=""
            )

        num_words = len(words)
        units: List[WordMelodyUnit] = []
        sec = section_type.lower()

        # Curated melodic direction sequences based on position in phrase
        if "chorus" in sec or "मुखडा" in sec:
            melodic_archetypes = [
                ("Sa–Re–Ga", 2.0, "Gentle, opening ascending lift", "Kan Swara"),
                ("Ga–Ma", 1.0, "Slight emphasis on downbeat", "Straight"),
                ("Pa–Dha–Pa", 1.5, "Soaring arch towards peak", "Meend"),
                ("Ga–Re–Sa", 2.0, "Smooth descending cadence", "Vibrato"),
                ("Pa–Ma–Ga", 3.0, "Emotional, sustained held resolution", "Vibrato")
            ]
        elif "verse" in sec:
            melodic_archetypes = [
                ("Sa–Re", 1.5, "Conversational, speech-level flow", "Straight"),
                ("Re–Ga", 1.0, "Gentle narrative step", "Kan Swara"),
                ("Ga–Ma–Ga", 1.5, "Warm melodic wave", "Meend"),
                ("Re–Sa", 2.0, "Intimate resting cadence", "Vibrato")
            ]
        elif "bridge" in sec:
            melodic_archetypes = [
                ("Ma–Pa–Dha", 2.0, "Ascending high register entry", "Straight"),
                ("Dha–Ni", 1.5, "High emotional tension", "Meend"),
                ("Sa'–Ni–Dha", 2.5, "Climax peak at high octave", "Vibrato"),
                ("Pa–Ma–Ga", 2.0, "Dramatic suspended breath", "Straight")
            ]
        else:
            melodic_archetypes = [
                ("Sa–Re", 1.0, "Tender pickup", "Straight"),
                ("Ga–Pa", 2.0, "Warm sustained chord tone", "Vibrato")
            ]

        total_beats = 0.0

        for i, w in enumerate(words):
            pattern = melodic_archetypes[i % len(melodic_archetypes)]
            # If last word of line, give it a long held cadence
            if i == num_words - 1:
                direction = "Pa–Ma–Ga" if "chorus" in sec else "Ga–Re–Sa"
                beats = 3.0
                perf = "Emotional, sustained resolution"
                ornament = "Vibrato"
                breath = "[BREATH BEFORE NEXT PHRASE]"
            else:
                direction = pattern[0]
                beats = pattern[1]
                perf = pattern[2]
                ornament = pattern[3]
                breath = None

            sec_dur = self.duration_engine.get_duration_in_seconds(beats, bpm)
            total_beats += beats

            stretch_info = self.stretching_engine.analyze_word_stretchability(w)

            units.append(WordMelodyUnit(
                word=w,
                melody_direction=direction,
                duration_beats=beats,
                duration_seconds=sec_dur,
                performance=perf,
                ornament=ornament,
                vowel_extension=stretch_info["recommended_stretch"],
                breath_cue=breath
            ))

        total_seconds = self.duration_engine.get_duration_in_seconds(total_beats, bpm)

        # Build Markdown Table
        table_lines = [
            f"### Word-Level Melody Direction: \"{line}\"",
            f"*Key: {root_key} {scale_type.capitalize()} | Tempo: {bpm} BPM | Total Phrase Duration: {total_beats} beats ({total_seconds}s)*\n",
            "| Word / Phrase | Melody Direction | Duration | Performance Expression | Ornament / Extension |",
            "|---|---|---|---|---|"
        ]

        for u in units:
            dur_str = f"{u.duration_beats} beat{'s' if u.duration_beats != 1.0 else ''} ({u.duration_seconds}s)"
            orn_ext = f"{u.ornament} (`{u.vowel_extension}`)"
            table_lines.append(f"| **{u.word}** | `{u.melody_direction}` | {dur_str} | {u.performance} | {orn_ext} |")

        table_md = "\n".join(table_lines)

        return LineMelodyPlan(
            line_text=line,
            units=units,
            total_beats=total_beats,
            total_seconds=total_seconds,
            table_markdown=table_md
        )
