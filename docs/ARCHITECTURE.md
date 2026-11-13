# Universal AI Songwriter (UAS) v2.2 — Architecture & System Design

```
+------------------------------------------------------------------------------------------------------------------+
|                                    UNIVERSAL AI SONGWRITER (UAS) v2.2                                            |
|                       Professional Language, Prosody, Rap & Vocal Intelligence Architecture                      |
+------------------------------------------------------------------------------------------------------------------+
                                                        │
                   ┌────────────────────────────────────┴────────────────────────────────────┐
                   ▼                                                                         ▼
         [ CLI / Interactive Terminal ]                                         [ AI Agent Skill / MCP Server ]
            (uas/cli/main.py)                                                   (.agents/skills/ & uas/plugins/)
                   │                                                                         │
                   └────────────────────────────────────┬────────────────────────────────────┘
                                                        ▼
                                           ┌─────────────────────────┐
                                           │   SongwritingEngine     │
                                           │  (uas/core/engine.py)   │
                                           └────────────┬────────────┘
                                                        │
   ┌───────────────────────┬────────────────────────────┼────────────────────────────┬─────────────────────────────┐
   ▼                       ▼                            ▼                            ▼                             ▼
┌──────────────────┐    ┌──────────────────┐         ┌──────────────────┐         ┌──────────────────┐          ┌──────────────────┐
│ Linguistic Core  │    │ Prosody & Rap    │         │ Music & Theory   │         │ Vocal Intel & Pro│          │ Notation & QC    │
├──────────────────┤    ├──────────────────┤         ├──────────────────┤         ├──────────────────┤          ├──────────────────┤
│ • NepaliModule   │    │ • AdvancedProsody│         │ • GenreEngine    │         │ • 6 VocalPersonas│          │ • SymbolDictionary
│ • HindiModule    │    │ • Schwa Deletion │         │ • Theory/MIDI    │         │ • SingabilityEng │          │ • Bhatkhande/Pal │
│ • EnglishModule  │    │ • RapFlowAnalyzer│         │ • Scales & Ragas │         │ • SingerProfiles │          │ • MusicXML 3.1   │
│ • GrammarValidator│   │ • 12 Rap Genres  │         │ • Chords (Roman) │         │ • VocalSafety    │          │ • 11-Category QC │
│ • RatioValidator │    │ • MultiRhymeEng  │         │ • Tempo & Taals  │         │ • DiaphragmBreath│          │ • MeaningPreserve│
│ • RomanTranslit  │    │ • WordSuggester  │         │ • Melodic Contour│         │ • Range & Fatigue│          │ • ScoreOrchestra │
└──────────────────┘    └──────────────────┘         └──────────────────┘         └──────────────────┘          └──────────────────┘
                                                               │                            │                   └──────────────────┘
                                                               └──────────────┬─────────────┴──────────────────────────────│
                                                                              ▼                                            ▼
                                                 ┌────────────────────────────────────────────────────────┐
                                                 ▼                                                        ▼
                               ┌───────────────────────────────────┐                    ┌───────────────────────────────────┐
                               │ Audio, MIDI & Synthesis Engine    │                    │ Music Production & Score Suite    │
                               ├───────────────────────────────────┤                    ├───────────────────────────────────┤
                               │ • SMF Format 1 Multi-Track MIDI   │                    │ • 8 Complete Score Sheet Formats  │
                               │ • Pure-Python 16-bit PCM WAV Synth│                    │ • 30-Point Music Direction Report │
                               │ • Lyric Meta-Events (0x05)        │                    │ • 11-Category Quality Control     │
                               │ • Honest Audio Boundary Protocol  │                    │ • Multi-Persona Production Prompts│
                               └───────────────────────────────────┘                    └───────────────────────────────────┘
```

---

## 1. Modular Subsystems

### 1.1 Core Engine (`uas/core/`)
- `enums.py`: Strictly typed enumerations for `LanguageMode`, `Genre`, `SongSectionType`, `VocalArrangementType`, `CreativeMode`, `ImprovementType`, `NotationSystem`, `Octave`, `DurationType`, `DynamicMarking`, `Articulation`, `Ornament`, `VocalTechnique`.
- `models.py`: Zero-dependency Python dataclasses (`Song`, `SongSection`, `LyricLine`, `MukhadaVariation`, `ProductionExport`, `QualityBreakdown`).
- `engine.py`: Central facade coordinating linguistic engines, composition engines, vocal coaching, notation rendering, score orchestration, melody preview, and export pipelines.

