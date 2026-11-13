"""Pure-Python Standard MIDI File (SMF Type 0 & 1) Multi-Track Generator for UAS v2.1.

Exports melodies with lyric meta-events, chord accompaniments, and basslines
to standard .mid files with zero external runtime dependencies using standard library struct.
"""

from typing import List, Dict, Any, Optional, Tuple
import struct
import os
from uas.music.theory import MusicTheory


class MIDIExporter:
    """Pure-Python Standard MIDI File generator (SMF Type 0 and Type 1 Multi-track)."""

    TICKS_PER_BEAT = 480  # Standard PPQ (Pulses Per Quarter note)

    @staticmethod
    def _encode_vlq(value: int) -> bytes:
        """Encode an integer as a MIDI Variable-Length Quantity (VLQ)."""
        if value < 0:
            value = 0
        buf = [value & 0x7F]
        value >>= 7
        while value > 0:
            buf.append((value & 0x7F) | 0x80)
            value >>= 7
        buf.reverse()
        return bytes(buf)

    @classmethod
    def _build_track_chunk(
        cls,
        events: List[Tuple[int, int, int, float]], # (pitch, velocity, start_tick, duration_ticks)
        track_name: str = "Track",
        channel: int = 0,
        bpm: Optional[int] = None,
        time_sig: Optional[Tuple[int, int]] = None,
        lyrics: Optional[List[Tuple[int, str]]] = None # (tick, lyric_word)
    ) -> bytes:
        """Construct raw binary MTrk payload for a single MIDI track."""
        track_data = bytearray()

        # 1. Track Name Meta Event
        name_bytes = track_name.encode('utf-8')
        track_data.extend(b'\x00\xFF\x03' + cls._encode_vlq(len(name_bytes)) + name_bytes)

        # 2. Optional Set Tempo (in microseconds per quarter note)
        if bpm is not None:
            us_per_quarter = int(60_000_000 / max(30, bpm))
            track_data.extend(b'\x00\xFF\x51\x03' + struct.pack('>I', us_per_quarter)[1:])

        # 3. Optional Time Signature
        if time_sig is not None:
            num, denom = time_sig
            denom_pow = 2 if denom == 4 else (3 if denom == 8 else 1)
            track_data.extend(b'\x00\xFF\x58\x04' + bytes([num, denom_pow, 24, 8]))

        # 4. Compile all events: Note On, Note Off, and Lyric Meta Events
        # Form of item: (abs_tick, priority, raw_payload)
        # Priority: Lyric Meta = 0, Note Off = 1, Note On = 2
        timeline = []

        if lyrics:
            for l_tick, l_text in lyrics:
                l_bytes = l_text.encode('utf-8')
                meta_chunk = b'\xFF\x05' + cls._encode_vlq(len(l_bytes)) + l_bytes
                timeline.append((int(l_tick), 0, meta_chunk))

        status_on = 0x90 | (channel & 0x0F)
        status_off = 0x80 | (channel & 0x0F)

        for pitch, vel, start_tick, dur_ticks in events:
            on_msg = bytes([status_on, int(pitch) & 0x7F, int(vel) & 0x7F])
            off_msg = bytes([status_off, int(pitch) & 0x7F, 0])
            timeline.append((int(start_tick), 2, on_msg))
            timeline.append((int(start_tick + dur_ticks), 1, off_msg))

        timeline.sort(key=lambda x: (x[0], x[1]))

        # Serialize timeline with delta times
        current_tick = 0
        for abs_tick, _, raw_bytes in timeline:
            delta = max(0, abs_tick - current_tick)
            current_tick = abs_tick
            track_data.extend(cls._encode_vlq(delta))
            track_data.extend(raw_bytes)

        # 5. End of Track Meta Event
        track_data.extend(b'\x00\xFF\x2F\x00')

        return struct.pack('>4sI', b'MTrk', len(track_data)) + bytes(track_data)

    @classmethod
    def create_midi_bytes(
        cls,
        events: List[Tuple[int, int, int, float]],
        bpm: int = 90,
        time_sig_num: int = 4,
        time_sig_denom: int = 4,
        track_name: str = "UAS Vocal Melody",
        lyrics: Optional[List[Tuple[int, str]]] = None
    ) -> bytes:
        """Create a single-track Standard MIDI File (SMF Format 0)."""
        header = struct.pack('>4sIHHH', b'MThd', 6, 0, 1, cls.TICKS_PER_BEAT)
        track_chunk = cls._build_track_chunk(
            events=events,
            track_name=track_name,
            channel=0,
            bpm=bpm,
            time_sig=(time_sig_num, time_sig_denom),
            lyrics=lyrics
        )
        return header + track_chunk

    @classmethod
    def create_multitrack_midi_bytes(
        cls,
        tracks: List[Dict[str, Any]],
        bpm: int = 90,
        time_sig_num: int = 4,
        time_sig_denom: int = 4
    ) -> bytes:
        """
        Assemble a multi-track Standard MIDI File (SMF Format 1).
        tracks: list of dicts with keys: 'name', 'events', 'channel', optional 'lyrics'.
        """
        num_tracks = len(tracks)
        header = struct.pack('>4sIHHH', b'MThd', 6, 1, num_tracks, cls.TICKS_PER_BEAT)

        chunks = bytearray()
        for idx, trk in enumerate(tracks):
            track_bpm = bpm if idx == 0 else None
            track_time_sig = (time_sig_num, time_sig_denom) if idx == 0 else None

            chunk = cls._build_track_chunk(
                events=trk.get("events", []),
                track_name=trk.get("name", f"Track {idx+1}"),
                channel=trk.get("channel", idx % 16),
                bpm=track_bpm,
                time_sig=track_time_sig,
                lyrics=trk.get("lyrics", None)
            )
            chunks.extend(chunk)

        return header + bytes(chunks)

    @classmethod
    def export_melody_to_file(
        cls,
        melody_notes: List[Tuple[str, float]],
        file_path: str,
        bpm: int = 90,
        lyrics: Optional[List[str]] = None
    ) -> str:
        """Export melody notes (and optional aligned lyrics) to .mid file."""
        events = []
        lyric_events = []
        current_beat = 0.0

        for idx, (note_str, beats) in enumerate(melody_notes):
            pitch = MusicTheory.note_to_midi(note_str)
            start_tick = int(current_beat * cls.TICKS_PER_BEAT)
            dur_ticks = int(beats * cls.TICKS_PER_BEAT)
            events.append((pitch, 90, start_tick, dur_ticks))

            if lyrics and idx < len(lyrics) and lyrics[idx]:
                lyric_events.append((start_tick, lyrics[idx]))

            current_beat += beats

        midi_bytes = cls.create_midi_bytes(
            events, bpm=bpm, track_name="UAS Guide Melody",
            lyrics=lyric_events if lyric_events else None
        )
        os.makedirs(os.path.dirname(os.path.abspath(file_path)), exist_ok=True)
        with open(file_path, "wb") as f:
            f.write(midi_bytes)

        return file_path

    @classmethod
    def export_chords_to_file(
        cls,
        chord_names: List[str],
        file_path: str,
        bpm: int = 90,
        beats_per_chord: float = 4.0
    ) -> str:
        """Export a chord progression to a multi-note block chord .mid file."""
        events = []
        current_beat = 0.0

        for chord in chord_names:
            root = chord[0]
            if len(chord) > 1 and chord[1] in ('#', 'b'):
                root = chord[:2]

            is_minor = 'm' in chord and 'maj' not in chord.lower()
            root_midi = MusicTheory.note_to_midi(f"{root}3")

            third_offset = 3 if is_minor else 4
            fifth_offset = 7

            chord_pitches = [root_midi, root_midi + third_offset, root_midi + fifth_offset]
            start_tick = int(current_beat * cls.TICKS_PER_BEAT)
            dur_ticks = int(beats_per_chord * cls.TICKS_PER_BEAT)

            for p in chord_pitches:
                events.append((p, 75, start_tick, dur_ticks))

            current_beat += beats_per_chord

        midi_bytes = cls.create_midi_bytes(events, bpm=bpm, track_name="UAS Chords")
        os.makedirs(os.path.dirname(os.path.abspath(file_path)), exist_ok=True)
        with open(file_path, "wb") as f:
            f.write(midi_bytes)

        return file_path

    @classmethod
    def export_full_arrangement(
        cls,
        melody: List[Tuple[str, float, Optional[str]]], # (pitch, beats, word)
        chords: List[str],
        file_path: str,
        bpm: int = 90,
        time_sig: Tuple[int, int] = (4, 4)
    ) -> str:
        """Export a 3-track SMF Type 1 file: Track 1 = Melody+Lyrics, Track 2 = Chords, Track 3 = Bass."""
        # 1. Melody Track
        mel_events = []
        lyr_events = []
        cur_beat = 0.0
        for pitch_str, beats, word in melody:
            p = MusicTheory.note_to_midi(pitch_str)
            s_tick = int(cur_beat * cls.TICKS_PER_BEAT)
            d_tick = int(beats * cls.TICKS_PER_BEAT)
            mel_events.append((p, 95, s_tick, d_tick))
            if word:
                lyr_events.append((s_tick, word))
            cur_beat += beats

        # 2. Chord Track
        chord_events = []
        cur_beat = 0.0
        beats_per_chord = float(time_sig[0])
        for chord in chords:
            root = chord[:2] if len(chord) > 1 and chord[1] in ('#', 'b') else chord[0]
            is_minor = 'm' in chord and 'maj' not in chord.lower()
            root_midi = MusicTheory.note_to_midi(f"{root}3")
            third = root_midi + (3 if is_minor else 4)
            fifth = root_midi + 7

            s_tick = int(cur_beat * cls.TICKS_PER_BEAT)
            d_tick = int(beats_per_chord * cls.TICKS_PER_BEAT)
            for cp in [root_midi, third, fifth]:
                chord_events.append((cp, 70, s_tick, d_tick))
            cur_beat += beats_per_chord

        # 3. Bass Track
        bass_events = []
        cur_beat = 0.0
        for chord in chords:
            root = chord[:2] if len(chord) > 1 and chord[1] in ('#', 'b') else chord[0]
            bass_midi = MusicTheory.note_to_midi(f"{root}2")
            s_tick = int(cur_beat * cls.TICKS_PER_BEAT)
            d_tick = int(beats_per_chord * cls.TICKS_PER_BEAT)
            bass_events.append((bass_midi, 85, s_tick, d_tick))
            cur_beat += beats_per_chord

        tracks_spec = [
            {"name": "Lead Vocal Melody", "events": mel_events, "channel": 0, "lyrics": lyr_events},
            {"name": "Acoustic Harmony Chords", "events": chord_events, "channel": 1},
            {"name": "Sub Bass Acoustic Root", "events": bass_events, "channel": 2},
        ]

        midi_bytes = cls.create_multitrack_midi_bytes(
            tracks=tracks_spec, bpm=bpm, time_sig_num=time_sig[0], time_sig_denom=time_sig[1]
        )
        os.makedirs(os.path.dirname(os.path.abspath(file_path)), exist_ok=True)
        with open(file_path, "wb") as f:
            f.write(midi_bytes)

        return file_path

    @classmethod
    def validate_midi_bytes(cls, midi_bytes: bytes) -> Dict[str, Any]:
        """
        Validate Standard MIDI File (SMF Type 0 or 1) binary structure.
        Parses header, PPQ, tracks, events, tempo, time signature, and lyric meta events.
        """
        if len(midi_bytes) < 14:
            return {"status": "FAIL", "message": "File too small to be a valid MIDI file (min 14 bytes)."}

        if midi_bytes[:4] != b'MThd':
            return {"status": "FAIL", "message": "Missing MThd header chunk."}

        header_len = struct.unpack('>I', midi_bytes[4:8])[0]
        if header_len != 6:
            return {"status": "FAIL", "message": f"Invalid MThd header length: {header_len} (expected 6)."}

        fmt, num_tracks, ppq = struct.unpack('>HHH', midi_bytes[8:14])

        tracks_found = 0
        notes_count = 0
        lyrics_count = 0
        bpm_detected = None
        time_sig_detected = None
        has_end_of_track = False

        pos = 14
        while pos + 8 <= len(midi_bytes):
            chunk_type = midi_bytes[pos:pos+4]
            chunk_len = struct.unpack('>I', midi_bytes[pos+4:pos+8])[0]
            pos += 8

            if chunk_type == b'MTrk':
                tracks_found += 1
                track_data = midi_bytes[pos:pos+chunk_len]
                t_pos = 0
                while t_pos < len(track_data):
                    # Read delta-time (VLQ)
                    delta = 0
                    while t_pos < len(track_data):
                        b = track_data[t_pos]
                        t_pos += 1
                        delta = (delta << 7) | (b & 0x7F)
                        if not (b & 0x80):
                            break

                    if t_pos >= len(track_data):
                        break

                    status = track_data[t_pos]
                    if status == 0xFF: # Meta event
                        t_pos += 1
                        if t_pos >= len(track_data):
                            break
                        meta_type = track_data[t_pos]
                        t_pos += 1
                        # read meta len (VLQ)
                        meta_len = 0
                        while t_pos < len(track_data):
                            b = track_data[t_pos]
                            t_pos += 1
                            meta_len = (meta_len << 7) | (b & 0x7F)
                            if not (b & 0x80):
                                break
                        meta_data = track_data[t_pos:t_pos+meta_len]
                        t_pos += meta_len

                        if meta_type == 0x2F:
                            has_end_of_track = True
                        elif meta_type == 0x51 and len(meta_data) == 3:
                            us_per_q = (meta_data[0] << 16) | (meta_data[1] << 8) | meta_data[2]
                            if us_per_q > 0:
                                bpm_detected = round(60_000_000 / us_per_q, 1)
                        elif meta_type == 0x58 and len(meta_data) >= 2:
                            num = meta_data[0]
                            denom = 2 ** meta_data[1]
                            time_sig_detected = f"{num}/{denom}"
                        elif meta_type == 0x05:
                            lyrics_count += 1

                    elif (status & 0xF0) in (0x80, 0x90):
                        if (status & 0xF0) == 0x90 and t_pos + 2 < len(track_data) and track_data[t_pos+2] > 0:
                            notes_count += 1
                        t_pos += 3
                    elif (status & 0xF0) in (0xA0, 0xB0, 0xE0):
                        t_pos += 3
                    elif (status & 0xF0) in (0xC0, 0xD0):
                        t_pos += 2
                    else:
                        t_pos += 1

            pos += chunk_len

        is_valid = tracks_found == num_tracks and has_end_of_track and ppq > 0
        status = "PASS" if is_valid else "FAIL"

        return {
            "status": status,
            "format": fmt,
            "tracks_count": tracks_found,
            "expected_tracks": num_tracks,
            "ppq": ppq,
            "tempo_bpm": bpm_detected,
            "time_signature": time_sig_detected,
            "total_notes": notes_count,
            "total_lyrics": lyrics_count,
            "has_end_of_track": has_end_of_track,
            "daw_compatibility_status": "MIDI STRUCTURE VALIDATED — EXTERNAL DAW IMPORT NOT VERIFIED",
            "message": f"SMF Format {fmt} verified ({tracks_found} tracks, {ppq} PPQ, {notes_count} note events, {lyrics_count} lyric meta events)."
        }

    @classmethod
    def validate_midi_file(cls, file_path: str) -> Dict[str, Any]:
        """Validate MIDI file on disk."""
        if not os.path.exists(file_path):
            return {"status": "FAIL", "message": f"MIDI file not found: {file_path}"}
        with open(file_path, "rb") as f:
            data = f.read()
        return cls.validate_midi_bytes(data)
