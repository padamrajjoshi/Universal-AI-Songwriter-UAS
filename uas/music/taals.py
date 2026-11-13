"""South Asian Taal and Traditional Rhythm Engine for Universal AI Songwriter v2.0.

Provides detailed rhythmic cycles (Taals), matra divisions, vibhags,
tali, khali, and theka bols for Indian Classical, Bollywood, and Nepali folk traditions.
"""

from typing import List, Dict, Any, Optional


class TaalEngine:
    """Manages Indian and Nepali traditional rhythmic systems (ताल पद्धति)."""

    PARADIGM_NOTICE = (
        "TRADITIONAL TALA FRAMEWORK: Indian and Nepali Talas are cyclical time structures (Avartan) "
        "defined by beats (Matras), structural sections (Vibhags), claps (Tali), waves (Khali), and "
        "mnemonic syllables (Bols). Western time signatures (4/4, 6/8, 7/8) are provided only as "
        "approximate rhythmic analogies for score engraving and DAW tempo grids, not as structural equivalents."
    )

    TAAL_CATALOG = {
        "keharwa": {
            "name": "Keharwa Taal (कहरवा ताल)",
            "matras": 8,
            "vibhags": 2,
            "division": "4 + 4",
            "tali": [1],
            "khali": [5],
            "theka": "धा गे ना ती | ना के धीं ना (Dha Ge Na Ti | Na Ke Dhin Na)",
            "western_equivalent": "4/4 Time (Common Time)",
            "genres": ["Folk", "Lok Dohori", "Bollywood Romantic", "Ghazal", "Sugam Sangeet", "Bhajan"],
            "feel": "Brisk, driving, versatile pulse found in the vast majority of South Asian popular music."
        },
        "dadra": {
            "name": "Dadra Taal (दादरा ताल)",
            "matras": 6,
            "vibhags": 2,
            "division": "3 + 3",
            "tali": [1],
            "khali": [4],
            "theka": "धा धी ना | धा ती ना (Dha Dhi Na | Dha Ti Na)",
            "western_equivalent": "6/8 Time (Compound Duple / Waltz swing)",
            "genres": ["Light Classical", "Ghazal", "Thumri", "Folk Jhyaure", "Romantic Ballad"],
            "feel": "Graceful, lilting, cyclical wave ideal for romantic longing and poetic lilt."
        },
        "teentaal": {
            "name": "Teentaal (तीनताल / त्रिताल)",
            "matras": 16,
            "vibhags": 4,
            "division": "4 + 4 + 4 + 4",
            "tali": [1, 5, 13],
            "khali": [9],
            "theka": "धा धिं धिं धा | धा धिं धिं धा | धा तिं तिं ता | ता धिं धिं धा",
            "western_equivalent": "4/4 Time (Four bars of 4/4)",
            "genres": ["Hindustani Classical", "Semi-Classical", "Bandish", "Kathak Dance"],
            "feel": "The sovereign king of classical Indian rhythms; perfectly balanced and symmetrical."
        },
        "rupak": {
            "name": "Rupak Taal (रूपक ताल)",
            "matras": 7,
            "vibhags": 3,
            "division": "3 + 2 + 2",
            "tali": [4, 6],
            "khali": [1],  # Unique: begins on Khali!
            "theka": "ती ती ना | धी ना | धी ना (Ti Ti Na | Dhi Na | Dhi Na)",
            "western_equivalent": "7/8 or 7/4 Time (Asymmetrical septuple meter)",
            "genres": ["Ghazal", "Devotional Bhajan", "Semi-Classical", "Introspective Film Ballad"],
            "feel": "Contemplative, mystical, unhurried; beginning on the open wave (Khali) creates unique suspended longing."
        },
        "jhaptaal": {
            "name": "Jhaptaal (झपताल)",
            "matras": 10,
            "vibhags": 4,
            "division": "2 + 3 + 2 + 3",
            "tali": [1, 3, 8],
            "khali": [6],
            "theka": "धी ना | धी धी ना | ती ना | धी धी ना (Dhi Na | Dhi Dhi Na | Ti Na | Dhi Dhi Na)",
            "western_equivalent": "5/4 Time (subdivided 2+3)",
            "genres": ["Classical Khayal", "Devotional Stuti", "Cinematic Drama"],
            "feel": "Stately, serious, deliberate; majestic progression."
        },
        "ektaal": {
            "name": "Ektaal (एकताल)",
            "matras": 12,
            "vibhags": 6,
            "division": "2 + 2 + 2 + 2 + 2 + 2",
            "tali": [1, 5, 9, 11],
            "khali": [3, 7],
            "theka": "धिन धिन | धागे तिरकिट | तूं ना | कत्ता | धागे तिरकिट | धीं ना",
            "western_equivalent": "12/8 or 6/4 Time",
            "genres": ["Classical Bada Khayal", "Vilambit", "Drut", "Tarana"],
            "feel": "Expansive classical canvas supporting profound vocal improvisation and long alaaps."
        },
        "nepali_khemta": {
            "name": "Nepali Khemta / Jhyaure Taal (खेम्टा / झ्याउरे ताल)",
            "matras": 6,
            "vibhags": 2,
            "division": "3 + 3",
            "tali": [1],
            "khali": [4],
            "theka": "ता धां ता | ति धां ता (Ta Dhang Ta | Ti Dhang Ta)",
            "western_equivalent": "6/8 Folk Swing",
            "genres": ["Nepali Lok Geet", "Asare Geet", "Jhyaure", "Tamang Selo variant"],
            "feel": "Rustic mountain dance pulse with characteristic syncopated Madal accents."
        },
        "maqsum": {
            "name": "Maqsum / Baladi (مقسوم - Egyptian / Arabic 4/4 Rhythm)",
            "matras": 8,
            "vibhags": 2,
            "division": "4 + 4",
            "tali": [1],
            "khali": [5],
            "theka": "दम तक - तक दम - तक (Dum Tak - Tak Dum - Tak)",
            "western_equivalent": "4/4 Middle Eastern Groove (Maqsum)",
            "genres": ["Egyptian", "Arabic", "Middle Eastern", "Maqam", "North African", "Sufi Arabic"],
            "feel": "Syncopated, hypnotic Arabic groove driven by Darbuka (Doumbek), Riq, and Daf percussion.",
            "instrumentation": ["Darbuka (Doumbek)", "Oud", "Qanun", "Ney flute", "Riq tambourine", "Violin section"]
        },
        "saidi": {
            "name": "Sa'idi (صعيدي - Upper Egyptian Folk Rhythm)",
            "matras": 8,
            "vibhags": 2,
            "division": "4 + 4",
            "tali": [1],
            "khali": [5],
            "theka": "दम तक - दम दम - तक (Dum Tak - Dum Dum - Tak)",
            "western_equivalent": "4/4 Upper Egyptian Folk Dance",
            "genres": ["Egyptian Folk", "Saidi", "Arabic Folk", "Mizmar Dance"],
            "feel": "Heavy earthy syncopated folk pulse with double-dum accents.",
            "instrumentation": ["Mizmar", "Bass Darbuka", "Oud", "Daf frame drum"]
        },
        "celtic_groove": {
            "name": "Celtic Reel & Jig Groove",
            "matras": 8,
            "vibhags": 2,
            "division": "4 + 4",
            "tali": [1],
            "khali": [5],
            "theka": "1 & 2 & 3 & 4 & (Bodhrán pulse)",
            "western_equivalent": "4/4 Reel / 6/8 Jig",
            "genres": ["Celtic", "Irish Folk", "Scottish Ballad"],
            "feel": "Driving modal folk bounce powered by Bodhrán and fingerpicked acoustic guitar.",
            "instrumentation": ["Uilleann pipes", "Tin whistle", "Bodhrán", "Fiddle", "Acoustic guitar"]
        },
        "flamenco_compas": {
            "name": "Flamenco Compás (Tangos / Rumba / Soleá)",
            "matras": 8,
            "vibhags": 2,
            "division": "4 + 4",
            "tali": [1],
            "khali": [5],
            "theka": "Palmas syncopation with cajón slap",
            "western_equivalent": "4/4 Flamenco Tangos / 12-beat Compás",
            "genres": ["Flamenco", "Spanish", "Andalusian"],
            "feel": "Fiery syncopated Andalusian pulse with rasgueado guitar and palmas claps.",
            "instrumentation": ["Flamenco nylon guitar", "Cajón", "Palmas", "Spanish bass"]
        },
        "bossa_nova_groove": {
            "name": "Bossa Nova Clave",
            "matras": 8,
            "vibhags": 2,
            "division": "4 + 4",
            "tali": [1],
            "khali": [5],
            "theka": "Syncopated Brazilian 2-bar clave",
            "western_equivalent": "4/4 Bossa Nova Swing",
            "genres": ["Bossa Nova", "Samba", "Brazilian Jazz", "Latin Jazz"],
            "feel": "Suave, understated syncopation with brush snare and nylon-string guitar comping.",
            "instrumentation": ["Nylon acoustic guitar", "Surdo", "Pandeiro", "Warm Rhodes piano", "Upright bass"]
        },
        "afrobeats_groove": {
            "name": "Afrobeats Log Drum Groove",
            "matras": 8,
            "vibhags": 2,
            "division": "4 + 4",
            "tali": [1],
            "khali": [5],
            "theka": "West African 3:2 clave syncopation",
            "western_equivalent": "4/4 Afrobeats / Amapiano",
            "genres": ["Afrobeats", "Afro-fusion", "Amapiano", "Highlife"],
            "feel": "Infectious syncopated bounce featuring heavy log-drum 808s and crisp shakers.",
            "instrumentation": ["Log drum / 808 bass", "Congas", "Shaker", "Muted electric guitar", "Brass stabs"]
        }
    }

    def get_taal_for_genre(self, genre: str, preferred_meter: str = "4/4") -> Dict[str, Any]:
        """Match genre and time signature to the most natural South Asian Taal or World Rhythm."""
        g = genre.lower()
        if "saidi" in g or "sa'idi" in g:
            return self.TAAL_CATALOG["saidi"]
        if "egypt" in g or "arab" in g or "maqam" in g or "middle_east" in g:
            return self.TAAL_CATALOG["maqsum"]
        if "celt" in g or "irish" in g or "scottish" in g:
            return self.TAAL_CATALOG["celtic_groove"]
        if "flamenc" in g or "spanish" in g:
            return self.TAAL_CATALOG["flamenco_compas"]
        if "bossa" in g or "samba" in g or "brazilian" in g:
            return self.TAAL_CATALOG["bossa_nova_groove"]
        if "afro" in g or "amapiano" in g:
            return self.TAAL_CATALOG["afrobeats_groove"]
        if "ghazal" in g:
            return self.TAAL_CATALOG["rupak"] if "7" in preferred_meter else self.TAAL_CATALOG["keharwa"]
        if "folk" in g or "lok" in g or "jhyaure" in g:
            return self.TAAL_CATALOG["nepali_khemta"] if "6" in preferred_meter else self.TAAL_CATALOG["keharwa"]
        if "classical" in g:
            return self.TAAL_CATALOG["teentaal"]
        if "6/8" in preferred_meter:
            return self.TAAL_CATALOG["dadra"]

        return self.TAAL_CATALOG["keharwa"]
