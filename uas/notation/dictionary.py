"""Unified Music Symbol Dictionary for Universal AI Songwriter v2.1.

Central registry documenting every musical, prosodic, and vocal symbol across
Bhatkhande, Paluskar, Modern Sargam, Western Staff, and Vocal Performance notation systems.
"""

from dataclasses import dataclass, field
from typing import List, Dict, Any, Optional, Tuple
from uas.notation.models import NotationSystem


@dataclass
class SymbolDefinition:
    """Detailed metadata and execution rules for a musical symbol."""
    symbol: str
    official_name: str
    language: str                                # e.g. "Devanagari", "Italian", "English", "Sanskrit"
    notation_system: NotationSystem              # BHATKHANDE, PALUSKAR, WESTERN, VOCAL, etc.
    musical_meaning: str
    rendering_rule: str
    parsing_rule: str
    duration_impact: str                         # Effect on time / beat length
    pitch_impact: str                            # Effect on pitch / semitones
    performance_impact: str                      # Vocal / instrumental articulation instruction
    compatibility: List[str]                     # Compatible notation profiles
    example: str
    validation_rules: List[str]                  # Structural / syntactic validation criteria
    context_dependency: Optional[str] = None     # Explains context when symbol is ambiguous


class UnifiedSymbolDictionary:
    """Central registry and query engine for musical symbols across traditions."""

    def __init__(self):
        self._symbols: List[SymbolDefinition] = []
        self._init_dictionary()

    def register(self, definition: SymbolDefinition) -> None:
        self._symbols.append(definition)

    def lookup(
        self,
        symbol: str,
        system: Optional[NotationSystem] = None
    ) -> List[SymbolDefinition]:
        """
        Find symbol definitions. If ambiguous across systems and no system is specified,
        returns all matching profiles to prevent silent misinterpretation.
        """
        clean_sym = symbol.strip()
        matches = [s for s in self._symbols if s.symbol == clean_sym]

        if system:
            matches = [s for s in matches if s.notation_system == system]

        return matches

    def disambiguate(
        self,
        symbol: str,
        context_system: NotationSystem
    ) -> Optional[SymbolDefinition]:
        """Resolve context-dependent symbols unambiguously."""
        results = self.lookup(symbol, context_system)
        return results[0] if results else None

    def list_by_system(self, system: NotationSystem) -> List[SymbolDefinition]:
        return [s for s in self._symbols if s.notation_system == system]

    def _init_dictionary(self):
        # ==========================================
        # 1. BHATKHANDE NOTATION SYMBOLS
        # ==========================================
        self.register(SymbolDefinition(
            symbol="_",
            official_name="Komal Swara Underline (कोमल स्वर रेखा)",
            language="Hindi / Sanskrit",
            notation_system=NotationSystem.BHATKHANDE,
            musical_meaning="Lowers the natural swara by one semitone (Minor 2nd, Minor 3rd, Minor 6th, Minor 7th).",
            rendering_rule="Render a continuous horizontal line directly beneath the swara (e.g. रे॒, ग॒, ध॒, नि॒ or <u>R</u>).",
            parsing_rule="Detect combining low line U+0332 or HTML underline or trailing underscore attached to R, G, D, N.",
            duration_impact="No impact on duration (inherits standard matra value).",
            pitch_impact="-1 semitone relative to Shuddha swara.",
            performance_impact="Sing with soft/flat intonation adhering to raga shruti nuance.",
            compatibility=["Bhatkhande", "Modern Sargam", "Roman Sargam"],
            example="रे॒ (Komal Re), ग॒ (Komal Ga)",
            validation_rules=["Only valid on Re, Ga, Dha, Ni. Invalid on Sa or Pa."]
        ))

        self.register(SymbolDefinition(
            symbol="'",
            official_name="Tivra Madhyam Stroke (तीव्र मध्यम रेखा)",
            language="Hindi / Sanskrit",
            notation_system=NotationSystem.BHATKHANDE,
            musical_meaning="Raises Shuddha Madhyam by one semitone to Augmented 4th / Tritone (F# in key of C).",
            rendering_rule="Render a vertical stroke directly above Madhyam (म॑ or M').",
            parsing_rule="Detect combining acute U+0301 or apostrophe after Ma / म.",
            duration_impact="No impact on duration.",
            pitch_impact="+1 semitone relative to Shuddha Ma (+6 semitones from Sa).",
            performance_impact="Bright, sharp, searching melodic focus; foundational for Raga Yaman.",
            compatibility=["Bhatkhande", "Modern Sargam", "Roman Sargam"],
            example="म॑ (Tivra Ma) / M'",
            validation_rules=["Only valid on Ma. Invalid on other swaras."]
        ))

        self.register(SymbolDefinition(
            symbol=".",
            official_name="Mandra Saptak Dot (मन्द्र सप्तक बिन्दु)",
            language="Hindi / Sanskrit",
            notation_system=NotationSystem.BHATKHANDE,
            musical_meaning="Indicates note belongs to the lower octave (Kharaj).",
            rendering_rule="Place a dot directly beneath the swara (e.g. प्̣ or .P).",
            parsing_rule="Detect dot below or leading dot prefix in Roman notation.",
            duration_impact="No impact on duration.",
            pitch_impact="-12 semitones (one octave lower).",
            performance_impact="Grounded chest resonance; serene foundation.",
            compatibility=["Bhatkhande", "Modern Sargam", "Roman Sargam"],
            example="प्̣ (Mandra Pa) / .P",
            validation_rules=["Valid on all 7 swaras."],
            context_dependency="Dot placed BENEATH swara indicates Mandra Saptak in Bhatkhande, but in Western music dot denotes staccato or duration prolongation."
        ))

        self.register(SymbolDefinition(
            symbol="˙",
            official_name="Taar Saptak Dot (तार सप्तक बिन्दु)",
            language="Hindi / Sanskrit",
            notation_system=NotationSystem.BHATKHANDE,
            musical_meaning="Indicates note belongs to the higher octave.",
            rendering_rule="Place a dot directly above the swara (e.g. सा॑ or S').",
            parsing_rule="Detect combining dot above U+0307 or trailing quote in Roman notation.",
            duration_impact="No impact on duration.",
            pitch_impact="+12 semitones (one octave higher).",
            performance_impact="Head voice / mix resonance; soaring climactic intensity.",
            compatibility=["Bhatkhande", "Modern Sargam", "Roman Sargam"],
            example="सा॑ (Taar Sa) / S'",
            validation_rules=["Valid on all 7 swaras."],
            context_dependency="Dot placed ABOVE swara indicates Taar Saptak in Bhatkhande; in Western notation dot above denotes staccato."
        ))

        self.register(SymbolDefinition(
            symbol="⌒",
            official_name="Meend Arch (मींड - वक्र रेखा)",
            language="Hindi / Sanskrit",
            notation_system=NotationSystem.BHATKHANDE,
            musical_meaning="Continuous microtonal pitch glide connecting two swaras without discrete steps.",
            rendering_rule="Render an overarching curved line over the connected swaras (e.g. ⌒(S P) or (S ~ P)).",
            parsing_rule="Parentheses enclosing swaras with tilde or unicode arch U+2312.",
            duration_impact="Total duration spans the sum of connected swaras.",
            pitch_impact="Continuous pitch glide between source and destination swaras.",
            performance_impact="Smooth unbroken vocal portamento with consistent diaphragmatic support.",
            compatibility=["Bhatkhande", "Modern Sargam", "Vocal Performance"],
            example="⌒(प ग) [Glide from Pa to Ga]",
            validation_rules=["Must enclose at least two distinct swaras."]
        ))

        self.register(SymbolDefinition(
            symbol="ऽ",
            official_name="Avagraha (अवग्रह - मात्रा विस्तार)",
            language="Sanskrit / Hindi / Nepali",
            notation_system=NotationSystem.BHATKHANDE,
            musical_meaning="Extends the sound of the preceding swara by one matra (beat) or marks sustained vowel.",
            rendering_rule="Render Devanagari Avagraha character U+093D ('ऽ') or dash ('-').",
            parsing_rule="Detect U+093D or em-dash directly following swara.",
            duration_impact="+1.0 matra per Avagraha symbol.",
            pitch_impact="Sustains the preceding swara pitch without re-articulation.",
            performance_impact="Maintain steady breath and vibrato without glottal re-attack.",
            compatibility=["Bhatkhande", "Modern Sargam", "Paluskar"],
            example="सा ऽ ऽ (Sa sustained for 3 beats)",
            validation_rules=["Cannot appear as the first symbol of a composition without a preceding note."]
        ))

        self.register(SymbolDefinition(
            symbol="X",
            official_name="Sam Marker (सम चिह्न)",
            language="Hindi / Sanskrit",
            notation_system=NotationSystem.BHATKHANDE,
            musical_meaning="The first, most accented beat of a rhythmic Taal cycle.",
            rendering_rule="Place 'X' or '+' beneath the first matra of the first vibhag.",
            parsing_rule="Look for 'X' in rhythmic notation grid at cycle start.",
            duration_impact="No impact on duration.",
            pitch_impact="None.",
            performance_impact="Strong melodic arrival; focal point of rhythmic resolution (Mukhada landing).",
            compatibility=["Bhatkhande", "Modern Sargam"],
            example="Beat 1 marked with 'X'",
            validation_rules=["Must occur on the 1st beat of a Taal cycle."]
        ))

        self.register(SymbolDefinition(
            symbol="0",
            official_name="Khali Marker (खाली चिह्न)",
            language="Hindi / Urdu",
            notation_system=NotationSystem.BHATKHANDE,
            musical_meaning="The unaccented wave of the hand (empty beat) dividing the Taal cycle.",
            rendering_rule="Place '0' directly beneath the first beat of an unaccented vibhag.",
            parsing_rule="Look for '0' in rhythmic grid below vibhag.",
            duration_impact="No impact on duration.",
            pitch_impact="None.",
            performance_impact="Relaxed dynamic feel; signals contrast to accented Tali beats.",
            compatibility=["Bhatkhande", "Modern Sargam"],
            example="Beat 5 in Keharwa (4+4) marked with '0'",
            validation_rules=["Cannot occur on Sam (Beat 1)."]
        ))

        self.register(SymbolDefinition(
            symbol="-",
            official_name="Dash Sustain / Beat Extension (मात्रा विस्तार रेखा)",
            language="Hindi / Nepali / Sanskrit",
            notation_system=NotationSystem.BHATKHANDE,
            musical_meaning="Extends the sound of the preceding swara or lyric syllable by one matra (beat), equivalent to Avagraha 'ऽ'.",
            rendering_rule="Render dash '-' or em-dash directly following swara or lyric syllable.",
            parsing_rule="Detect '-' following swara in rhythmic/melodic grid.",
            duration_impact="+1.0 matra per dash symbol.",
            pitch_impact="Sustains the preceding swara pitch without re-articulation.",
            performance_impact="Maintain uninterrupted phonation across beat boundary.",
            compatibility=["Bhatkhande", "Modern Sargam", "Roman Sargam", "Vocal Performance"],
            example="S - R - (Sa held 2 beats, Re held 2 beats)",
            validation_rules=["Cannot begin a score phrase without a preceding note."]
        ))

        self.register(SymbolDefinition(
            symbol="(कण)",
            official_name="Kan Swara / Grace Note (कण स्वर / स्पर्श स्वर)",
            language="Hindi / Sanskrit / Nepali",
            notation_system=NotationSystem.BHATKHANDE,
            musical_meaning="Grace note / acciaccatura touching an adjacent swara rapidly before sounding the main swara.",
            rendering_rule="Enclose grace swara in parentheses or superscript preceding/above the main note (e.g. (सा)रे or [KAN]).",
            parsing_rule="Detect swara in parentheses immediately preceding or above primary note.",
            duration_impact="Negligible; steals micro-fraction of downbeat (<0.1s).",
            pitch_impact="Fleeting touch of auxiliary pitch leading into target swara.",
            performance_impact="Subtle, graceful melodic touch essential to raga ornament and vocal expression.",
            compatibility=["Bhatkhande", "Modern Sargam", "Vocal Performance"],
            example="(प)ध (touching Pa before singing Dha) / (S)R",
            validation_rules=["Must precede or sit above a main swara."]
        ))

        self.register(SymbolDefinition(
            symbol="[MURKI]",
            official_name="Murki (मुर्की - द्रुत स्वर-गुच्छ)",
            language="Hindi / Sanskrit / Urdu",
            notation_system=NotationSystem.BHATKHANDE,
            musical_meaning="A swift, light, ornate cluster of 3 or 4 swaras executed rapidly around a target note.",
            rendering_rule="Render '[MURKI]' or swara cluster under curved tie e.g. ⌒(R S n S).",
            parsing_rule="Detect '[MURKI]' tag or rapid 3-4 note enclosed grouping.",
            duration_impact="Spans 0.5 to 1.0 matra total.",
            pitch_impact="Rapid circular ornament around base swara.",
            performance_impact="Delicate, agile semi-classical embellishment; hallmark of Thumri, Ghazal, and Sugam Sangeet.",
            compatibility=["Bhatkhande", "Modern Sargam", "Vocal Performance"],
            example="[MURKI] (नि॒ ध नि॒ सा)",
            validation_rules=["Requires agile vocal delivery; invalid on long held notes without melisma."]
        ))

        self.register(SymbolDefinition(
            symbol="[KHATKA]",
            official_name="Khatka / Gitkari (खटका / गिटकरी)",
            language="Hindi / Sanskrit",
            notation_system=NotationSystem.BHATKHANDE,
            musical_meaning="A sharp, dramatic turn or cluster of swaras with quick dynamic bite.",
            rendering_rule="Render '[KHATKA]' above target swara group.",
            parsing_rule="Detect '[KHATKA]' tag.",
            duration_impact="Spans 0.5 to 1.0 matra.",
            pitch_impact="Four-note turn (e.g. Dha-Ni-Dha-Pa).",
            performance_impact="Crisp dynamic inflection and rhythmic snap.",
            compatibility=["Bhatkhande", "Vocal Performance"],
            example="[KHATKA] (ध नि ध प)",
            validation_rules=["Must be attached to a melodic phrase."]
        ))

        self.register(SymbolDefinition(
            symbol="[GAMAK]",
            official_name="Gamak (गमक - कम्पित स्वर)",
            language="Sanskrit / Hindi",
            notation_system=NotationSystem.BHATKHANDE,
            musical_meaning="Heavy, powerful, resonant oscillation between two swaras originating from the chest/diaphragm.",
            rendering_rule="Render '[GAMAK]' or repeated wave glyph 'w' above swara.",
            parsing_rule="Detect '[GAMAK]' tag.",
            duration_impact="Spans 1 to 2 matras.",
            pitch_impact="Forceful oscillatory pitch movement between swara pair.",
            performance_impact="Deep diaphragmatic pulse; foundational to Dhrupad, Khayal, and intense rock/fusion climaxes.",
            compatibility=["Bhatkhande", "Modern Sargam", "Vocal Performance"],
            example="[GAMAK] सा~रे~सा",
            validation_rules=["Requires deep breath support; avoid throat tension."]
        ))

        self.register(SymbolDefinition(
            symbol="[ANDOLAN]",
            official_name="Andolan (आन्दोलन - मन्द दोलन)",
            language="Sanskrit / Hindi",
            notation_system=NotationSystem.BHATKHANDE,
            musical_meaning="Slow, gentle, wide oscillation on a specific microtonal shruti (e.g. Komal Ga in Darbari or Todi).",
            rendering_rule="Render '[ANDOLAN]' or tilde '~' over the held swara.",
            parsing_rule="Detect '[ANDOLAN]' tag.",
            duration_impact="Sustained over at least 2 matras.",
            pitch_impact="Gentle microtonal pitch drift (±15 to ±30 cents) without touching adjacent semitone.",
            performance_impact="Poignant, meditative, deep pathos (Karuna / Shringara rasa).",
            compatibility=["Bhatkhande", "Modern Sargam", "Vocal Performance"],
            example="ग॒~ [ANDOLAN] (oscillating Komal Ga)",
            validation_rules=["Valid on ragas featuring andolita swaras (Darbari, Todi, Kafi, Bhairav)."]
        ))

        self.register(SymbolDefinition(
            symbol="~",
            official_name="Tilde Glide / Wave (लहर मींड चिह्न)",
            language="Universal / Indian Classical",
            notation_system=NotationSystem.BHATKHANDE,
            musical_meaning="Denotes continuous vocal slide, Meend, or microtonal Andolan between notes or lyrics.",
            rendering_rule="Render '~' between connected notes or syllables e.g. Sa~Pa or माया~लु.",
            parsing_rule="Detect '~' connector in lyric or sargam string.",
            duration_impact="Shares time continuously between connected points.",
            pitch_impact="Continuous pitch trajectory.",
            performance_impact="Fluid legato without sudden step change.",
            compatibility=["Bhatkhande", "Modern Sargam", "Vocal Performance"],
            example="प~ग (Pa sliding to Ga)",
            validation_rules=["Must connect two defined swaras or syllables."]
        ))

        self.register(SymbolDefinition(
            symbol="2",
            official_name="Tali 2 Marker (दूसरी ताली चिह्न)",
            language="Hindi / Sanskrit",
            notation_system=NotationSystem.BHATKHANDE,
            musical_meaning="Second accented beat (Tali) of a rhythmic cycle (e.g. Beat 5 in TeenTaal, Beat 4 in Roopak).",
            rendering_rule="Place digit '2' directly beneath the first matra of the designated vibhag.",
            parsing_rule="Detect '2' in rhythmic grid below vibhag.",
            duration_impact="No impact on duration.",
            pitch_impact="None.",
            performance_impact="Rhythmic clap/accent.",
            compatibility=["Bhatkhande", "Modern Sargam"],
            example="Beat 5 in TeenTaal marked with '2'",
            validation_rules=["Cannot occur on Sam (Beat 1)."]
        ))

        self.register(SymbolDefinition(
            symbol="3",
            official_name="Tali 3 Marker (तीसरी ताली चिह्न)",
            language="Hindi / Sanskrit",
            notation_system=NotationSystem.BHATKHANDE,
            musical_meaning="Third accented beat (Tali) of a rhythmic cycle (e.g. Beat 13 in TeenTaal).",
            rendering_rule="Place digit '3' directly beneath the first matra of the designated vibhag.",
            parsing_rule="Detect '3' in rhythmic grid below vibhag.",
            duration_impact="No impact on duration.",
            pitch_impact="None.",
            performance_impact="Rhythmic clap/accent signaling final quadrant of cycle.",
            compatibility=["Bhatkhande", "Modern Sargam"],
            example="Beat 13 in TeenTaal marked with '3'",
            validation_rules=["Cannot occur on Sam or Khali."]
        ))

        # ==========================================
        # 2. PALUSKAR NOTATION SYMBOLS
        # ==========================================
        self.register(SymbolDefinition(
            symbol="\\",
            official_name="Paluskar Komal Swara Slant (पलुस्कर कोमल चिह्न)",
            language="Marathi / Sanskrit",
            notation_system=NotationSystem.PALUSKAR,
            musical_meaning="Komal swara in the Vishnu Digambar Paluskar notation system.",
            rendering_rule="Render a downward slanted stroke under or alongside the swara.",
            parsing_rule="Detect backslash or downward slant adjacent to swara in Paluskar profile.",
            duration_impact="None.",
            pitch_impact="-1 semitone.",
            performance_impact="Flat intonation.",
            compatibility=["Paluskar"],
            example="R\\ (Komal Re)",
            validation_rules=["Valid on Re, Ga, Dha, Ni only."]
        ))

        self.register(SymbolDefinition(
            symbol="/",
            official_name="Paluskar Tivra Ma Slant (पलुस्कर तीव्र मध्यम चिह्न)",
            language="Marathi / Sanskrit",
            notation_system=NotationSystem.PALUSKAR,
            musical_meaning="Tivra Madhyam in Paluskar system.",
            rendering_rule="Render an upward slanted stroke or inverted V above Ma.",
            parsing_rule="Detect forward slash or circumflex on Ma in Paluskar profile.",
            duration_impact="None.",
            pitch_impact="+1 semitone (Tritone).",
            performance_impact="Sharpened intonation.",
            compatibility=["Paluskar"],
            example="M/ (Tivra Ma)",
            validation_rules=["Valid on Ma only."]
        ))

        self.register(SymbolDefinition(
            symbol="1",
            official_name="Paluskar Sam (१ सम)",
            language="Marathi / Sanskrit",
            notation_system=NotationSystem.PALUSKAR,
            musical_meaning="In Paluskar notation, Sam is denoted by digit '1' rather than 'X'.",
            rendering_rule="Render digit '1' beneath the first beat.",
            parsing_rule="Look for '1' at the start of Taal cycle in Paluskar profile.",
            duration_impact="None.",
            pitch_impact="None.",
            performance_impact="Rhythmic anchor of cycle.",
            compatibility=["Paluskar"],
            example="Beat 1 marked with '1'",
            validation_rules=["Must occur on beat 1."],
            context_dependency="In Paluskar notation '1' represents Sam, whereas in Bhatkhande '1' is not used (X is used for Sam)."
        ))

        self.register(SymbolDefinition(
            symbol="+",
            official_name="Paluskar Quarter-Matra (पाव मात्रा चिह्न)",
            language="Marathi / Sanskrit",
            notation_system=NotationSystem.PALUSKAR,
            musical_meaning="Indicates a note lasting 1/4 of a matra (Sixteenth note).",
            rendering_rule="Render small '+' symbol under the swara.",
            parsing_rule="Detect '+' under swara in Paluskar mode.",
            duration_impact="Sets note duration to 0.25 beat.",
            pitch_impact="None.",
            performance_impact="Fast, agile delivery.",
            compatibility=["Paluskar"],
            example="S+ (Quarter matra Sa)",
            validation_rules=["Valid on any swara in Paluskar system."],
            context_dependency="In Paluskar '+' is a 1/4 matra duration sign; in some Western charts '+' is augmented/half-diminished."
        ))

        # ==========================================
        # 3. WESTERN NOTATION SYMBOLS
        # ==========================================
        self.register(SymbolDefinition(
            symbol="𝄞",
            official_name="Treble Clef (G-Clef)",
            language="Italian / Universal",
            notation_system=NotationSystem.WESTERN,
            musical_meaning="Fixes G4 on the second line of the 5-line staff; standard for female and high male voices.",
            rendering_rule="Render G-clef glyph U+1D11E at measure start.",
            parsing_rule="Detect 'clef: treble' or '𝄞'.",
            duration_impact="None.",
            pitch_impact="Defines absolute pitch coordinates for staff lines.",
            performance_impact="Determines comfortable vocal tessitura visualization.",
            compatibility=["Western", "MusicXML"],
            example="𝄞 at start of staff",
            validation_rules=["Must appear at the beginning of each staff system."]
        ))

        self.register(SymbolDefinition(
            symbol="𝄢",
            official_name="Bass Clef (F-Clef)",
            language="Italian / Universal",
            notation_system=NotationSystem.WESTERN,
            musical_meaning="Fixes F3 on the fourth line of the staff; standard for bass and baritone singers.",
            rendering_rule="Render F-clef glyph U+1D122.",
            parsing_rule="Detect 'clef: bass' or '𝄢'.",
            duration_impact="None.",
            pitch_impact="Shifts staff lines two octaves lower relative to treble.",
            performance_impact="Bass voice tessitura.",
            compatibility=["Western", "MusicXML"],
            example="𝄢 at start of staff",
            validation_rules=["Must appear at start of bass staff."]
        ))

        self.register(SymbolDefinition(
            symbol="#",
            official_name="Sharp Accidental (Diesis)",
            language="Universal",
            notation_system=NotationSystem.WESTERN,
            musical_meaning="Raises the pitch by one chromatic semitone.",
            rendering_rule="Place sharp symbol '♯' (U+266F) immediately preceding the notehead.",
            parsing_rule="Detect '#' or '♯' attached to note name.",
            duration_impact="None.",
            pitch_impact="+1 semitone.",
            performance_impact="Intonated cleanly on pitch without scooping.",
            compatibility=["Western", "Modern Sargam", "MusicXML"],
            example="C#4, F#3",
            validation_rules=["Valid on all Western pitch classes A-G."]
        ))

        self.register(SymbolDefinition(
            symbol="b",
            official_name="Flat Accidental (Bemolle)",
            language="Universal",
            notation_system=NotationSystem.WESTERN,
            musical_meaning="Lowers the pitch by one chromatic semitone.",
            rendering_rule="Place flat symbol '♭' (U+266D) immediately preceding the notehead.",
            parsing_rule="Detect 'b' or '♭' attached to note name.",
            duration_impact="None.",
            pitch_impact="-1 semitone.",
            performance_impact="Intonated accurately without flatting pitch.",
            compatibility=["Western", "MusicXML"],
            example="Bb4, Eb3",
            validation_rules=["Valid on all Western pitch classes A-G."]
        ))

        self.register(SymbolDefinition(
            symbol=".",
            official_name="Staccato (Staccato Dot)",
            language="Italian / Universal",
            notation_system=NotationSystem.WESTERN,
            musical_meaning="Shortens the sounding duration of the note to approximately 50%, with silence for the remainder.",
            rendering_rule="Place a dot directly above or below the notehead opposite the stem.",
            parsing_rule="Detect '.' suffix or staccato attribute.",
            duration_impact="Sounding duration reduced to 50%; total metric space unchanged.",
            pitch_impact="None.",
            performance_impact="Crisp, light, detached articulation with abdominal bounce.",
            compatibility=["Western", "MusicXML"],
            example="C4. (Staccato Quarter note)",
            validation_rules=["Valid on notes; invalid on rests."],
            context_dependency="In Western notation dot adjacent to notehead prolongs by 50% (dotted note), while dot above/below indicates staccato."
        ))

        self.register(SymbolDefinition(
            symbol=">",
            official_name="Accent (Marcato / Sforzando)",
            language="Universal",
            notation_system=NotationSystem.WESTERN,
            musical_meaning="Emphasizes the note with dynamic prominence and strong initial attack.",
            rendering_rule="Render horizontal wedge '>' above or below the notehead.",
            parsing_rule="Detect '>' articulation mark.",
            duration_impact="None.",
            pitch_impact="None.",
            performance_impact="Sudden dynamic emphasis with strong diaphragmatic support.",
            compatibility=["Western", "MusicXML"],
            example="> over downbeat note",
            validation_rules=["Valid on notes only."]
        ))

        self.register(SymbolDefinition(
            symbol="-",
            official_name="Tenuto / Stress Mark (दीर्घ-स्पर्श चिह्न)",
            language="Italian / Universal",
            notation_system=NotationSystem.WESTERN,
            musical_meaning="Holds the note for its full duration without detachment, often with a slight dynamic weight or stress.",
            rendering_rule="Render horizontal line '-' directly above or below the notehead.",
            parsing_rule="Detect tenuto articulation '-' on notehead.",
            duration_impact="Ensures full 100% sound duration without premature release.",
            pitch_impact="None.",
            performance_impact="Full resonant tone sustained right up to the next beat.",
            compatibility=["Western", "MusicXML"],
            example="C4- (Tenuto note)",
            validation_rules=["Valid on notes only."],
            context_dependency="In Western notation '-' is Tenuto; in Bhatkhande '-' represents 1-matra continuation."
        ))

        self.register(SymbolDefinition(
            symbol="𝄐",
            official_name="Fermata / Pause (विराम / ठहराव चिह्न)",
            language="Italian / Universal",
            notation_system=NotationSystem.WESTERN,
            musical_meaning="Prolongs a note or rest beyond its nominal written value, at performer's discretion.",
            rendering_rule="Render fermata glyph U+1D110 ('𝄐') above the staff/notehead.",
            parsing_rule="Detect 'fermata' attribute or '𝄐'.",
            duration_impact="Indefinite hold; typically 1.5x to 2x written duration.",
            pitch_impact="None.",
            performance_impact="Allows time to stand still before final cadence or dramatic modulation.",
            compatibility=["Western", "MusicXML", "Vocal Performance"],
            example="G4𝄐 (Held final cadential note)",
            validation_rules=["Valid on notes, chords, and rests."]
        ))

        self.register(SymbolDefinition(
            symbol="♮",
            official_name="Natural Accidental (Bequadro / शुद्ध स्वर चिह्न)",
            language="Universal",
            notation_system=NotationSystem.WESTERN,
            musical_meaning="Cancels a preceding sharp (#) or flat (b) accidental, returning the pitch to its natural diatonic pitch class.",
            rendering_rule="Place natural glyph '♮' (U+266E) immediately preceding the notehead.",
            parsing_rule="Detect '♮' or 'natural' accidental attribute.",
            duration_impact="None.",
            pitch_impact="Restores natural diatonic pitch.",
            performance_impact="Clean true diatonic intonation.",
            compatibility=["Western", "MusicXML"],
            example="F♮4",
            validation_rules=["Valid on note pitches A-G."]
        ))

        # ==========================================
        # 4. MODERN VOCAL SYMBOLS
        # ==========================================
        self.register(SymbolDefinition(
            symbol="[BREATH]",
            official_name="Vocal Breath Mark (श्वास चिह्न)",
            language="English / Multilingual",
            notation_system=NotationSystem.VOCAL_PERFORMANCE,
            musical_meaning="Designated point for diaphragmatic air replenishment.",
            rendering_rule="Render '[BREATH]' or comma '’' above the lyrical staff.",
            parsing_rule="Detect '[BREATH]' or standard apostrophe breath mark.",
            duration_impact="Typically steals a 16th or 8th note duration from preceding note end.",
            pitch_impact="None (silent inhalation).",
            performance_impact="360-degree intercostal and abdominal expansion without clavicular tension.",
            compatibility=["Vocal Performance", "Bhatkhande", "Western", "MusicXML"],
            example="तिम्रो माया [BREATH] ब्युँझायो",
            validation_rules=["Should appear at natural phrase boundaries."]
        ))

        self.register(SymbolDefinition(
            symbol="[BELT]",
            official_name="Vocal Belt Technique",
            language="English",
            notation_system=NotationSystem.VOCAL_PERFORMANCE,
            musical_meaning="High-energy mixed chest resonance past the passaggio.",
            rendering_rule="Render '[BELT]' in bold above the climax vocal phrase.",
            parsing_rule="Detect '[BELT]' tag.",
            duration_impact="None.",
            pitch_impact="Typically applied to notes in upper third of singer's range.",
            performance_impact="Requires acoustic twang (epilaryngeal narrowing) and firm cord adduction. Avoid throat strain.",
            compatibility=["Vocal Performance", "MusicXML"],
            example="[BELT] उज्यालो बनौँ हामी दुई!",
            validation_rules=["Verify singer profile comfortable range before suggesting belt on high pitches."]
        ))

        self.register(SymbolDefinition(
            symbol="[MEEND]",
            official_name="Vocal Meend Slide",
            language="Nepali / Hindi",
            notation_system=NotationSystem.VOCAL_PERFORMANCE,
            musical_meaning="Continuous microtonal vocal slide between two emotional words.",
            rendering_rule="Render '[MEEND]' or '~' between syllables.",
            parsing_rule="Detect '[MEEND]' tag or '~' connecting words.",
            duration_impact="Shares time between connecting syllables.",
            pitch_impact="Continuous pitch trajectory.",
            performance_impact="Profound emotional separation (Viraha) and vocal legato.",
            compatibility=["Vocal Performance", "Bhatkhande"],
            example="तिम्रो [MEEND] माया",
            validation_rules=["Must connect two distinct pitch targets."]
        ))

        self.register(SymbolDefinition(
            symbol="[VIB]",
            official_name="Vibrato Marker",
            language="Universal",
            notation_system=NotationSystem.VOCAL_PERFORMANCE,
            musical_meaning="Periodic natural pitch oscillation (5–7 Hz) on a sustained vowel.",
            rendering_rule="Render '[VIB]' or '~vib~' over the sustained vowel.",
            parsing_rule="Detect '[VIB]' tag.",
            duration_impact="Requires held duration of at least 1.5 beats.",
            pitch_impact="±20 to ±40 cents pitch oscillation around target center.",
            performance_impact="Relaxed laryngeal suspension and free airflow.",
            compatibility=["Vocal Performance", "Western"],
            example="life— [VIB]",
            validation_rules=["Must be attached to a sustained vowel."]
        ))

        self.register(SymbolDefinition(
            symbol="[WHISPER]",
            official_name="Sotto Voce / Whisper",
            language="English",
            notation_system=NotationSystem.VOCAL_PERFORMANCE,
            musical_meaning="Quiet, intimate unvoiced or lightly voiced phonation.",
            rendering_rule="Render '[WHISPER]' above quiet verse intro.",
            parsing_rule="Detect '[WHISPER]' tag.",
            duration_impact="None.",
            pitch_impact="Unpitched or soft pitch fundamental.",
            performance_impact="High airflow, minimal cord closure, late-night microphone intimacy.",
            compatibility=["Vocal Performance"],
            example="[WHISPER] don't say a word",
            validation_rules=["Cannot co-occur with [BELT] or [FF]."]
        ))

        self.register(SymbolDefinition(
            symbol="[CHEST]",
            official_name="Chest Voice / Chest Resonance (उरस् स्वर / मन्द्र वक्ष ध्वनि)",
            language="English / Multilingual",
            notation_system=NotationSystem.VOCAL_PERFORMANCE,
            musical_meaning="Thick vocal fold vibration producing rich, warm, grounded lower and conversational register.",
            rendering_rule="Render '[CHEST]' above the vocal phrase.",
            parsing_rule="Detect '[CHEST]' tag.",
            duration_impact="None.",
            pitch_impact="Typically lower half of vocal tessitura (M1 phonation).",
            performance_impact="Full body resonance, grounded warmth, stable larynx.",
            compatibility=["Vocal Performance", "MusicXML"],
            example="[CHEST] सडकको कथा मेरो",
            validation_rules=["Best suited for conversational or grounded verses."]
        ))

        self.register(SymbolDefinition(
            symbol="[MIX]",
            official_name="Mixed Voice / Pharyngeal Blend (मिश्रित स्वर / मध्य संयोजन)",
            language="English / Multilingual",
            notation_system=NotationSystem.VOCAL_PERFORMANCE,
            musical_meaning="Balanced blend of thyroarytenoid and cricothyroid tension navigating the vocal break (passaggio).",
            rendering_rule="Render '[MIX]' above melodic transition phrases.",
            parsing_rule="Detect '[MIX]' tag.",
            duration_impact="None.",
            pitch_impact="Middle to upper-middle register across the primo and secondo passaggio.",
            performance_impact="Seamless, agile vocal tone bridging low chest and high head resonance without strain.",
            compatibility=["Vocal Performance", "MusicXML"],
            example="[MIX] माया~लु नशालु नजर",
            validation_rules=["Ensure smooth airflow and pharyngeal space."]
        ))

        self.register(SymbolDefinition(
            symbol="[HEAD]",
            official_name="Head Voice (मूर्ध्न स्वर / शिर ध्वनि)",
            language="English / Multilingual",
            notation_system=NotationSystem.VOCAL_PERFORMANCE,
            musical_meaning="Thin vocal fold vibration creating ringing, resonant high tones with cranial resonance.",
            rendering_rule="Render '[HEAD]' above high melodic passages.",
            parsing_rule="Detect '[HEAD]' tag.",
            duration_impact="None.",
            pitch_impact="Upper vocal register with firm vocal cord closure.",
            performance_impact="Pure, bell-like, soaring acoustic projection.",
            compatibility=["Vocal Performance", "MusicXML"],
            example="[HEAD] (ध नि॒ सां) उडिरह्यो मन",
            validation_rules=["Requires tall soft palate and elevated breath flow."]
        ))

        self.register(SymbolDefinition(
            symbol="[FALSETTO]",
            official_name="Falsetto (छाया स्वर / काकली)",
            language="Italian / Universal",
            notation_system=NotationSystem.VOCAL_PERFORMANCE,
            musical_meaning="Airy, breathy, flute-like vocal production in the upper register with incomplete glottal closure.",
            rendering_rule="Render '[FALSETTO]' above intimate high lines.",
            parsing_rule="Detect '[FALSETTO]' tag.",
            duration_impact="None.",
            pitch_impact="Upper register above speech chest range.",
            performance_impact="Delicate, vulnerable, ethereal texture.",
            compatibility=["Vocal Performance"],
            example="[FALSETTO] हरायो कि ऽ",
            validation_rules=["Avoid excessive air blast; sustain with gentle support."]
        ))

        self.register(SymbolDefinition(
            symbol="[साँस]",
            official_name="Devanagari Vocal Breath Mark (श्वास विराम चिह्न)",
            language="Nepali / Hindi / Sanskrit",
            notation_system=NotationSystem.VOCAL_PERFORMANCE,
            musical_meaning="Designated point for diaphragmatic inhalation in Nepali and Hindi vocal compositions, equivalent to [BREATH].",
            rendering_rule="Render '[साँस]' inline between phrases or after sustained cadence.",
            parsing_rule="Detect '[साँस]' tag in Devanagari lyrics.",
            duration_impact="Takes 0.5 to 1 beat rest or quick catch-breath from preceding note release.",
            pitch_impact="Silent diaphragmatic replenishment.",
            performance_impact="Natural respiratory expansion matching poetic sense and rhythmic groove.",
            compatibility=["Vocal Performance", "Bhatkhande", "Modern Sargam"],
            example="माया~लु ऽ - [साँस] नशालु नजरले",
            validation_rules=["Place at natural lyrical and prosodic caesuras."]
        ))

        self.register(SymbolDefinition(
            symbol="[QUICK BREATH]",
            official_name="Quick Catch-Breath (क्षिप्र श्वास)",
            language="English / Multilingual",
            notation_system=NotationSystem.VOCAL_PERFORMANCE,
            musical_meaning="A rapid, silent micro-inhalation taken during a 16th-note subdivision without losing rhythm tempo.",
            rendering_rule="Render '[QUICK BREATH]' or comma '’' above score.",
            parsing_rule="Detect '[QUICK BREATH]' tag.",
            duration_impact="Consumes < 0.25 beat.",
            pitch_impact="None.",
            performance_impact="Fast release of lower abdominal muscles for instantaneous passive inhalation.",
            compatibility=["Vocal Performance", "MusicXML"],
            example="धड्कन छिटो [QUICK BREATH] चल्यो",
            validation_rules=["Do not interrupt mid-word syllables."]
        ))

        self.register(SymbolDefinition(
            symbol="[LONG BREATH]",
            official_name="Long Reset Breath (दीर्घ श्वास)",
            language="English / Multilingual",
            notation_system=NotationSystem.VOCAL_PERFORMANCE,
            musical_meaning="Full 1-to-2 beat diaphragmatic replenishment between major song sections.",
            rendering_rule="Render '[LONG BREATH]' in section transition bars.",
            parsing_rule="Detect '[LONG BREATH]' tag.",
            duration_impact="Spans 1 to 2 beats of rest.",
            pitch_impact="None.",
            performance_impact="Complete physical reset and posture alignment.",
            compatibility=["Vocal Performance"],
            example="[LONG BREATH] (Preparing for Antara climax)",
            validation_rules=["Ensure sufficient metric space in arrangement."]
        ))

        self.register(SymbolDefinition(
            symbol="[BREATH BEFORE CLIMAX]",
            official_name="Power Climax Breath (शिखर पूर्व श्वास)",
            language="English / Multilingual",
            notation_system=NotationSystem.VOCAL_PERFORMANCE,
            musical_meaning="Deep 360-degree intercostal and low pelvic inhalation immediately preceding high-energy belt or high note.",
            rendering_rule="Render '[BREATH BEFORE CLIMAX]' directly preceding climax bar.",
            parsing_rule="Detect '[BREATH BEFORE CLIMAX]' tag.",
            duration_impact="0.5 to 1 beat.",
            pitch_impact="None.",
            performance_impact="Pre-tunes vocal tract acoustics and maximizes breath reserve for sustained belt.",
            compatibility=["Vocal Performance"],
            example="[BREATH BEFORE CLIMAX] [BELT] शिखरसम्म!",
            validation_rules=["Must precede vocal peak or belted phrase."]
        ))

        self.register(SymbolDefinition(
            symbol="[PAUSE]",
            official_name="Dramatic Silence / Caesura (विश्राम / विराम)",
            language="Universal",
            notation_system=NotationSystem.VOCAL_PERFORMANCE,
            musical_meaning="A deliberate stop or silence across vocal and rhythm tracks for dramatic tension.",
            rendering_rule="Render '[PAUSE]' or double slash '//' in score.",
            parsing_rule="Detect '[PAUSE]' tag.",
            duration_impact="0.5 to 2 beats silence.",
            pitch_impact="None.",
            performance_impact="Complete silence highlighting lyrical gravity.",
            compatibility=["Vocal Performance", "Western"],
            example="तिमी नै हौ... [PAUSE] मेरो संसार",
            validation_rules=["Valid between musical phrases."]
        ))

        self.register(SymbolDefinition(
            symbol="[SCOOP]",
            official_name="Vocal Scoop (आरोही उत्थान)",
            language="Universal",
            notation_system=NotationSystem.VOCAL_PERFORMANCE,
            musical_meaning="Attacking a pitch slightly below and sliding swiftly upward into the true note center.",
            rendering_rule="Render '[SCOOP]' or upward slash '/' before syllable.",
            parsing_rule="Detect '[SCOOP]' tag or '/' prefix.",
            duration_impact="Takes initial 10-15% of note duration.",
            pitch_impact="Starts 1–2 semitones below target note.",
            performance_impact="Soulful, R&B or semi-classical touch.",
            compatibility=["Vocal Performance", "MusicXML"],
            example="/नजरले\\ (Scooping up into नजरले)",
            validation_rules=["Use tastefully; avoid overusing on classical ragas."]
        ))

        self.register(SymbolDefinition(
            symbol="[FALL]",
            official_name="Vocal Fall-off (अवरोही पतन)",
            language="Universal",
            notation_system=NotationSystem.VOCAL_PERFORMANCE,
            musical_meaning="Dropping off pitch downward at the end of a note with relaxed breath release.",
            rendering_rule="Render '[FALL]' or downward slash '\\' after syllable.",
            parsing_rule="Detect '[FALL]' tag or '\\' suffix.",
            duration_impact="Affects release phase of note.",
            pitch_impact="Downward pitch slide off target.",
            performance_impact="Casual, expressive release common in modern pop and jazz.",
            compatibility=["Vocal Performance", "MusicXML"],
            example="छोडेर जान्न\\",
            validation_rules=["Apply at phrase endings only."]
        ))

        self.register(SymbolDefinition(
            symbol="[MELISMA]",
            official_name="Melisma / Rapid Vocal Run (तान / आलाप गुच्छ)",
            language="Greek / Universal",
            notation_system=NotationSystem.VOCAL_PERFORMANCE,
            musical_meaning="Singing a fluid sequence of multiple pitches on a single vowel syllable.",
            rendering_rule="Render '[MELISMA]' above phrase with extended vowel dash.",
            parsing_rule="Detect '[MELISMA]' tag.",
            duration_impact="Spans 1 to 4 beats.",
            pitch_impact="Multi-note scalar or arpeggiated melodic line.",
            performance_impact="High vocal agility and precise pitch definition.",
            compatibility=["Vocal Performance", "Modern Sargam"],
            example="[MELISMA] आ— (सा रे ग रे सा)",
            validation_rules=["Target vowel must remain consistent."]
        ))

        self.register(SymbolDefinition(
            symbol="[RIFF]",
            official_name="Vocal Riff / Run (द्रुत अलङ्कार / रिफ)",
            language="English",
            notation_system=NotationSystem.VOCAL_PERFORMANCE,
            musical_meaning="A fast, intricate vocal flourish or pentatonic run characteristic of modern R&B and pop.",
            rendering_rule="Render '[RIFF]' over designated syllable.",
            parsing_rule="Detect '[RIFF]' tag.",
            duration_impact="Rapid 16th or 32nd note runs.",
            pitch_impact="Pentatonic or blues scale run.",
            performance_impact="Crisp staccato glottal agility.",
            compatibility=["Vocal Performance"],
            example="[RIFF] yeah—",
            validation_rules=["Appropriate in R&B, pop, and fusion genres."]
        ))

        self.register(SymbolDefinition(
            symbol="[AD-LIB]",
            official_name="Vocal Ad-Libitum (स्वेच्छा आलाप / एड-लिब)",
            language="Latin / Universal",
            notation_system=NotationSystem.VOCAL_PERFORMANCE,
            musical_meaning="Improvised vocal counter-melodies, backing hums, or passionate cries layered over the main chorus.",
            rendering_rule="Render '[AD-LIB]' above background vocal track.",
            parsing_rule="Detect '[AD-LIB]' tag.",
            duration_impact="Free rhythmic duration.",
            pitch_impact="Harmonically compatible with current chord progression.",
            performance_impact="Spontaneous emotional expression elevating song energy.",
            compatibility=["Vocal Performance", "MusicXML"],
            example="[AD-LIB] (ओह माया... yeah yeah)",
            validation_rules=["Must harmonize with current chord progression."]
        ))
