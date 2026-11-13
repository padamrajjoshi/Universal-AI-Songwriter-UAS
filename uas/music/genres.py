"""Advanced Genre Intelligence and Recommendation Engine for Universal AI Songwriter v2.0.

Provides comprehensive catalogs for Nepali, Hindi, English, and Fusion genres,
along with intelligent analysis recommending genres based on lyrical vocabulary,
emotional theme, storytelling perspective, and vocal identity.
"""

from typing import List, Dict, Any, Optional, Tuple
from dataclasses import dataclass, field
import re
from uas.core.enums import LanguageMode


@dataclass
class GenreRecommendation:
    """Detailed recommendation outcome from the Genre Direction Engine."""
    primary_genre: str
    rationale: str
    top_five_genres: List[Dict[str, str]]
    recommended_fusion: Optional[str]
    incompatible_genres: List[Dict[str, str]]
    musical_character: str


class GenreIntelligenceEngine:
    """Analyzes lyrics and concepts to recommend culturally and emotionally authentic musical genres."""

    NEPALI_GENRES = [
        "Adhunik Nepali", "Sugam Sangeet", "Nepali Pop", "Modern Romantic",
        "Nepali Folk", "Lok Dohori", "Lok Pop", "Folk Fusion", "Nepali Rock",
        "Acoustic", "Indie", "Ghazal", "Bhajan", "Devotional", "Cinematic",
        "Classical", "Experimental"
    ]

    HINDI_GENRES = [
        "Bollywood Romantic", "Bollywood Sad", "Bollywood Dance", "Bollywood Classical",
        "Ghazal", "Sufi", "Hindustani Classical", "Semi-Classical", "Qawwali",
        "Indie Hindi", "Acoustic Hindi", "Contemporary Pop", "Folk", "Devotional",
        "Cinematic Ballad"
    ]

    ENGLISH_GENRES = [
        "Pop", "Pop Ballad", "Rock", "Soft Rock", "Alternative Rock", "Indie Pop",
        "Indie Folk", "R&B", "Soul", "Jazz", "Blues", "Country", "Acoustic",
        "Gospel", "EDM", "Hip-Hop", "Rap", "Cinematic", "Orchestral", "Ambient"
    ]

    FUSION_PRESETS = [
        ("Nepali Folk + Modern Pop", "Blends Madal and Bansuri flute with modern electronic 808s and synths."),
        ("Nepali Classical + Cinematic", "Orchestral strings with classical Sarangi and bansuri melodic arches."),
        ("Nepali Acoustic + Indie", "Fingerpicked acoustic guitars with mellow, melancholic vocal phrasing."),
        ("Hindi Bollywood + Sufi", "Passionate soaring vocals, harmonium, and dholak driven by modern bass."),
        ("Hindi Ghazal + Contemporary", "Traditional Sher/Matla structure backed by acoustic piano and subtle beats."),
        ("Western Pop + Indian Classical", "Commercial 4/4 pop groove intertwined with Sargam meends and sitar lines."),
        ("Acoustic + Orchestral", "Intimate guitar or piano expanding into sweeping cinematic string sections."),
        ("Folk + Electronic", "Traditional acoustic percussion overlaid with ambient electronic pads."),
        ("Rock + Cinematic", "Distorted guitars, driving drums, and massive symphonic horn and string hits.")
    ]

    # Keyword indicators for genre emotional identification
    GENRE_TRIGGERS = {
        "devotional": ["भगवान", "प्रार्थना", "भक्ति", "कृपा", "चरण", "दर्शन", "ईश्वर", "प्रभु", "god", "pray", "holy", "bless", "grace", "lord"],
        "sad_heartbreak": ["आँसु", "पीडा", "बिछोड", "एक्लो", "विरह", "दर्द", "जुदाई", "तन्हा", "अश्क", "शिकवा", "tears", "pain", "broken", "empty", "lonely", "shadow", "goodbye"],
        "folk": ["डाँडा", "देउराली", "चौतारी", "छहरा", "मादल", "गाउँ", "पहाड", "मेला", "खेत", "देहात", "मिट्टी", "river", "valley", "mountain", "country", "trail", "pine"],
        "ghazal_sufi": ["जुस्तजू", "ख़्वाब", "फ़लक", "सोज़", "साक़ी", "रूह", "महफ़िल", "इश्क़", "आरज़ू", "हसरत", "शब", "उल्फ़त"],
        "dance_pop": ["नाच", "झूम", "धड़क", "पार्टी", "रात भर", "rhythm", "dance", "beat", "party", "fire", "tonight", "club", "move", "lights"],
        "rock": ["आवाज", "क्रान्ति", "ज्वाला", "तूफ़ान", "आग", "roar", "thunder", "burn", "rebel", "chains", "fight", "shatter", "wild"],
    }

    def recommend_genres(
        self,
        lyrics_or_idea: str,
        language_mode: LanguageMode = LanguageMode.NEPALI,
        vocal_preference: str = "any"
    ) -> GenreRecommendation:
        """Analyze text and recommend 5 ranked genres, 1 primary, 1 fusion, and incompatible genres."""
        text = lyrics_or_idea.lower()

        scores = {}
        for cat, keywords in self.GENRE_TRIGGERS.items():
            matches = sum(1 for kw in keywords if kw.lower() in text)
            scores[cat] = matches

        # Determine dominant linguistic catalog
        is_nepali = "nepali" in language_mode.value
        is_hindi = "hindi" in language_mode.value
        is_english = language_mode == LanguageMode.ENGLISH

        ranked: List[Tuple[str, str]] = []

        if scores["devotional"] > 0:
            if is_nepali:
                ranked = [
                    ("Bhajan / Devotional", "Deep spiritual terms detected; suited for meditative harmonium and tabla."),
                    ("Sugam Sangeet", "Lyrical reverence fits melodic classical acoustic instrumentation."),
                    ("Classical", "Spiritual dedication resonates with traditional raga-based composition."),
                    ("Adhunik Nepali", "Contemporary devotional approach with modern studio arrangements."),
                    ("Acoustic", "Intimate contemplative prayer suitable for solo guitar or piano.")
                ]
            elif is_hindi:
                ranked = [
                    ("Devotional / Bhajan", "Spiritual devotion and sacred vocabulary."),
                    ("Sufi", "Deep mystic longing, harmonium, and expressive vocal release."),
                    ("Hindustani Classical", "Reverent theme suited for meditative classical ragas."),
                    ("Semi-Classical", "Melodic accessible devotional composition."),
                    ("Acoustic Hindi", "Gentle acoustic arrangement highlighting devotional lyrics.")
                ]
            else:
                ranked = [
                    ("Gospel", "Spiritual inspiration and uplifting praise."),
                    ("Acoustic", "Contemplative, heartfelt devotional reflection."),
                    ("Soul", "Deep emotional vocal delivery with spiritual undertones."),
                    ("Pop Ballad", "Accessible melodic song of hope and faith."),
                    ("Cinematic", "Epic, reverent orchestration.")
                ]
        elif scores["sad_heartbreak"] > 0:
            if is_nepali:
                ranked = [
                    ("Adhunik Nepali", "Poetic melancholic longing fits modern orchestral and sarangi arrangements."),
                    ("Sugam Sangeet", "Graceful literary heartbreak with delicate acoustic melodies."),
                    ("Modern Romantic", "Contemporary sorrow capturing intimate emotional loss."),
                    ("Acoustic", "Raw, stripped-down emotional vulnerability with minimal accompaniment."),
                    ("Ghazal", "Deep contemplative sorrow honoring classical couplet depth.")
                ]
            elif is_hindi:
                ranked = [
                    ("Bollywood Sad", "Cinematic heartbreak with lush strings and emotive solo vocal."),
                    ("Ghazal", "Philosophical sadness and romantic separation with rich Qafiya/Radeef."),
                    ("Sufi", "Agonized, soaring spiritual expression of longing and absence."),
                    ("Indie Hindi", "Subtle, intimate modern indie ballad format."),
                    ("Acoustic Hindi", "Unadorned piano and acoustic guitar framing raw vocal tears.")
                ]
            else:
                ranked = [
                    ("Pop Ballad", "Powerful emotive vocal with piano and swelling strings."),
                    ("Indie Folk", "Intimate acoustic storytelling with heartfelt vulnerability."),
                    ("R&B", "Soulful vocal runs expressing heartbreak and longing."),
                    ("Soul", "Deep resonant chest voice with raw emotional catharsis."),
                    ("Cinematic", "Sweeping orchestral melancholy suitable for film themes.")
                ]
        elif scores["folk"] > 0:
            if is_nepali:
                ranked = [
                    ("Nepali Folk", "Authentic village imagery, mountain trails, and natural landscapes."),
                    ("Lok Dohori", "Playful or traditional call-and-response folk structure."),
                    ("Lok Pop", "Modernized folk rhythm with contemporary pop bass and drums."),
                    ("Folk Fusion", "Traditional Madal and Bansuri blended with modern global elements."),
                    ("Acoustic", "Simple organic accompaniment preserving rural intimacy.")
                ]
            elif is_hindi:
                ranked = [
                    ("Folk", "Traditional earthen melodies with regional percussion like Dholak and flute."),
                    ("Indie Hindi", "Modern singer-songwriter style honoring regional idioms."),
                    ("Bollywood Classical", "Lush cinematic adaptation of folk melodies."),
                    ("Acoustic Hindi", "Warm, organic acoustic instrumentation."),
                    ("Sufi", "Rustic spiritual fervor celebrating nature and love.")
                ]
            else:
                ranked = [
                    ("Country", "Storytelling anchored in landscape, home, and heritage."),
                    ("Indie Folk", "Warm acoustic guitars, foot-stomping rhythm, and lyrical poetry."),
                    ("Acoustic", "Organic unplugged purity."),
                    ("Folk + Electronic", "Atmospheric blend of roots instruments and ambient textures."),
                    ("Pop Ballad", "Accessible melodic presentation of pastoral themes.")
                ]
        elif scores["ghazal_sufi"] > 0:
            if is_hindi or is_nepali:
                ranked = [
                    ("Ghazal", "Exquisite Urdu/Hindustani poetic diction matching classical Bah'r."),
                    ("Sufi", "Passionate, trance-inducing vocal delivery with harmonium and dholak."),
                    ("Semi-Classical", "Ornate vocal embellishments (Meend, Murki, Harkat)."),
                    ("Bollywood Romantic", "Cinematic adaptation of intense romantic yearning."),
                    ("Indie Hindi", "Contemporary minimalist interpretation of poetic Ghazals.")
                ]
            else:
                ranked = [
                    ("Soul", "Deep spiritual passion and emotive vocal runs."),
                    ("R&B", "Melismatic vocal ornamentations and intimate nocturnal mood."),
                    ("Cinematic", "Grand dramatic orchestration supporting poetic lines."),
                    ("Ambient", "Ethereal, meditative soundscapes."),
                    ("Pop Ballad", "Accessible melodic storytelling.")
                ]
        else:
            # Default romantic / contemporary pop
            if is_nepali:
                ranked = [
                    ("Nepali Pop", "Catchy modern melody with upbeat contemporary rhythm."),
                    ("Modern Romantic", "Smooth lyrical phrasing with warm melodic harmony."),
                    ("Sugam Sangeet", "Classic melodic balance between tradition and modern studio sound."),
                    ("Adhunik Nepali", "Sophisticated studio arrangement with expressive lead vocal."),
                    ("Acoustic", "Intimate singer-songwriter groove.")
                ]
            elif is_hindi:
                ranked = [
                    ("Bollywood Romantic", "Timeless melodic earworm with rich string orchestration."),
                    ("Indie Hindi", "Fresh urban contemporary sound with laid-back vocal delivery."),
                    ("Contemporary Pop", "Energetic 4/4 pop groove with bright hooks."),
                    ("Acoustic Hindi", "Unplugged guitar and piano intimacy."),
                    ("Cinematic Ballad", "Epic dynamic build from whisper to anthemic chorus.")
                ]
            else:
                ranked = [
                    ("Pop", "Punchy hooks, crisp rhythm, and universal melodic appeal."),
                    ("Indie Pop", "Quirky, textured arrangement with conversational vocals."),
                    ("R&B", "Smooth rhythmic groove with warm harmonic layers."),
                    ("Pop Ballad", "Dynamic vocal progression from tender verse to soaring chorus."),
                    ("Acoustic", "Organic, honest guitar-driven accompaniment.")
                ]

        primary = ranked[0][0]
        rationale = ranked[0][1]
        top_five = [{"genre": r[0], "why": r[1]} for r in ranked[:5]]

        # Fusion recommendation
        if "Folk" in primary:
            recommended_fusion = "Folk + Modern Pop (Madal & Bansuri fused with 808 sub-bass)"
        elif "Ghazal" in primary or "Sufi" in primary:
            recommended_fusion = "Ghazal + Contemporary (Traditional shayarana lyrics over soft acoustic piano & subtle beats)"
        elif "Rock" in primary:
            recommended_fusion = "Rock + Cinematic (Heavy electric guitars layered with symphonic orchestral brass)"
        else:
            recommended_fusion = "Acoustic + Orchestral (Intimate guitar blooming into cinematic strings at Chorus)"

        # Incompatible genres that would harm emotional character
        if scores["sad_heartbreak"] > 0 or scores["devotional"] > 0:
            incompatible = [
                {"genre": "EDM / Club Dance", "reason": "Aggressive synthetic drops and 128 BPM dance grooves trivialize deep grief or sacred devotion."},
                {"genre": "Aggressive Hard Rock / Heavy Metal", "reason": "Harsh distortion and screaming vocals overpower delicate poetic vulnerability."}
            ]
        elif scores["folk"] > 0:
            incompatible = [
                {"genre": "Futuristic Synthwave / Cyberpunk", "reason": "Cold mechanical synthesizers clash with organic mountain and village imagery."}
            ]
        else:
            incompatible = [
                {"genre": "Industrial Metal", "reason": "Abrasive mechanical distortion destroys romantic intimacy."}
            ]

        character = f"Lyrical tone fits best in a {primary} soundscape, combining melodic vocal warmth with organic dynamics."

        return GenreRecommendation(
            primary_genre=primary,
            rationale=rationale,
            top_five_genres=top_five,
            recommended_fusion=recommended_fusion,
            incompatible_genres=incompatible,
            musical_character=character
        )
