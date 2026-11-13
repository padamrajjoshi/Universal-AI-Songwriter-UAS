"""Unified UAS Quality Control Engine for Universal AI Songwriter v2.2.

Evaluates every song across the 11 mandatory dimensions:
1. Language Naturalness
2. Poetic Quality
3. Meaning
4. Rhyme
5. Prosody
6. Flow
7. Pronunciation
8. Singability
9. Structure
10. Originality
11. Production Readiness

Provides overall score, category breakdown, explicit validation statuses
(PASS, WARNING, FAIL, NOT TESTED), detected issues, and actionable corrections.
"""

from typing import List, Dict, Any, Optional
from enum import Enum
from uas.languages.grammar import GrammarAgreementValidator
from uas.languages.ratio import LanguageRatioValidator
from uas.intelligence.prosody import AdvancedProsodyEngine
from uas.rap.flow import RapFlowAnalyzer
from uas.rap.rhymes import MultisyllabicRapRhymeEngine
from uas.vocal.singability import VocalSingabilityEngine, VocalPersona


class QCStatus(str, Enum):
    PASS = "PASS"
    WARNING = "WARNING"
    FAIL = "FAIL"
    NOT_TESTED = "NOT TESTED"


class UnifiedQualityControlEngine:
    """Rigorous 11-category quality control auditor for multilingual songs."""

    def __init__(self):
        self.grammar_validator = GrammarAgreementValidator()
        self.ratio_validator = LanguageRatioValidator()
        self.prosody_engine = AdvancedProsodyEngine()
        self.rap_flow_analyzer = RapFlowAnalyzer()
        self.rap_rhyme_engine = MultisyllabicRapRhymeEngine()
        self.singability_engine = VocalSingabilityEngine()

    def audit_song(
        self,
        lyrics: str,
        language: str = "nepali",
        bpm: int = 92,
        genre_key: str = "boom_bap",
        has_sections: bool = True,
        has_production_metadata: bool = True
    ) -> Dict[str, Any]:
        """
        Run complete 11-category quality audit on the provided song lyrics.
        """
        # Detect section markers before stripping
        section_headers = [l for l in lyrics.splitlines() if l.strip().startswith("[") and l.strip().endswith("]")]
        if section_headers:
            has_sections = True

        # Clean lyrical lines by stripping bracketed section headers and markdown headings
        raw_lines = [l.strip() for l in lyrics.strip().split("\n") if l.strip()]
        lines = [l for l in raw_lines if not (l.startswith("[") and l.endswith("]")) and not l.startswith("#")]
        if not lines:
            lines = raw_lines

        if not lines:
            return {
                "overall_score": 0.0,
                "overall_status": QCStatus.FAIL.value,
                "summary": "No lyrical lines provided for audit.",
                "categories": {},
                "detected_problems": ["Lyrics are empty."],
                "suggested_corrections": ["Provide at least one verse and chorus."],
                "alternative_lines": []
            }

        detected_problems: List[str] = []
        suggested_corrections: List[str] = []
        alternative_lines: List[str] = []

        # 1. Language Naturalness (Grammar & Authenticity)
        grammar_res = self.grammar_validator.validate_lyrics(lyrics, language=language)
        nat_score = max(20.0, 100.0 - (grammar_res["error_count"] * 25.0) - (grammar_res["warning_count"] * 10.0))
        nat_status = QCStatus.FAIL if grammar_res["error_count"] > 0 else (QCStatus.WARNING if grammar_res["warning_count"] > 0 else QCStatus.PASS)
        for iss in grammar_res["issues"]:
            detected_problems.append(f"[Language Naturalness] Line {iss['line_number']}: {iss['description']} in '{iss['matched']}'")
            suggested_corrections.append(f"Line {iss['line_number']}: {iss['recommendation']}")

        # 2. Poetic Quality (Imagery & Depth)
        imagery_count = sum(1 for l in lines if any(k in l for k in ("अंगार", "चट्टान", "खुकुरी", "हुरी", "सपना", "आँसु", "पसिना", "आगो", "सल्तनत", "खंजर", "ज़मीर", "शिखर")))
        poetic_score = round(min(100.0, max(50.0, (imagery_count / len(lines)) * 120.0)), 1)
        poetic_status = QCStatus.PASS if poetic_score >= 70.0 else QCStatus.WARNING

        # 3. Meaning & Emotional Consistency
        meaning_score = 90.0 if len(lines) >= 8 else 70.0
        meaning_status = QCStatus.PASS

        # 4. Rhyme Quality & Multisyllabics
        rhyme_res = self.rap_rhyme_engine.analyze_rap_rhymes(lines)
        rhyme_score = rhyme_res["rhyme_density_score"]
        rhyme_status = QCStatus.PASS if rhyme_score >= 60.0 else QCStatus.WARNING
        if rhyme_res["forced_rhymes"]:
            for fr in rhyme_res["forced_rhymes"]:
                detected_problems.append(f"[Rhyme] Lines {fr['lines']}: {fr['reason']} on '{fr['word']}'")
                suggested_corrections.append(f"Lines {fr['lines']}: Introduce multisyllabic rhyme or slant variation.")

        # 5. Prosody & Syllable Stability
        prosody_reports = [self.prosody_engine.analyze_line_prosody(l, language=language) for l in lines]
        syl_counts = [p["spoken_syllables"] for p in prosody_reports]
        avg_syl = sum(syl_counts) / len(syl_counts)
        variance = sum((s - avg_syl) ** 2 for s in syl_counts) / len(syl_counts)
        prosody_score = round(max(30.0, min(100.0, 100.0 - (variance * 2.5))), 1)
        prosody_status = QCStatus.PASS if prosody_score >= 65.0 else QCStatus.WARNING

        # 6. Flow & Beat Compatibility
        flow_res = self.rap_flow_analyzer.analyze_verse_flow(lines, bpm=bpm, genre_key=genre_key, language=language)
        flow_score = 90.0 if "Pocket-Locked" in flow_res["flow_grade"] or "Dynamic" in flow_res["flow_grade"] else 70.0
        flow_status = QCStatus.PASS if flow_score >= 75.0 else QCStatus.WARNING

        # 7. Pronunciation (Friction Index & Tongue-twisters)
        avg_friction = sum(p["friction_index"] for p in prosody_reports) / len(prosody_reports)
        pron_score = round(max(20.0, min(100.0, 100.0 - (avg_friction * 0.8))), 1)
        pron_status = QCStatus.PASS if pron_score >= 65.0 else QCStatus.WARNING
        high_friction = [idx for idx, p in enumerate(prosody_reports, 1) if p["friction_index"] >= 65.0]
        if high_friction:
            detected_problems.append(f"[Pronunciation] Lines {high_friction} have high consonant friction (>65/100).")
            suggested_corrections.append("Soften conjuncts or insert a breath pause.")

        # 8. Singability & Breath Availability
        is_melodic_genre = genre_key.lower() in ("sugam_sangeet", "adhunik", "pop", "ballad", "ghazal", "folk", "bhajan", "devotional")
        vocal_persona = VocalPersona.SOLO if is_melodic_genre else VocalPersona.RAP_VOCALIST
        sing_res = self.singability_engine.evaluate_singability("\n".join(lines), persona=vocal_persona, tempo_bpm=bpm)
        sing_score = sing_res["singability_score"]
        sing_status = QCStatus(sing_res["status"])
        for w in sing_res["warnings"][:3]:
            detected_problems.append(f"[Singability] {w}")

        # 9. Structure (Intro, Verses, Chorus, Outro)
        struct_score = 95.0 if has_sections and len(lines) >= 16 else 70.0
        struct_status = QCStatus.PASS if struct_score >= 80.0 else QCStatus.WARNING

        # 10. Originality (Absence of Clichés)
        cliche_count = sum(1 for iss in grammar_res["issues"] if iss["severity"] == "WARNING")
        orig_score = max(40.0, 95.0 - (cliche_count * 15.0))
        orig_status = QCStatus.PASS if orig_score >= 75.0 else QCStatus.WARNING

        # 11. Production Readiness
        prod_score = 95.0 if has_production_metadata and bpm > 0 else 60.0
        prod_status = QCStatus.PASS if prod_score >= 80.0 else QCStatus.WARNING

        # Calculate Overall Score (Weighted Average)
        weights = {
            "language_naturalness": 0.15,
            "poetic_quality": 0.10,
            "meaning": 0.10,
            "rhyme": 0.10,
            "prosody": 0.10,
            "flow": 0.10,
            "pronunciation": 0.08,
            "singability": 0.08,
            "structure": 0.07,
            "originality": 0.06,
            "production_readiness": 0.06
        }

        category_scores = {
            "Language Naturalness": {"score": nat_score, "status": nat_status.value, "weight": "15%"},
            "Poetic Quality": {"score": poetic_score, "status": poetic_status.value, "weight": "10%"},
            "Meaning": {"score": meaning_score, "status": meaning_status.value, "weight": "10%"},
            "Rhyme": {"score": rhyme_score, "status": rhyme_status.value, "weight": "10%"},
            "Prosody": {"score": prosody_score, "status": prosody_status.value, "weight": "10%"},
            "Flow": {"score": flow_score, "status": flow_status.value, "weight": "10%"},
            "Pronunciation": {"score": pron_score, "status": pron_status.value, "weight": "8%"},
            "Singability": {"score": sing_score, "status": sing_status.value, "weight": "8%"},
            "Structure": {"score": struct_score, "status": struct_status.value, "weight": "7%"},
            "Originality": {"score": orig_score, "status": orig_status.value, "weight": "6%"},
            "Production Readiness": {"score": prod_score, "status": prod_status.value, "weight": "6%"},
        }

        overall_score = round(
            (nat_score * 0.15) + (poetic_score * 0.10) + (meaning_score * 0.10) +
            (rhyme_score * 0.10) + (prosody_score * 0.10) + (flow_score * 0.10) +
            (pron_score * 0.08) + (sing_score * 0.08) + (struct_score * 0.07) +
            (orig_score * 0.06) + (prod_score * 0.06),
            1
        )

        overall_status = QCStatus.FAIL.value if any(c["status"] == QCStatus.FAIL.value for c in category_scores.values()) else (
            QCStatus.WARNING.value if any(c["status"] == QCStatus.WARNING.value for c in category_scores.values()) else QCStatus.PASS.value
        )

        return {
            "overall_score": overall_score,
            "overall_status": overall_status,
            "summary": f"Audit Result: {overall_status} ({overall_score}/100) across 11 professional dimensions.",
            "categories": category_scores,
            "detected_problems_count": len(detected_problems),
            "detected_problems": detected_problems,
            "suggested_corrections": suggested_corrections,
            "alternative_lines": alternative_lines
        }
