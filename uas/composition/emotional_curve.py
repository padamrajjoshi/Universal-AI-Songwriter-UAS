"""Emotional Arc and Intensity Curve Mapping Engine for UAS v2.0.

Provides narrative and dynamic trajectory tracking across all song sections.
"""

from typing import List, Dict, Any


class EmotionalCurveEngine:
    """Generates dynamic emotional trajectories and visual ASCII/Markdown curves."""

    def generate_ascii_curve(self, section_intensities: List[Dict[str, Any]]) -> str:
        """Render a clean visual ASCII graph showing emotional arc across sections."""
        lines = ["Dynamic Emotional Intensity Arc (0% - 100%):", "----------------------------------------------"]
        for sec in section_intensities:
            name = sec["section"]
            pct = sec["intensity_percentage"]
            bar_len = int(pct / 4)
            bar = "█" * bar_len + "░" * (25 - bar_len)
            lines.append(f"{name:<14} [{bar}] {pct:>3}% - {sec.get('performance_guidance', '')}")
        lines.append("----------------------------------------------")
        return "\n".join(lines)