### 1.2 Linguistic Modules (`uas/languages/`)
- `base.py`: Defines the `BaseLanguageModule` abstract interface ensuring uniform contracts across all languages.
- `nepali.py`: True Devanagari syllabification (Akshara segmentation), traditional Chhanda Matra calculation (Laghu=1, Guru=2, conjunct lengthening), Tukbandi (Antya Anupras) rhyming, and Hindi-intrusion detection.
- `hindi.py`: Bollywood, Ghazal, and Sufi prosody, Qafiya and Radeef extraction, and Hindustani/Urdu poetic dictionaries.
- `english.py`: Rule-based English phonetics handling silent 'e', suffix reductions, vowel nuclei, and slant/assonant rhymes.
- `bilingual.py`: Multilingual orchestration supporting Nepali+English, Hindi+English, Nepali+Hindi, and Trilingual.

### 1.3 Music Theory & Composition (`uas/music/`, `uas/composition/`)
- `uas/music/genres.py`: 50+ catalogued genres across Nepali, Hindi, English, and Fusions; top 5 genre ranking and clash warnings.
- `uas/music/theory.py`: Western notes, MIDI conversions, fundamental frequencies in Hz, and Sargam-to-Western mapping.
- `uas/music/scales.py`: Western scales, Indian Classical Ragas (Yaman, Bhairav, Bhairavi, Kafi, Bilawal, Khamaj, Shivaranjani, Darbari Kanada), Nepali folk modes (Tamang Selo, Jhyaure, Gandharva), and singer vocal-range-based key selection.
- `uas/music/chords.py`: Roman numeral analysis, suspended/extended chords, borrowed minor `iv`, and section progressions.
- `uas/music/tempo.py` & `uas/music/taals.py`: BPM-to-millisecond conversion, Keharwa, Dadra, Teentaal, Rupak, Jhaptaal, Ektaal, and Khemta.
- `uas/composition/note_duration.py`: Subdivisions, beats, and exact duration calculations.
- `uas/composition/word_stretching.py`: Vowel elongation formatting (e.g. `मा— या`) preventing consonant distortion.
- `uas/composition/melody_mapping.py`: Word-level score table (Direction, Beats, Seconds, Performance, Ornaments).

