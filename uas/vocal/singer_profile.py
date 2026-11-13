"""Persistent Singer Voice Profile System for Universal AI Songwriter v2.1.

Stores individual physiological vocal ranges, comfortable tessituras, registers,
preferred keys, genre affinities, and performance limitations without gender-based assumptions.
"""

import json
import os
from dataclasses import dataclass, field, asdict
from datetime import datetime
from typing import List, Dict, Any, Optional
from uas.music.theory import MusicTheory


@dataclass
class SingerVoiceProfile:
    """Individual vocal profile for a specific singer."""
    singer_id: str
    name: str
    lowest_comfortable_pitch: str = "A2"       # e.g. "A2"
    highest_comfortable_pitch: str = "F4"      # e.g. "F4"
    absolute_tested_range: str = "G2 to A4"
    comfortable_tessitura: str = "C3 to D4"
    primary_register: str = "Chest Voice"
    secondary_register: Optional[str] = "Mixed Voice"
    voice_characteristics: str = "Warm, rich fundamental with gentle vibrato"
    preferred_keys: List[str] = field(default_factory=lambda: ["C Major", "G Major", "A Minor"])
    genre_preferences: List[str] = field(default_factory=lambda: ["Adhunik Nepali", "Sugam Sangeet", "Bollywood Romantic"])
    performance_limitations: List[str] = field(default_factory=lambda: [
        "Avoid sustained notes above highest tessitura for more than 2 bars",
        "Requires diaphragmatic breath reset before high climax phrases"
    ])
    vocal_notes: str = "Tracks best in morning sessions; prefers Large Diaphragm Condenser mic."
    created_at: str = field(default_factory=lambda: datetime.now().isoformat())
    updated_at: str = field(default_factory=lambda: datetime.now().isoformat())

    @property
    def lowest_midi(self) -> int:
        return MusicTheory.note_to_midi(self.lowest_comfortable_pitch)

    @property
    def highest_midi(self) -> int:
        return MusicTheory.note_to_midi(self.highest_comfortable_pitch)

    @property
    def total_semitones(self) -> int:
        return self.highest_midi - self.lowest_midi


class SingerProfileManager:
    """Manages persistent singer profiles on disk."""

    DEFAULT_DIR = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), "data", "singers")

    def __init__(self, storage_dir: Optional[str] = None):
        target_dir = storage_dir or self.DEFAULT_DIR
        try:
            os.makedirs(target_dir, exist_ok=True)
            self.storage_dir = target_dir
        except (PermissionError, OSError):
            self.storage_dir = "/tmp/uas_singers"
            os.makedirs(self.storage_dir, exist_ok=True)

        self._profiles: Dict[str, SingerVoiceProfile] = {}
        self._load_all_profiles()

    def _get_path(self, singer_id: str) -> str:
        clean_id = "".join(c for c in singer_id if c.isalnum() or c in ("_", "-")).lower()
        return os.path.join(self.storage_dir, f"{clean_id}.json")

    def _load_all_profiles(self) -> None:
        if not os.path.exists(self.storage_dir):
            return
        for fname in os.listdir(self.storage_dir):
            if fname.endswith(".json"):
                fpath = os.path.join(self.storage_dir, fname)
                try:
                    with open(fpath, "r", encoding="utf-8") as f:
                        data = json.load(f)
                        prof = SingerVoiceProfile(**data)
                        self._profiles[prof.singer_id] = prof
                except Exception:
                    pass

    def save_profile(self, profile: SingerVoiceProfile) -> str:
        """Persist a SingerVoiceProfile to disk."""
        profile.updated_at = datetime.now().isoformat()
        self._profiles[profile.singer_id] = profile
        fpath = self._get_path(profile.singer_id)
        with open(fpath, "w", encoding="utf-8") as f:
            json.dump(asdict(profile), f, indent=2, ensure_ascii=False)
        return fpath

    def get_profile(self, singer_id: str) -> Optional[SingerVoiceProfile]:
        """Retrieve a singer profile by ID."""
        clean_id = singer_id.lower().strip()
        if clean_id in self._profiles:
            return self._profiles[clean_id]

        # Check disk directly
        fpath = self._get_path(clean_id)
        if os.path.exists(fpath):
            with open(fpath, "r", encoding="utf-8") as f:
                data = json.load(f)
                prof = SingerVoiceProfile(**data)
                self._profiles[clean_id] = prof
                return prof
        return None

    def list_profiles(self) -> List[Dict[str, Any]]:
        """List all stored singer profiles."""
        return [
            {
                "singer_id": p.singer_id,
                "name": p.name,
                "comfortable_range": f"{p.lowest_comfortable_pitch} to {p.highest_comfortable_pitch}",
                "primary_register": p.primary_register,
                "preferred_keys": p.preferred_keys,
            }
            for p in self._profiles.values()
        ]

    def evaluate_song_for_singer(
        self,
        song_lowest_pitch: str,
        song_highest_pitch: str,
        singer_id: str
    ) -> Dict[str, Any]:
        """Check if a song's pitch range fits a registered singer's comfortable boundaries."""
        prof = self.get_profile(singer_id)
        if not prof:
            return {
                "error": f"Singer profile '{singer_id}' not found.",
                "fits_comfortably": False
            }

        s_low = MusicTheory.note_to_midi(song_lowest_pitch)
        s_high = MusicTheory.note_to_midi(song_highest_pitch)

        p_low = prof.lowest_midi
        p_high = prof.highest_midi

        fits = (s_low >= p_low) and (s_high <= p_high)
        transposition = 0
        if not fits:
            if s_high > p_high:
                transposition = p_high - s_high
            elif s_low < p_low:
                transposition = p_low - s_low

        t_low = MusicTheory.midi_to_note(s_low + transposition)
        t_high = MusicTheory.midi_to_note(s_high + transposition)

        return {
            "singer_name": prof.name,
            "singer_comfortable_range": f"{prof.lowest_comfortable_pitch} to {prof.highest_comfortable_pitch}",
            "song_range": f"{song_lowest_pitch} to {song_highest_pitch}",
            "fits_comfortably": fits,
            "recommended_transposition_semitones": transposition,
            "transposed_range": f"{t_low} to {t_high}",
            "limitations_alert": prof.performance_limitations if not fits else []
        }
