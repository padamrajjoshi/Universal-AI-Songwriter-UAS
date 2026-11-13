"""Production-Ready Song Formatter.

Assembles clean performance lyrics, full studio producer sheets,
and Suno/Udio generation packages into a unified ProductionExport model.
"""

from typing import List, Dict, Any, Optional
import json
from uas.core.models import Song, ProductionExport
from uas.core.enums import VocalCue
from uas.export.suno_udio import SunoUdioExporter
from uas.quality.evaluator import QualityEvaluator


class ProductionFormatter:
    """Creates studio-grade recording sheets and platform-ready outputs."""

    def __init__(self):
        self.suno_exporter = SunoUdioExporter()
        self.quality_evaluator = QualityEvaluator()

    def format_for_production(self, song: Song) -> ProductionExport:
        """Create complete production package for a completed Song."""
        suno_prompt = self.suno_exporter.generate_style_prompt(song)
        suno_lyrics = self.suno_exporter.generate_lyrics_with_tags(song)

        # 1. Clean Lyrics (for performers, teleprompters, or liner notes)
        clean_blocks = []
        for sec in song.sections:
            lines_str = "\n".join(line.text for line in sec.lines)
            clean_blocks.append(f"[{sec.display_title}]\n{lines_str}")
        clean_lyrics = "\n\n".join(clean_blocks)

        # 2. Producer Cheat Sheet
        quality = self.quality_evaluator.evaluate_song(song)
        genres_list = [g.value.capitalize() for g in song.genres]

        sheet_lines = [
            f"# MUSIC PRODUCTION CHEAT SHEET: {song.title}",
            "=" * 60,
            f"• Language Mode:      {song.language_mode.display_name}",
            f"• Primary Genre:      {', '.join(genres_list)}",
            f"• Mood / Vibe:        {song.mood}",
            f"• Suggested Tempo:    {song.suggested_tempo_bpm} BPM",
            f"• Suggested Key:      {song.suggested_key}",
            f"• Time Signature:     {song.time_signature}",
            f"• Vocal Arrangement:  {song.vocal_arrangement.value.replace('_', ' ').title()}",
            f"• Concept / Theme:    {song.central_theme or song.concept}",
            f"• Target Audience:    {song.intended_audience}",
            f"• Overall Quality:    {quality.overall_score}/100 ({quality.grade})",
            "-" * 60,
            "\n## PERFORMANCE & VOCAL DELIVERY NOTES",
        ]

        for sec in song.sections:
            sheet_lines.append(f"\n### {sec.display_title}")
            sheet_lines.append(f"• Vocal Assignment: {sec.vocal_assignment.value}")
            if sec.performance_notes:
                sheet_lines.append(f"• Performance Note: {sec.performance_notes}")
            for l in sec.lines:
                meta = f"[Syllables: {l.syllable_count}"
                if l.matra_count is not None:
                    meta += f" | Matras: {l.matra_count}"
                meta += "]"
                sheet_lines.append(f"  {l.text:<50} {meta}")

        sheet_lines.extend([
            "\n" + "-" * 60,
            "## QUALITY CONTROL SUMMARY",
            f"• Total Score: {quality.overall_score}/100",
            f"• Pronunciation / Singability: {quality.breakdown.pronunciation_singability}/10",
            f"• Rhythm & Meter:             {quality.breakdown.rhythm_consistency}/10",
            f"• Syllable Stability:         {quality.breakdown.syllable_balance}/10",
            f"• Rhyme Quality:              {quality.breakdown.rhyme_quality}/10",
            f"• Imagery & Poetics:          {quality.breakdown.originality_imagery}/10",
            "\nStrengths: " + "; ".join(quality.strengths[:3]),
            "Recommendations: " + "; ".join(quality.actionable_recommendations[:2]),
            "=" * 60,
        ])

        producer_sheet = "\n".join(sheet_lines)

        return ProductionExport(
            title=song.title,
            language_mode=song.language_mode.value,
            genres=genres_list,
            mood=song.mood,
            tempo_bpm=song.suggested_tempo_bpm,
            key_signature=song.suggested_key,
            time_signature=song.time_signature,
            vocal_arrangement=song.vocal_arrangement.value,
            clean_lyrics=clean_lyrics,
            suno_udio_prompt=suno_prompt,
            suno_udio_lyrics=suno_lyrics,
            producer_cheat_sheet=producer_sheet,
        )

    def export_to_json(self, export: ProductionExport) -> str:
        """Export production package as structured JSON."""
        return json.dumps(export.to_dict(), ensure_ascii=False, indent=2)

    def export_to_markdown(self, export: ProductionExport) -> str:
        """Export production package as formatted Markdown."""
        return (
            f"# {export.title}\n\n"
            f"**Language:** {export.language_mode} | **Genre:** {', '.join(export.genres)} | "
            f"**Tempo:** {export.tempo_bpm} BPM | **Key:** {export.key_signature}\n\n"
            f"## Clean Lyrics\n\n```\n{export.clean_lyrics}\n```\n\n"
            f"## Suno / Udio Generation Prompt\n\n```\n{export.suno_udio_prompt}\n```\n\n"
            f"## Suno / Udio Lyrics with Tags\n\n```\n{export.suno_udio_lyrics}\n```\n\n"
            f"## Studio Producer Sheet\n\n```\n{export.producer_cheat_sheet}\n```\n"
        )