### 1.4 Notation & Score Intelligence (`uas/notation/`)
- `models.py`: Comprehensive data structures for notes, measures, clefs, accidentals, dynamics, articulations, and score trees.
- `dictionary.py`: `UnifiedSymbolDictionary` with 50+ registered symbols, disambiguation logic (distinguishing dot `.`, accent `>`, tie `~`), and context-aware resolution.
- `indian/`:
  - `bhatkhande.py`: `BhatkhandeEngine` parsing and rendering Shuddha, Komal (`॒`), Tivra Ma (`म॑`), Mandra (`.P`), Taar (`S'`), Avagraha (`ऽ`), Sam (`X`), Khali (`0`), Vibhags, and aligned lyrics.
  - `paluskar.py`: `PaluskarEngine` parsing and rendering Komal (`\`), Tivra (`/`), fractional duration (`+`, `⌒`, `o`, `-`), and Sam (`1`).
  - `modern.py`: `ModernSargamEngine` for contemporary Devanagari and Roman Sargam.
  - `taal_grid.py`: `TaalGridEngine` generating multi-row rhythmic cycle matrices.
- `western/`:
  - `elements.py`: Clefs, accidentals, key signatures (15 circle of fifths), and duration models.
  - `staff.py`: 5-line textual ASCII staff visualizer and ABC notation generator.
  - `musicxml.py`: Valid W3C MusicXML 3.1 `score-partwise` generator.
- `vocal/`:
  - `symbols.py`: `VocalSymbolParser` extracting bracketed vocal tags, breath marks, and hyphenated vowel elongations.
- `converter.py`: `NotationConverter` bidirectional converter between Lyrics, Sargam, Western, and MIDI.
- `validator.py`: `NotationValidator` detecting duration mismatches, conflicting vocal techniques, and unmatched ties.
- `score.py`: `ScoreOrchestrator` generating all 8 sheet formats and MusicXML export.

### 1.5 Vocal Performance & Safety (`uas/vocal/`)
- `singer_profile.py`: `SingerVoiceProfile` & `SingerProfileManager` for persistent singer profiles (range, tessitura, registers, preferred keys, genre preferences, limitations) stored in JSON with zero gender bias.
- `safety.py`: `VocalSafetyAnalyzer` evaluating range violations, high tessitura fatigue, vocal leaps, breath gaps, and providing medical disclaimers.
- `registers.py`: Chest, Mix, Head, Falsetto section mapping.
- `resonance.py`: Acoustic vocal tract shaping and formant management.
- `breathing.py`: Diaphragmatic breath planner (`[BREATH]`, `[QUICK BREATH]`, `[LONG BREATH]`, `[BREATH BEFORE CLIMAX]`) and hazard detection.
- `ornamentation.py`: 17+ technical vocal ornaments (Meend, Murki, Gamak, Khatka, Vibrato, Melisma, Belting, etc.).
- `range_analysis.py`: Voice range definitions and semitone transpositions.
- `articulation.py`: Language-specific diction rules for Nepali, Hindi, and English.

### 1.6 Music Production, Audio & Synthesis (`uas/production/`, `uas/audio/`)
- `uas/production/arrangement_sheet.py`: 30-Point Complete Music Direction Report distinguishing exact data from recommendations.
- `uas/production/mixing.py`: 8-Step Vocal Mixing Signal Chain (HPF, subtractive EQ, 1176 fast peak compression, LA-2A smoothing, de-esser, saturation, spatial FX, fader automation).
- `uas/production/suno_udio.py`: Multi-persona prompt generator (Suno, Udio, Composer, Producer, Vocalist).
- `uas/audio/midi.py`: Pure-Python SMF Format 1 multi-track MIDI generator with Lyric Meta-Events (`0x05`), Melody, Chords, and Bass tracks.
- `uas/audio/synth.py`: `PurePythonAudioSynth` generating 16-bit 44.1kHz PCM mono WAV files using standard library `wave` and `struct` with acoustic ADSR envelopes.
- `uas/audio/preview.py`: `MelodyPreviewManager` coordinating multi-track MIDI and WAV audio preview generation.
- `uas/audio/pitch_detection.py` & `uas/audio/interfaces.py`: Strictly honest audio interface requiring raw audio bytes before performing analysis.

### 1.7 Advanced Prosody, Rap Flow & Language Intelligence (`uas/rap/`, `uas/languages/`, `uas/intelligence/`)
- `uas/languages/ratio.py`: `LanguageRatioValidator` calculating 4-way language ratios (Word, Line, Bar, Section) with ambiguous vocabulary disclosure.
- `uas/languages/roman.py`: `RomanTransliterationEngine` for direct phonetic syllable counting on Romanized Nepali and Hindi text.
- `uas/languages/grammar.py`: `GrammarAgreementValidator` verifying subject-verb agreement in Nepali and gender-verb consistency in Hindi.
- `uas/intelligence/prosody.py`: `AdvancedProsodyEngine` modeling Hindi medial schwa deletion and spoken/rap terminal schwa deletion, consonant friction (0-100), and pronunciation ambiguity.
- `uas/intelligence/synonyms.py`: `AlternativeWordSuggester` providing meaning-preserving synonyms categorized by exact syllable count (1, 2, 3, 4 syllables).
- `uas/rap/genres.py`: 12 Hip-Hop subgenre profiles with BPM ranges, cadence characteristics, and ideal syllable densities.
- `uas/rap/flow.py`: `RapFlowAnalyzer` auditing syllables per beat/bar, cadence pocket, triplet candidates, and pickup syllables.
- `uas/rap/rhymes.py`: `MultisyllabicRapRhymeEngine` detecting 2-4 syllable multisyllabic rhyme schemes, compound rhymes, and internal rhyme chains.
- `uas/rap/performance.py`: `RapPerformanceDirector` assigning delivery intensity tags, emphasis punch words, contextual ad-libs, and breath cues.

### 1.8 Meaning Preservation, Vocal Singability & Quality Control (`uas/workflow/`, `uas/vocal/`, `uas/quality/`)
- `uas/workflow/meaning.py`: `MeaningPreservationEngine` managing 3 defined editing levels (Light Polish, Professional Refinement, Creative Rewrite) with semantic similarity scoring and meaning drift warnings.
- `uas/vocal/singability.py`: `VocalSingabilityEngine` evaluating vocal friction and tongue-twister hazards across 6 Vocal Personas (Male Solo, Female Solo, Duet, Solo, Rap, Choir Backing) with medical notices.
- `uas/workflow/mukhada.py`: `MukhadaStudio.evaluate_hook_metrics` computing Catchiness, Simplicity, Emotional Impact, Repetition Quality, and Singability.
- `uas/quality/qc_engine.py`: `UnifiedQualityControlEngine` auditing songs across 11 mandatory dimensions with explicit status flags (`PASS`, `WARNING`, `FAIL`, `NOT TESTED`).
