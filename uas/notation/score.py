"""Complete Music Score Orchestrator for Universal AI Songwriter v2.1.

Coordinates score generation across 8 distinct professional sheet formats:
1. Devanagari Sargam Sheet (Bhatkhande)
2. Roman Sargam Sheet
3. Western Staff Sheet
4. Vocal Performance Sheet
5. Lyric Alignment Sheet
6. Taal and Rhythm Cycle Sheet
7. MusicXML 3.1 Document
8. Standard MIDI File (SMF Type 0/1)
"""

from typing import List, Dict, Any, Optional
from uas.notation.models import NotationScore, NotationMeasure, NotationNote
from uas.notation.indian.bhatkhande import BhatkhandeEngine
from uas.notation.indian.modern import ModernSargamEngine
from uas.notation.indian.taal_grid import TaalGridEngine
from uas.notation.western.staff import StaffVisualizer
from uas.notation.western.musicxml import MusicXMLExporter
from uas.notation.vocal.symbols import VocalSymbolParser
from uas.notation.validator import NotationValidator
from uas.notation.converter import NotationConverter
from uas.audio.midi import MIDIExporter


class ScoreOrchestrator:
    """Central orchestrator for generating multi-notation professional scores."""

    @classmethod
    def render_devanagari_sargam_sheet(cls, score: NotationScore) -> str:
        """Render complete Bhatkhande Devanagari sheet."""
        header = [
            f"🎵 स्वरलिपि (Devanagari Sargam Score) — {score.title}",
            f"राग/स्केल (Raga/Scale): {score.scale_or_raga} | थाट/की (Key): {score.root_key} | गति (BPM): {score.bpm}",
            f"ताल (Taal): {score.taal_name or 'Keharwa'} | समयावधि (Duration): {score.total_duration_seconds:.1f}s",
            "=" * 72,
        ]
        body = BhatkhandeEngine.render_bhatkhande_score(score.measures, score.taal_name or "Keharwa", use_devanagari=True)
        return "\n".join(header) + "\n" + body

    @classmethod
    def render_roman_sargam_sheet(cls, score: NotationScore) -> str:
        """Render Romanized Sargam sheet with Western key context."""
        header = [
            f"🎵 Roman Sargam Score — {score.title}",
            f"Scale/Raga: {score.scale_or_raga} | Root: {score.root_key} | Tempo: {score.bpm} BPM",
            f"Taal: {score.taal_name or 'Keharwa'} | Time: {score.time_signature[0]}/{score.time_signature[1]}",
            "=" * 72,
        ]
        body = BhatkhandeEngine.render_bhatkhande_score(score.measures, score.taal_name or "Keharwa", use_devanagari=False)
        return "\n".join(header) + "\n" + body

    @classmethod
    def render_western_staff_sheet(cls, score: NotationScore) -> str:
        """Render Western 5-line staff representation and ABC summary."""
        header = [
            f"🎵 Western Staff Score — {score.title}",
            f"Key: {score.root_key} | Tempo: {score.bpm} BPM | Time Signature: {score.time_signature[0]}/{score.time_signature[1]}",
            "=" * 72,
        ]
        body = StaffVisualizer.render_ascii_staff(
            score.measures,
            score.clef,
            score.root_key,
            f"{score.time_signature[0]}/{score.time_signature[1]}"
        )
        return "\n".join(header) + "\n" + body

    @classmethod
    def render_vocal_performance_sheet(cls, score: NotationScore) -> str:
        """Render performance direction sheet with vocal registers, breath marks, and ornaments."""
        lines = [
            f"🎤 Vocal Performance & Execution Sheet — {score.title}",
            f"Lead Vocalist Tessitura: Key of {score.root_key} | Tempo: {score.bpm} BPM",
            "=" * 72,
        ]
        for m_idx, m in enumerate(score.measures, start=1):
            lines.append(f"\n[Bar {m_idx:02d}]")
            for n in m.notes:
                p_info = "REST" if n.is_rest else f"{n.pitch_western} ({n.pitch_sargam})"
                dur_info = f"{n.beats:.2f} beat(s)"
                v_str = VocalSymbolParser.format_vocal_score_line(n)
                dyn_info = f"Dynamic: {n.dynamic.value}" if n.dynamic else ""
                lines.append(f"  • {p_info:<14} | {dur_info:<12} | {v_str} {dyn_info}")
        lines.append("=" * 72)
        return "\n".join(lines)

    @classmethod
    def render_lyric_alignment_sheet(cls, score: NotationScore) -> str:
        """Render tabular alignment of lyrics against beat divisions and durations."""
        lines = [
            f"📖 Lyric & Beat Alignment Sheet — {score.title}",
            "=" * 72,
            f"{'Bar':<6} | {'Beat':<6} | {'Pitch':<8} | {'Duration (s)':<14} | {'Lyrical Word':<20} | {'Vocal Technique'}",
            "-" * 72,
        ]
        for m_idx, m in enumerate(score.measures, start=1):
            accum_beat = 1.0
            for n in m.notes:
                sec = (n.beats / max(1, score.bpm)) * 60.0
                p_str = "R" if n.is_rest else n.pitch_western
                w_str = n.lyric_word or "-"
                t_str = ",".join(t.value for t in n.vocal_techniques) or "-"
                lines.append(f"{m_idx:<6} | {accum_beat:<6.1f} | {p_str:<8} | {sec:<14.3f} | {w_str:<20} | {t_str}")
                accum_beat += n.beats
        lines.append("=" * 72)
        return "\n".join(lines)

    @classmethod
    def render_taal_rhythm_sheet(cls, score: NotationScore) -> str:
        """Render South Asian rhythmic taal cycle matrix."""
        return TaalGridEngine.generate_taal_sheet(score.taal_name or "Keharwa", score.measures)

    @classmethod
    def export_musicxml(cls, score: NotationScore, output_path: Optional[str] = None) -> str:
        """Export score to MusicXML 3.1 format string and optionally save to disk."""
        xml_content = MusicXMLExporter.score_to_musicxml(score)
        if output_path:
            with open(output_path, "w", encoding="utf-8") as f:
                f.write(xml_content)
        return xml_content

    @classmethod
    def export_midi(cls, score: NotationScore, output_path: str) -> str:
        """Export melody notes from score to a Standard MIDI File."""
        melody_events = []
        for m in score.measures:
            for n in m.notes:
                melody_events.append(n)

        events_tuples = NotationConverter.notes_to_midi_events(melody_events, ticks_per_beat=480)
        midi_bytes = MIDIExporter.create_midi_bytes(
            events=events_tuples,
            bpm=score.bpm,
            time_sig_num=score.time_signature[0],
            time_sig_denom=score.time_signature[1],
            track_name=score.title
        )
        with open(output_path, "wb") as f:
            f.write(midi_bytes)
        return output_path

    @classmethod
    def generate_complete_score_package(cls, score: NotationScore) -> Dict[str, Any]:
        """Generate all 8 score formats and run comprehensive validation."""
        validation = NotationValidator.validate_score(score)
        return {
            "title": score.title,
            "validation": validation,
            "devanagari_sargam": cls.render_devanagari_sargam_sheet(score),
            "roman_sargam": cls.render_roman_sargam_sheet(score),
            "western_staff": cls.render_western_staff_sheet(score),
            "vocal_performance": cls.render_vocal_performance_sheet(score),
            "lyric_alignment": cls.render_lyric_alignment_sheet(score),
            "taal_rhythm": cls.render_taal_rhythm_sheet(score),
            "musicxml": cls.export_musicxml(score),
        }
