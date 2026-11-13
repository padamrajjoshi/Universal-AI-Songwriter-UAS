"""Universal Lyric-to-Notation and Cross-Notation Converter for UAS v2.1.

Converts bidirectionally between:
- Lyrics and Sargam
- Sargam and Western Notation
- Western Notation and MIDI
- MIDI and Sargam
- Words and Note Events with pitch, duration, octave, rests, and ornament preservation.
"""

from typing import List, Dict, Any, Optional, Tuple
from uas.music.theory import MusicTheory
from uas.notation.models import (
    NotationNote, NotationMeasure, Octave, BreathMark, Ornament, VocalTechnique
)
from uas.notation.vocal.symbols import VocalSymbolParser


class NotationConverter:
    """Universal bidirectional converter across lyrical, Indian, Western, and MIDI representations."""

    # Pitch class semitones from C
    PITCH_CLASSES = ["C", "C#", "D", "D#", "E", "F", "F#", "G", "G#", "A", "A#", "B"]

    SWARA_SEMITONES = {
        "Sa": 0, "re": 1, "Re": 2, "ga": 3, "Ga": 4,
        "Ma": 5, "ma'": 6, "Pa": 7, "dha": 8, "Dha": 9,
        "ni": 10, "Ni": 11
    }

    SEMITONE_TO_SWARA = {
        0: "Sa", 1: "re", 2: "Re", 3: "ga", 4: "Ga",
        5: "Ma", 6: "ma'", 7: "Pa", 8: "dha", 9: "Dha",
        10: "ni", 11: "Ni"
    }

    @classmethod
    def sargam_to_western(
        cls,
        swara: str,
        root_key: str = "C",
        octave: Octave = Octave.MADHYA
    ) -> str:
        """Convert a Sargam swara and octave to an absolute Western pitch (e.g. 'Sa', 'C', MADHYA -> 'C4')."""
        if swara in ("-", "ऽ", "R", "rest"):
            return "R"

        root_norm = MusicTheory.normalize_pitch(root_key)
        root_idx = cls.PITCH_CLASSES.index(root_norm) if root_norm in cls.PITCH_CLASSES else 0

        raw = swara.strip()
        is_tivra = ("ma'" in raw or "m'" in raw or (("ma" in raw.lower() or raw.lower().startswith("m")) and "'" in raw))
        if is_tivra:
            clean_sw = "ma'"
        else:
            clean_sw = raw.replace("'", "").replace(".", "")
        semis = cls.SWARA_SEMITONES.get(clean_sw, 0)
        target_idx = (root_idx + semis) % 12
        pitch_name = cls.PITCH_CLASSES[target_idx]

        # Calculate octave number (Middle C = C4)
        octave_num = 4 + int(octave)
        if (root_idx + semis) >= 12:
            octave_num += 1

        return f"{pitch_name}{octave_num}"

    @classmethod
    def western_to_sargam(
        cls,
        pitch_western: str,
        root_key: str = "C"
    ) -> Tuple[str, Octave]:
        """Convert Western pitch (e.g. 'G#4') given root key (e.g. 'C') to (swara, octave)."""
        if pitch_western in ("R", "rest", "-"):
            return ("-", Octave.MADHYA)

        midi = MusicTheory.note_to_midi(pitch_western)
        return cls.midi_to_sargam(midi, root_key)

    @classmethod
    def midi_to_sargam(
        cls,
        midi_number: int,
        root_key: str = "C"
    ) -> Tuple[str, Octave]:
        """Convert a MIDI note number to (swara, octave) relative to root key."""
        root_norm = MusicTheory.normalize_pitch(root_key)
        root_idx = cls.PITCH_CLASSES.index(root_norm) if root_norm in cls.PITCH_CLASSES else 0
        root_c4_midi = 60 + root_idx

        diff = midi_number - root_c4_midi
        octave_offset = diff // 12
        semis_in_octave = diff % 12

        swara = cls.SEMITONE_TO_SWARA.get(semis_in_octave, "Sa")

        # Determine octave enum
        if octave_offset <= -2:
            oct_enum = Octave.ATI_MANDRA
        elif octave_offset == -1:
            oct_enum = Octave.MANDRA
        elif octave_offset == 0:
            oct_enum = Octave.MADHYA
        elif octave_offset == 1:
            oct_enum = Octave.TAAR
        else:
            oct_enum = Octave.ATI_TAAR

        return (swara, oct_enum)

    @classmethod
    def align_lyrics_and_notes(
        cls,
        lyric_line: str,
        sargam_tokens: List[str],
        root_key: str = "C",
        beat_duration: float = 1.0
    ) -> List[NotationNote]:
        """
        Align a line of lyrics with a sequence of Sargam notes, extracting vocal tags,
        breath markings, ornaments, and computing Western pitch + MIDI values.
        """
        parsed_vocal = VocalSymbolParser.parse_vocal_line(lyric_line)
        clean_words = parsed_vocal["clean_lyrics"].split()

        n = max(len(clean_words), len(sargam_tokens))
        notes: List[NotationNote] = []

        for i in range(n):
            w = clean_words[i] if i < len(clean_words) else None
            tok = sargam_tokens[i] if i < len(sargam_tokens) else "Sa"

            is_rest = tok in ("-", "ऽ", "R")
            octave = Octave.MADHYA
            clean_tok = tok
            if tok.endswith("'"):
                octave = Octave.TAAR
                clean_tok = tok.replace("'", "")
            elif tok.startswith("."):
                octave = Octave.MANDRA
                clean_tok = tok.replace(".", "")

            if is_rest:
                p_west = "R"
                midi_val = 0
            else:
                p_west = cls.sargam_to_western(clean_tok, root_key, octave)
                midi_val = MusicTheory.note_to_midi(p_west)

            # Assign breath marking if on last word or tagged
            breath = BreathMark.NONE
            if i == n - 1 and parsed_vocal["breaths"]:
                breath = parsed_vocal["breaths"][0]
            elif parsed_vocal["breaths"] and i == len(clean_words) - 1:
                breath = parsed_vocal["breaths"][0]

            note = NotationNote(
                pitch_western=p_west,
                pitch_sargam=clean_tok if not is_rest else "-",
                midi_number=midi_val,
                octave=octave,
                beats=beat_duration,
                is_rest=is_rest,
                lyric_word=w,
                vocal_techniques=parsed_vocal["techniques"],
                ornaments=parsed_vocal["ornaments"],
                breath=breath,
                custom_tags=parsed_vocal["custom_tags"]
            )
            notes.append(note)

        return notes

    @classmethod
    def notes_to_midi_events(
        cls,
        notes: List[NotationNote],
        ticks_per_beat: int = 480,
        default_velocity: int = 80
    ) -> List[Tuple[int, int, int, float]]:
        """
        Convert NotationNotes into a list of MIDI note tuples:
        (pitch, velocity, start_tick, duration_ticks).
        """
        events = []
        current_tick = 0

        for n in notes:
            dur_ticks = int(round(n.beats * ticks_per_beat))
            if not n.is_rest and n.midi_number > 0:
                vel = default_velocity
                if n.vocal_techniques and VocalTechnique.BELT in n.vocal_techniques:
                    vel = 110
                elif n.vocal_techniques and VocalTechnique.WHISPER in n.vocal_techniques:
                    vel = 45

                events.append((n.midi_number, vel, current_tick, dur_ticks))
            current_tick += dur_ticks

        return events

    @classmethod
    def midi_events_to_notes(
        cls,
        events: List[Tuple[int, int, int, float]],
        root_key: str = "C",
        ticks_per_beat: int = 480
    ) -> List[NotationNote]:
        """Convert MIDI events back into NotationNotes preserving pitch and duration."""
        notes = []
        for pitch, vel, start_tick, dur_ticks in events:
            beats = round(dur_ticks / ticks_per_beat, 2)
            p_west = MusicTheory.midi_to_note(pitch)
            swara, oct_enum = cls.midi_to_sargam(pitch, root_key)

            techs = []
            if vel >= 105:
                techs.append(VocalTechnique.BELT)
            elif vel <= 50:
                techs.append(VocalTechnique.WHISPER)

            notes.append(NotationNote(
                pitch_western=p_west,
                pitch_sargam=swara,
                midi_number=pitch,
                octave=oct_enum,
                beats=beats,
                is_rest=False,
                vocal_techniques=techs
            ))
        return notes
