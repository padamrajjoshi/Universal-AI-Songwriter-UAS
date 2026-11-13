"""Hip-Hop Genres and Subgenre Profiles for Universal AI Songwriter.

Catalogs 12 distinct Hip-Hop and Rap styles with ideal BPM ranges,
syllable density pockets, bar structures, and rhythmic characteristics.
"""

from typing import Dict, Any, List
from dataclasses import dataclass


@dataclass
class RapGenreProfile:
    name: str
    display_name: str
    ideal_bpm_range: tuple[int, int]
    default_bpm: int
    ideal_syllables_per_bar: tuple[int, int]
    pocket_style: str
    drum_feel: str
    rhyme_density: str
    vocal_intensity: str
    description: str


RAP_GENRES: Dict[str, RapGenreProfile] = {
    "boom_bap": RapGenreProfile(
        name="boom_bap",
        display_name="Underground Boom Bap",
        ideal_bpm_range=(84, 96),
        default_bpm=90,
        ideal_syllables_per_bar=(12, 16),
        pocket_style="Laid-back 16th-note swing, slightly behind the beat",
        drum_feel="Acoustic heavy kick on 1 and 3-and; cracking snare on 2 and 4; swinging vinyl hats",
        rhyme_density="High multisyllabic and internal rhyme density",
        vocal_intensity="Grit, chest projection, unvarnished honesty",
        description="Classic 90s MPC 3000 swing, dusty vinyl samples, soul chops, street lyricism."
    ),
    "hardcore": RapGenreProfile(
        name="hardcore",
        display_name="Hardcore Hip-Hop",
        ideal_bpm_range=(88, 102),
        default_bpm=94,
        ideal_syllables_per_bar=(13, 17),
        pocket_style="Aggressive, forward-leaning, heavy downbeat stabs",
        drum_feel="Pounding 808s, distorted snares, industrial textures",
        rhyme_density="Aggressive end rhymes, punchline-heavy couplets",
        vocal_intensity="Maximum aggression, raw throat rasp, authoritative command",
        description="High-energy, visceral, confrontational street delivery with zero compromises."
    ),
    "conscious": RapGenreProfile(
        name="conscious",
        display_name="Conscious Rap",
        ideal_bpm_range=(82, 94),
        default_bpm=88,
        ideal_syllables_per_bar=(11, 15),
        pocket_style="Measured, conversational, deeply articulate cadence",
        drum_feel="Warm jazz brushes, upright bass, unhurried groove",
        rhyme_density="Complex metaphoric chains and philosophical wordplay",
        vocal_intensity="Reflective, resonant, authoritative yet calm",
        description="Socially aware, philosophical, intellectually deep, focusing on systemic struggle and spiritual resilience."
    ),
    "storytelling": RapGenreProfile(
        name="storytelling",
        display_name="Storytelling Rap",
        ideal_bpm_range=(80, 92),
        default_bpm=86,
        ideal_syllables_per_bar=(12, 16),
        pocket_style="Narrative arc cadence, pauses for dramatic reveals",
        drum_feel="Cinematic strings, melancholic piano chops, steady heartbeat kick",
        rhyme_density="Seamless narrative progression prioritizing clarity over rigid rhyme gimmicks",
        vocal_intensity="Intimate, immersive, dynamic shifts from whisper to outcry",
        description="Cinematic narrative tracks recounting real-life tragedies, heists, journeys, and personal transformations."
    ),
    "battle": RapGenreProfile(
        name="battle",
        display_name="Battle Rap",
        ideal_bpm_range=(90, 100),
        default_bpm=94,
        ideal_syllables_per_bar=(14, 18),
        pocket_style="Staccato punchline delivery, syncopated traps, sudden halts",
        drum_feel="Minimalist, hard kicks, high-frequency claps",
        rhyme_density="Extreme multisyllabics (3-4 syllable rhymes), schemes, schemes within schemes",
        vocal_intensity="Menacing, sarcastic, overwhelming technical superiority",
        description="Pure lyrical combat, ruthless dissection of opponents, schemes, double entendres, and lethal punchlines."
    ),
    "trap": RapGenreProfile(
        name="trap",
        display_name="Trap",
        ideal_bpm_range=(130, 150),  # Typically counted in double-time (65-75 BPM half-time)
        default_bpm=140,
        ideal_syllables_per_bar=(8, 14),
        pocket_style="Triplet flow (Migos/Future style), half-time bounce with rapid 32nd hi-hat rolls",
        drum_feel="Deep tuned 808 sub-bass slides, fast rolling hi-hats, sharp digital claps on beat 3",
        rhyme_density="Short, hypnotic cadences, repeating motifs, spaced out punchlines",
        vocal_intensity="Auto-tuned melody, detached coldness, or feverish swagger",
        description="Modern Southern trap bounce characterized by sliding 808s and triplet cadence bursts."
    ),
    "drill": RapGenreProfile(
        name="drill",
        display_name="Drill (UK/Brooklyn/Desi Drill)",
        ideal_bpm_range=(138, 146),
        default_bpm=142,
        ideal_syllables_per_bar=(10, 15),
        pocket_style="Syncopated sliding pocket, sudden stops, aggressive off-beat accents",
        drum_feel="Warped, sliding 808s with drastic pitch glides, syncopated snares on beat 3 and 4-and",
        rhyme_density="Biting, grim end rhymes and dark internal slants",
        vocal_intensity="Dark, ominous, whispered menace switching to barking aggression",
        description="Gritty, sliding 808-driven drill groove popularized in UK, Brooklyn, and adopted across modern Desi scenes."
    ),
    "melodic_rap": RapGenreProfile(
        name="melodic_rap",
        display_name="Melodic Rap",
        ideal_bpm_range=(85, 110),
        default_bpm=95,
        ideal_syllables_per_bar=(10, 14),
        pocket_style="Sing-song cadence, stretched vocal vowels, autotune or warm mix-voice layers",
        drum_feel="Smooth acoustic guitar or synth plucks with crisp modern drums",
        rhyme_density="Vowel-rich assonant rhymes emphasizing sustained melodic notes",
        vocal_intensity="Vulnerable, soulful, emotive, expressive",
        description="Fusion of hip-hop cadence with R&B melody and harmonic hooks."
    ),
    "desi_hiphop": RapGenreProfile(
        name="desi_hiphop",
        display_name="Desi Hip-Hop (DHH)",
        ideal_bpm_range=(88, 100),
        default_bpm=92,
        ideal_syllables_per_bar=(12, 17),
        pocket_style="Bilingual/Multilingual code-switching pocket, authentic cultural cadences",
        drum_feel="Hard boom-bap or trap drums layered with Dholak, Tabla, or chopped Sarangi/Flute",
        rhyme_density="Devanagari/Urdu poetic Tukbandi fused with Western multisyllabic rap mechanics",
        vocal_intensity="Fierce, grounded, proudly regional with unyielding street credibility",
        description="The defining movement of South Asian hip-hop blending authentic mother-tongue lyricism with world-class beatmaking."
    ),
    "experimental": RapGenreProfile(
        name="experimental",
        display_name="Experimental Hip-Hop",
        ideal_bpm_range=(75, 120),
        default_bpm=90,
        ideal_syllables_per_bar=(8, 20),
        pocket_style="Polyrhythmic, time signature shifts, abrupt tempo fluctuations",
        drum_feel="Distorted, glitchy, avant-garde textures, unconventional time signatures",
        rhyme_density="Freeform, abstract, non-traditional rhyme structures",
        vocal_intensity="Unpredictable, ranging from spoken word to screamed catharsis",
        description="Genre-bending, boundary-pushing production challenging standard song formats."
    ),
    "old_school": RapGenreProfile(
        name="old_school",
        display_name="Old School Hip-Hop",
        ideal_bpm_range=(95, 112),
        default_bpm=102,
        ideal_syllables_per_bar=(10, 14),
        pocket_style="Straight-ahead 8th-note funk pocket, clear downbeat emphasis",
        drum_feel="Breakbeat funk loops, heavy handclaps, live basslines",
        rhyme_density="Simple, punchy AABB couplets with clear party/message focus",
        vocal_intensity="Bouncy, energetic, clear projection, party-starting charisma",
        description="Late 70s to 80s foundational hip-hop honoring the breakbeat and clear mic presence."
    ),
    "commercial": RapGenreProfile(
        name="commercial",
        display_name="Modern Commercial Rap",
        ideal_bpm_range=(90, 125),
        default_bpm=100,
        ideal_syllables_per_bar=(10, 14),
        pocket_style="Extremely catchy, space-filled pocket with memorable repetitive hooks",
        drum_feel="Polished, radio-ready production, bright synths, massive sub drops",
        rhyme_density="Clean, memorable rhymes designed for viral audio and festival sing-alongs",
        vocal_intensity="Polished, dynamic, layered with pristine stereo doubles and hype ad-libs",
        description="Radio-friendly, club-ready, chart-topping arrangements emphasizing unforgettable hooks."
    )
}


def get_rap_genre_profile(genre_key: str) -> RapGenreProfile:
    """Retrieve rap profile with fallback to Boom Bap."""
    clean_key = genre_key.lower().replace(" ", "_").replace("-", "_")
    return RAP_GENRES.get(clean_key, RAP_GENRES["boom_bap"])
