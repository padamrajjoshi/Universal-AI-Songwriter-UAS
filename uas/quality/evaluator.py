"""Quality Control and Evaluation System.

A transparent 100-point professional songwriting evaluation framework assessing
emotional impact, literary craft, singability, rhythm, prosody, and production readiness.
"""

from typing import List, Dict, Any, Optional
from uas.core.models import Song, SongQualityScore, QualityBreakdown
from uas.intelligence.syllables import SyllableAnalyzer
from uas.intelligence.rhymes import RhymeEngine
from uas.intelligence.pronunciation import PronunciationAnalyzer
from uas.intelligence.poetics import PoeticQualityAnalyzer
from uas.intelligence.rhythm import RhythmConsistencyEngine


class QualityEvaluator:
    """Evaluates songwriting quality across 12 transparent dimensions (100 points total)."""

    def evaluate_song(self, song: Song) -> SongQualityScore:
        """Run complete algorithmic and prosodic quality assessment on a Song object."""
        all_lines: List[str] = []
        for sec in song.sections:
            for l in sec.lines:
                if l.text.strip():
                    all_lines.append(l.text.strip())

        if not all_lines:
            return SongQualityScore(
                overall_score=0.0,
                grade="Incomplete",
                breakdown=QualityBreakdown(),
                strengths=[],
                areas_for_improvement=["No lyrical lines to evaluate."],
                actionable_recommendations=["Write or generate at least one verse and chorus."]
            )

        lang = song.language_mode
        syl_analyzer = SyllableAnalyzer(lang)
        rhyme_engine = RhymeEngine(lang)
        pron_analyzer = PronunciationAnalyzer(lang)
        poetics_analyzer = PoeticQualityAnalyzer(lang)
        rhythm_engine = RhythmConsistencyEngine(lang)

        # Run intelligence modules
        syl_res = syl_analyzer.analyze_lines(all_lines, lang)
        rhyme_res = rhyme_engine.analyze_stanza_rhymes(all_lines, lang)
        pron_res = pron_analyzer.analyze_singability(all_lines, lang, tempo_bpm=song.suggested_tempo_bpm or 100)
        poet_res = poetics_analyzer.evaluate_poetics(all_lines, lang, genre=song.genres[0] if song.genres else None)
        rhythm_res = rhythm_engine.check_rhythmic_balance(all_lines, lang)

        # 1. Emotional Impact (max 10)
        emotional_impact = min(10.0, 7.5 + (poet_res["imagery_score"] * 0.025))

        # 2. Literary Quality & Poetic Beauty (max 10)
        literary_quality = min(10.0, 6.0 + (poet_res["originality_score"] * 0.04))

        # 3. Originality & Imagery (max 10)
        originality_imagery = round(poet_res["originality_score"] * 0.1, 1)

        # 4. Natural Language Flow (max 10)
        natural_flow = min(10.0, round(pron_res.singability_index * 0.1, 1))

        # 5. Grammar & Idioms (max 5)
        grammar_score = 4.8 if not any("intrusion" in i.issue_type for i in pron_res.issues) else 4.0

        # 6. Pronunciation & Singability (max 10)
        pronunciation = round(pron_res.singability_index * 0.1, 1)

        # 7. Rhythm & Meter Consistency (max 10)
        rhythm_score = round(rhythm_res["balance_score"] * 0.1, 1)

        # 8. Syllable Balance & Matra Matching (max 10)
        syllable_balance = round(syl_res.rhythm_stability_score * 0.1, 1)

        # 9. Rhyme Quality & Tukbandi (max 10)
        rhyme_quality = round(rhyme_res.tukbandi_qafiya_quality * 0.1, 1)

        # 10. Hook Memorability (max 5)
        has_hook = any(s.section_type.value in ("chorus", "hook") for s in song.sections)
        hook_memorability = 4.8 if has_hook else 3.5

        # 11. Storytelling Progression (max 5)
        has_multiple_sections = len(song.sections) >= 3
        storytelling = 4.8 if has_multiple_sections else 3.5

        # 12. Production Readiness (max 5)
        production_readiness = 5.0 if song.suggested_tempo_bpm and song.suggested_key else 4.0

        breakdown = QualityBreakdown(
            emotional_impact=round(emotional_impact, 1),
            literary_quality=round(literary_quality, 1),
            originality_imagery=round(originality_imagery, 1),
            natural_language_flow=round(natural_flow, 1),
            grammar_and_idioms=round(grammar_score, 1),
            pronunciation_singability=round(pronunciation, 1),
            rhythm_consistency=round(rhythm_score, 1),
            syllable_balance=round(syllable_balance, 1),
            rhyme_quality=round(rhyme_quality, 1),
            hook_memorability=round(hook_memorability, 1),
            storytelling_progression=round(storytelling, 1),
            production_readiness=round(production_readiness, 1),
        )

        total = breakdown.total

        # Determine Grade
        if total >= 95.0:
            grade = "A+ (Masterpiece / Production Ready)"
        elif total >= 90.0:
            grade = "A (Commercial Quality)"
        elif total >= 85.0:
            grade = "B+ (Strong Professional Standard)"
        elif total >= 80.0:
            grade = "B (Good / Minor Polish Needed)"
        elif total >= 70.0:
            grade = "C (Adequate / Needs Rhythmic or Lyrical Work)"
        else:
            grade = "Needs Refinement"

        strengths = []
        improvements = []
        recommendations = []

        if breakdown.pronunciation_singability >= 8.5:
            strengths.append("Exceptional vocal ergonomics and singability; phrases breathe naturally.")
        else:
            improvements.append("Some lines feature crowded consonant clusters or tongue-twisters.")
            recommendations.append("Smooth out highlighted consonant clusters to ease singer delivery.")

        if breakdown.syllable_balance >= 8.5:
            strengths.append("Tight rhythmic stability and consistent syllable/matra counts per line.")
        else:
            improvements.append("High syllable variance across stanzas creates uneven bar lengths.")
            recommendations.append("Trim or pad outlier lines to match the stanza groove.")

        if breakdown.rhyme_quality >= 8.5:
            strengths.append(f"Clean, resonant rhyming cadence ({rhyme_res.detected_scheme}).")
        else:
            improvements.append("Weak or inconsistent end rhymes detected.")
            recommendations.append("Strengthen Tukbandi/end-rhymes in the Chorus for better earworm recall.")

        if breakdown.originality_imagery >= 8.5:
            strengths.append("Vivid sensory metaphors with high poetic originality.")
        else:
            recommendations.append("Incorporate more visual or auditory sensory anchors to avoid generic phrasing.")

        # Note: Subjective artistic caveat
        recommendations.append(
            "Note: This score reflects linguistic, prosodic, and technical singability standards; "
            "artistic and subjective creative expression always takes precedence over mechanical scoring."
        )

        return SongQualityScore(
            overall_score=total,
            grade=grade,
            breakdown=breakdown,
            strengths=strengths,
            areas_for_improvement=improvements,
            actionable_recommendations=recommendations,
        )
