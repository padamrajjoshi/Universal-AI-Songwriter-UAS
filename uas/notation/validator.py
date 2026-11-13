"""Symbol Validation and Error Detection Engine for Universal AI Songwriter v2.1.

Detects invalid symbols, measure duration mismatches, conflicting vocal instructions,
unmatched ties, invalid swara orthography, and ambiguous sustain markings,
providing detailed technical explanations and actionable corrections.
"""

from dataclasses import dataclass
from typing import List, Dict, Any, Optional, Tuple
from uas.notation.models import (
    NotationScore, NotationMeasure, NotationNote,
    VocalTechnique, Octave, NotationSystem
)


@dataclass
class NotationValidationError:
    """Detailed error or warning detected during score validation."""
    severity: str                           # "ERROR" or "WARNING"
    error_code: str                         # e.g. "ERR_MEASURE_DURATION_MISMATCH"
    location: str                           # e.g. "Measure 2, Beat 3"
    message: str
    detected_value: Any
    suggested_correction: str


class NotationValidator:
    """Validates musical scores, rhythmic measures, and performance symbols."""

    # Mutually exclusive vocal techniques
    CONFLICTING_TECHNIQUES = [
        (VocalTechnique.WHISPER, VocalTechnique.BELT, "Cannot simultaneously whisper and belt."),
        (VocalTechnique.CHEST, VocalTechnique.FALSETTO, "Cannot simultaneously engage pure chest voice and thin falsetto."),
        (VocalTechnique.HEAD, VocalTechnique.CHEST, "Cannot simultaneously engage pure head voice and pure chest voice without mix.")
    ]

    INVALID_KOMAL_SWARAS = {"Sa", "Pa"}  # Sa and Pa are Achala (immovable) in Indian music

    @classmethod
    def validate_score(cls, score: NotationScore) -> Dict[str, Any]:
        """Perform comprehensive validation across all measures, notes, and symbols."""
        errors: List[NotationValidationError] = []

        # 1. Validate Measure Durations
        for m_idx, m in enumerate(score.measures, start=1):
            expected = m.expected_beats
            actual = m.total_beats
            if abs(actual - expected) > 0.01:
                diff = expected - actual
                corr = f"Add a rest of {diff:+.2f} beats" if diff > 0 else f"Shorten notes by {abs(diff):.2f} beats"
                errors.append(NotationValidationError(
                    severity="ERROR",
                    error_code="ERR_MEASURE_DURATION_MISMATCH",
                    location=f"Measure {m_idx}",
                    message=f"Measure {m_idx} duration ({actual:.2f} beats) does not match time signature {m.time_signature[0]}/{m.time_signature[1]} ({expected:.2f} beats).",
                    detected_value=actual,
                    suggested_correction=corr
                ))

            # 2. Validate Notes within Measure
            prev_note: Optional[NotationNote] = None
            for n_idx, note in enumerate(m.notes, start=1):
                loc = f"Measure {m_idx}, Note {n_idx}"

                # Swara Orthography: Achala Swaras cannot be Komal
                if note.pitch_sargam in cls.INVALID_KOMAL_SWARAS and note.pitch_sargam.islower():
                    errors.append(NotationValidationError(
                        severity="ERROR",
                        error_code="ERR_INVALID_KOMAL_ACHALA",
                        location=loc,
                        message=f"Swara '{note.pitch_sargam}' is Achala (immovable) and cannot have a Komal variant.",
                        detected_value=note.pitch_sargam,
                        suggested_correction=f"Change to Shuddha '{note.pitch_sargam.capitalize()}'."
                    ))

                # Pitch Range Validation (Human vocal limits: MIDI 36 / C2 to MIDI 84 / C6)
                if not note.is_rest and note.midi_number > 0:
                    if note.midi_number < 36 or note.midi_number > 86:
                        errors.append(NotationValidationError(
                            severity="WARNING",
                            error_code="WARN_EXTREME_VOCAL_RANGE",
                            location=loc,
                            message=f"Pitch {note.pitch_western} (MIDI {note.midi_number}) lies outside normal human vocal performance boundaries (C2 to D6).",
                            detected_value=note.pitch_western,
                            suggested_correction="Transpose octave to bring within comfortable singer tessitura."
                        ))

                # Conflicting Vocal Techniques
                for t1, t2, reason in cls.CONFLICTING_TECHNIQUES:
                    if t1 in note.vocal_techniques and t2 in note.vocal_techniques:
                        errors.append(NotationValidationError(
                            severity="ERROR",
                            error_code="ERR_CONFLICTING_VOCAL_TECHNIQUE",
                            location=loc,
                            message=f"Conflicting vocal instructions on '{note.lyric_word or note.pitch_western}': [{t1.value.upper()}] and [{t2.value.upper()}]. {reason}",
                            detected_value=f"{t1.value}+{t2.value}",
                            suggested_correction=f"Choose either [{t1.value.upper()}] or [{t2.value.upper()}], not both."
                        ))

                # Validate Tied Notes (Tied notes must have identical pitch)
                if prev_note and prev_note.tied_to_next:
                    if prev_note.pitch_western != note.pitch_western and not note.is_rest:
                        errors.append(NotationValidationError(
                            severity="ERROR",
                            error_code="ERR_UNMATCHED_TIE_PITCH",
                            location=loc,
                            message=f"Tied note pitch mismatch: {prev_note.pitch_western} tied to {note.pitch_western}. Ties must connect identical pitches.",
                            detected_value=f"{prev_note.pitch_western} -> {note.pitch_western}",
                            suggested_correction="Use a slur instead of a tie if connecting different pitches."
                        ))

                # Validate Sustain Marks (Avagraha at start of measure without prior note)
                if n_idx == 1 and note.is_rest and note.pitch_sargam in ("ऽ", "-") and m_idx == 1:
                    errors.append(NotationValidationError(
                        severity="WARNING",
                        error_code="WARN_FLOATING_AVAGRAHA",
                        location=loc,
                        message="Score begins with an Avagraha sustain mark without a preceding sounding note.",
                        detected_value="ऽ",
                        suggested_correction="Replace floating sustain mark with an initial rest or sounding pitch."
                    ))

                prev_note = note

        error_count = sum(1 for e in errors if e.severity == "ERROR")
        warning_count = sum(1 for e in errors if e.severity == "WARNING")

        return {
            "is_valid": (error_count == 0),
            "total_errors": error_count,
            "total_warnings": warning_count,
            "issues": errors,
            "summary": (
                f"Score validation passed with 0 errors and {warning_count} warning(s)."
                if error_count == 0 else
                f"Score validation FAILED with {error_count} error(s) and {warning_count} warning(s)."
            )
        }
