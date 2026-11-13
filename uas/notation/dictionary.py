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
