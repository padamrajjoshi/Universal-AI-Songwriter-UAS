"""Vocal Ornamentation and Embellishment Engine for Universal AI Songwriter v2.0.

Provides technical execution guides for 17+ traditional and contemporary ornaments
across Indian Classical, Nepali Folk, Bollywood, and Western genres.
"""

from typing import List, Dict, Any, Optional


class OrnamentationEngine:
    """Catalog and advisor for vocal ornaments, microtonal inflections, and embellishments."""

    ORNAMENTS = {
        "vibrato": {
            "name": "Vibrato (कंपन)",
            "purpose": "Adds warmth, acoustic richness, and vocal freedom on held notes.",
            "genres": ["Pop", "Bollywood", "Sugam Sangeet", "Classical", "Rock"],
            "suitable_sections": ["Chorus ends", "Verse long notes", "Bridge climax"],
            "execution": "Natural pitch oscillation (5–6 Hz) originating from relaxed laryngeal coordination, not forced pulsating breath.",
            "duration": "Engages on the second half of held notes (straight tone blooming into vibrato).",
            "is_essential": True
        },
        "straight_tone": {
            "name": "Straight Tone",
            "purpose": "Creates intimate, vulnerable, modern indie or folk clarity.",
            "genres": ["Indie Folk", "Acoustic", "Modern Pop", "Bhajan"],
            "suitable_sections": ["Verse 1", "Intimate Outro"],
            "execution": "Sustain a steady, unwavering pitch without vibrato oscillation.",
            "duration": "1–3 beats.",
            "is_essential": False
        },
        "meend": {
            "name": "Meend (मींड / Continuous Microtonal Glide)",
            "purpose": "Seamless emotional connection between two distinct swaras without breaks.",
            "genres": ["Indian Classical", "Ghazal", "Sugam Sangeet", "Sufi", "Bollywood Sad"],
            "suitable_sections": ["Mukhada opening", "Antara melodic peaks", "Bridge"],
            "execution": "Glide continuously through all intermediate microtones (Shrutis) like a bowed Sarangi or slide guitar.",
            "duration": "0.5 to 2 beats.",
            "is_essential": True
        },
        "gamak": {
            "name": "Gamak (गमक / Heavy Oscillation)",
            "purpose": "Creates authoritative, dramatic, powerful classical and devotional emphasis.",
            "genres": ["Dhrupad", "Hindustani Classical", "Sufi", "Epic Cinematic"],
            "suitable_sections": ["Bridge climax", "Anthemic Chorus"],
            "execution": "Deep, powerful oscillation originating from diaphragmatic support and vocal tract resonance.",
            "duration": "1 to 2 beats.",
            "is_essential": False
        },
        "murki": {
            "name": "Murki (मुर्की / Rapid Circular Turn)",
            "purpose": "Dazzling decorative agility, signature South Asian vocal grace.",
            "genres": ["Thumri", "Ghazal", "Semi-Classical", "Bollywood Romantic"],
            "suitable_sections": ["Line endings", "Chorus hook resolution"],
            "execution": "A lightning-fast 3-to-4 note circular embellishment (e.g. Pa-Dha-Pa-Ma) sung crisply.",
            "duration": "Fraction of a beat (sixteenth note).",
            "is_essential": False
        },
        "khatka": {
            "name": "Khatka (खटका / Sharp Decorative Turn)",
            "purpose": "Emphasizes a target swara with a quick, crisp upper-neighbor touch.",
            "genres": ["Ghazal", "Bollywood", "Sugam Sangeet", "Qawwali"],
            "suitable_sections": ["Pre-Chorus pickup", "Mukhada line 2"],
            "execution": "Rapidly touch the note above and below before snapping cleanly to the target note.",
            "duration": "Eighth or sixteenth note.",
            "is_essential": False
        },
        "kan_swara": {
            "name": "Kan Swara (कण स्वर / Grace Note / Sparsh)",
            "purpose": "Subtle emotional touch that softens musical attacks.",
            "genres": ["All South Asian genres", "Classical", "Folk"],
            "suitable_sections": ["Every section"],
            "execution": "Gently touch a higher or lower swara for a millisecond before sounding the main note.",
            "duration": "Immediate transient (<100 ms).",
            "is_essential": True
        },
        "andolan": {
            "name": "Andolan (आन्दोलन / Slow Microtonal Swing)",
            "purpose": "Deep emotional yearning and melancholic introspection.",
            "genres": ["Ragas Darbari, Todi, Bhairav", "Ghazal"],
            "suitable_sections": ["Slow contemplative verses"],
            "execution": "Slow, deliberate swing around a specific komal note (e.g. Komal Ga in Darbari).",
            "duration": "1.5 to 3 beats.",
            "is_essential": False
        },
        "melisma": {
            "name": "Melisma (Vocal Run)",
            "purpose": "Soaring emotional expressiveness singing multiple notes on a single vowel.",
            "genres": ["R&B", "Soul", "Gospel", "Bollywood Ballad"],
            "suitable_sections": ["Chorus hook", "Bridge peak"],
            "execution": "Maintain vowel purity while articulating a rapid scalar descent or ascent.",
            "duration": "1 to 2 beats.",
            "is_essential": False
        },
        "vocal_bend": {
            "name": "Vocal Bend / Scoop",
            "purpose": "Bluesy, soulful emotional inflection.",
            "genres": ["Blues", "Rock", "Country", "R&B"],
            "suitable_sections": ["Verse line entries", "Chorus cadence"],
            "execution": "Start slightly flat (microtonally below) and scoop upward into the pitch center.",
            "duration": "Quarter beat.",
            "is_essential": False
        },
        "falsetto_flip": {
            "name": "Falsetto Transition / Yodel Flip",
            "purpose": "Sudden heartbreaking break into airy upper register.",
            "genres": ["Indie Pop", "Folk", "Country", "Acoustic Pop"],
            "suitable_sections": ["Chorus hook", "Outro"],
            "execution": "Deliberately allow the vocal folds to release full closure and flip into light falsetto.",
            "duration": "Half beat.",
            "is_essential": False
        },
        "riffs_and_runs": {
            "name": "Riffs & Runs",
            "purpose": "Virtuosic modern vocal ornamentation.",
            "genres": ["R&B", "Pop", "Soul"],
            "suitable_sections": ["Final Chorus", "Outro ad-libs"],
            "execution": "Rapid pentatonic cascades delivered with precise pitch accuracy and light breath pressure.",
            "duration": "1 to 2 bars.",
            "is_essential": False
        }
    }

    def recommend_ornaments_for_section(
        self,
        section_name: str,
        genre: str = "romantic"
    ) -> List[Dict[str, Any]]:
        """Recommend tasteful, genre-appropriate ornaments for a song section."""
        g = genre.lower()
        sec = section_name.lower()
        results = []

        if "ghazal" in g or "sufi" in g or "sugam" in g:
            results.append(self.ORNAMENTS["meend"])
            results.append(self.ORNAMENTS["kan_swara"])
            if "chorus" in sec or "bridge" in sec:
                results.append(self.ORNAMENTS["murki"])
        elif "r&b" in g or "soul" in g or "pop" in g:
            results.append(self.ORNAMENTS["vibrato"])
            if "chorus" in sec or "bridge" in sec:
                results.append(self.ORNAMENTS["melisma"])
                results.append(self.ORNAMENTS["falsetto_flip"])
        else: # Folk / Acoustic
            results.append(self.ORNAMENTS["straight_tone"])
            results.append(self.ORNAMENTS["kan_swara"])
            results.append(self.ORNAMENTS["vibrato"])

        return results
