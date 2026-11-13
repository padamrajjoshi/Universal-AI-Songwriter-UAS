"""Vocal Safety and Physiological Health Analyzer for UAS v2.1.

Evaluates vocal strain hazards, excessive sustained tessitura, abrupt register jumps,
and insufficient breathing opportunities, offering actionable, safer musical alternatives.
"""

from typing import List, Dict, Any, Optional
from uas.music.theory import MusicTheory
from uas.notation.models import NotationNote, BreathMark, VocalTechnique, NotationScore
from uas.vocal.singer_profile import SingerVoiceProfile


class VocalSafetyAnalyzer:
    """Analyzes song notation for vocal strain hazards and provides safer alternatives."""

    DISCLAIMER = (
        "VOCAL HEALTH NOTICE: Universal AI Songwriter provides acoustic and physiological "
        "vocal performance guidance for music production. It does not diagnose vocal cord "
        "pathologies or guarantee clinical medical safety. If experiencing persistent hoarseness "
        "or vocal fatigue lasting longer than 48 hours, consult a licensed laryngologist."
    )

    @classmethod
    def evaluate_vocal_safety(
        cls,
        notes: List[NotationNote],
        singer_profile: Optional[SingerVoiceProfile] = None,
        bpm: int = 90
    ) -> Dict[str, Any]:
        """
        Analyze a sequence of notes for vocal safety hazards.
        """
        hazards = []
        recommendations = []

        # Default boundaries if no profile provided (Tenor/Baritone middle)
        low_limit_midi = singer_profile.lowest_midi if singer_profile else 45  # A2
        high_limit_midi = singer_profile.highest_midi if singer_profile else 69 # A4
        high_tessitura_threshold = high_limit_midi - 2  # Top 2 semitones

        accum_syllables_without_breath = 0
        consecutive_high_beats = 0.0
        prev_note: Optional[NotationNote] = None

        for idx, note in enumerate(notes, start=1):
            if note.is_rest:
                accum_syllables_without_breath = 0
                consecutive_high_beats = 0.0
                prev_note = note
                continue

            if note.breath != BreathMark.NONE:
                accum_syllables_without_breath = 0

            if note.lyric_word:
                accum_syllables_without_breath += 1

            # 1. Pitch Range Violation
            if note.midi_number > high_limit_midi:
                hazards.append({
                    "hazard_type": "EXCESSIVE_PITCH_HEIGHT",
                    "note_index": idx,
                    "pitch": note.pitch_western,
                    "lyric": note.lyric_word,
                    "message": f"Pitch {note.pitch_western} exceeds comfortable upper limit ({MusicTheory.midi_to_note(high_limit_midi)}) by {note.midi_number - high_limit_midi} semitones.",
                    "safer_alternative": f"Transpose song down {note.midi_number - high_limit_midi} semitone(s) or sing an octave lower."
                })
            elif note.midi_number < low_limit_midi:
                hazards.append({
                    "hazard_type": "EXCESSIVE_PITCH_DEPTH",
                    "note_index": idx,
                    "pitch": note.pitch_western,
                    "lyric": note.lyric_word,
                    "message": f"Pitch {note.pitch_western} drops below comfortable lower limit ({MusicTheory.midi_to_note(low_limit_midi)}).",
                    "safer_alternative": "Transpose key upward."
                })

            # 2. Excessive Sustained High Notes
            if note.midi_number >= high_tessitura_threshold:
                consecutive_high_beats += note.beats
                sec = (consecutive_high_beats / max(1, bpm)) * 60.0
                if consecutive_high_beats >= 4.0 or sec > 3.0:
                    hazards.append({
                        "hazard_type": "SUSTAINED_TESSITURA_FATIGUE",
                        "note_index": idx,
                        "pitch": note.pitch_western,
                        "lyric": note.lyric_word,
                        "message": f"Vocalist held in high tessitura ({note.pitch_western}) for {consecutive_high_beats:.1f} beats ({sec:.1f}s) without release.",
                        "safer_alternative": "Break note with a gentle cascading descending embellishment or transition to Mixed/Head voice."
                    })
            else:
                consecutive_high_beats = 0.0

            # 3. Abrupt Register Leaps (> 10 semitones upward)
            if prev_note and not prev_note.is_rest:
                leap = note.midi_number - prev_note.midi_number
                if leap >= 11:
                    hazards.append({
                        "hazard_type": "ABRUPT_REGISTER_LEAP",
                        "note_index": idx,
                        "pitch": f"{prev_note.pitch_western} -> {note.pitch_western}",
                        "lyric": note.lyric_word,
                        "message": f"Steep ascending vocal jump of {leap} semitones without preparation note.",
                        "safer_alternative": "Insert a stepping Kan Swara (touch note) or apply Meend (slide) with an epilaryngeal twang setup."
                    })

            # 4. Insufficient Breathing Opportunities (> 12 syllables without breath)
            if accum_syllables_without_breath > 12:
                hazards.append({
                    "hazard_type": "INSUFFICIENT_BREATH_RECOVERY",
                    "note_index": idx,
                    "pitch": note.pitch_western,
                    "lyric": note.lyric_word,
                    "message": f"{accum_syllables_without_breath} consecutive lyrical words sung without a punctuation breath mark.",
                    "safer_alternative": "Insert a '[QUICK BREATH]' or an eighth-note rest after the hemistich."
                })
                accum_syllables_without_breath = 0

            # 5. Dangerous Vocal Forcing (Belt on high note without mix)
            if note.midi_number >= high_tessitura_threshold and VocalTechnique.BELT in note.vocal_techniques:
                recommendations.append(
                    f"Note {note.pitch_western} ('{note.lyric_word}'): Perform with Mixed Voice (Voce Mista) "
                    f"using acoustic twang rather than pushing heavy chest voice to avoid vocal fold edema."
                )

            prev_note = note

        # Calculate Safety Score (100 - penalties)
        penalty = min(80, len(hazards) * 15)
        safety_score = max(20, 100 - penalty)

        return {
            "safety_score": safety_score,
            "safety_grade": "Safe" if safety_score >= 85 else ("Caution" if safety_score >= 65 else "Hazardous"),
            "total_hazards": len(hazards),
            "hazards": hazards,
            "safer_recommendations": recommendations,
            "medical_disclaimer": cls.DISCLAIMER
        }
