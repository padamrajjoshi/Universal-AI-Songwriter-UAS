# Changelog

All notable changes to Universal AI Songwriter (UAS) will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

---

## [2.5.0] - 2026-11-14 - Suno Custom Mode Controls, 3-Track Full MIDI, Bilingual Mixed Prosody, & OpenAPI 3.1

### Added
- **Programmatic Suno AI Custom Mode Controls & Notation Sanitizer (`uas/production/suno_udio.py`, `uas/export/suno_udio.py`)**:
  - `sanitize_notation_for_ai(text: str) -> str`: Pure-Python symbol sanitizer deterministically converting raw notation glyphs (`ऽ`, `~`, `(कण)`, `/`, `\`, `[साँस]`, `𝄐`) and classical ornaments (`[MURKI]`, `[GAMAK]`, `[KHATKA]`) into Suno-native phonetic vowel elongations (`...`), `[Breath]`, `[Grace Note]`, `[Glide]`, `[Hold]`, `[Melisma]`, `[Vibrato]`, and `[Turn]`, while preserving structural section tags (`[Intro]`, `[Verse 1]`, `[Chorus]`, `[Bridge]`, `[Outro]`).
  - `generate_suno_custom_controls(genre, vocal, is_fusion, tempo_bpm) -> Dict[str, Any]`: Computes dynamically tuned custom mode parameters (`exclude_styles`, `vocal_gender`, `target_duration`, `max_mode: True`, `personalize: False`, `weirdness_pct`, `style_influence_pct`, `audio_influence_pct`, `variety_pct`).
  - Updated `AdvancedAIPromptEngine.generate_suno_package()` to return both `lyrics_box_content` (original) and `sanitized_lyrics`, alongside all custom mode fields and `custom_controls` dict.
- **3-Track Full Arrangement Standard MIDI File Export (`uas/core/engine.py`, `uas/cli/main.py`, `uas/plugins/mcp/server.py`)**:
  - `SongwritingEngine.export_multitrack_midi()`: Exposes `MIDIExporter.export_full_arrangement()` generating SMF Format 1 multi-track files with Track 1 (Lead Vocal Melody + Lyric meta events), Track 2 (Acoustic Harmony Chords), and Track 3 (Sub-Bass Roots).
  - CLI `uas midi`: Added `--full` flag and `--melody` flag while preserving 100% backward compatibility for chords-only exports.
  - MCP `uas_export_midi`: Added optional `include_full_arrangement: bool` and `melody_notes: str` arguments and updated `.agents/skills/universal-ai-songwriter/SKILL.md`.
- **Bilingual Mixed-Script Prosody Syllable Fix (`uas/intelligence/prosody.py`, `uas/languages/english.py`)**:
  - Added `EnglishLanguageModule.count_syllables_english` deterministic alias.
  - Enhanced `AdvancedProsodyEngine._analyze_word_prosody()` to detect ASCII/Latin word tokens (`[a-zA-Z]+`) in mixed-script lines (e.g. `'काठमाडौँको beat मा मेरो flow छ fast'`) and compute their spoken syllable counts accurately using the English module rather than skipping Latin characters.
- **Complete OpenAPI 3.1 Specification (`uas/plugins/openapi/openapi.json`)**:
  - Synchronized `openapi.json` with all 22 MCP tools and updated version to `2.5.0` with full request and response definitions.
- **Automated Regression Suite (`tests/test_v25_priority1_upgrades.py`)**:
  - 8 automated tests covering notation sanitization, Suno custom controls, 3-track SMF1 MIDI generation, CLI `--full` execution, MCP tool invocation, mixed-script prosody calculation, and OpenAPI completeness.
  - Total test suite expanded to **190 tests** (all passing, 0 failures, 0 errors).

---

## [2.4.3] - 2026-11-13 - World Music Styles & Cross-Cultural Dynamic Musical Derivation

### Added
- **World Modal Scales (`uas/music/scales.py`)**:
  - Added authentic world modal scales to `WESTERN_SCALES`: `hijaz` (Maqam Hijaz / Phrygian Dominant `[0, 1, 4, 5, 7, 8, 10]`), `nahawand` (Maqam Nahawand `[0, 2, 3, 5, 7, 8, 11]`), `bayati`, `celtic` (Dorian/Mixolydian), `flamenco` (Andalusian mode), `bossa_nova`, `afrobeats` pentatonic, and `japanese_in_sen`.
  - Updated `recommend_scale_and_key()` with style parameter to resolve authentic modal scales and vocal keys dynamically.
- **World Rhythm Cycles & Taals (`uas/music/taals.py`)**:
  - Added world rhythm cycles to `TAAL_CATALOG`: `maqsum` (Egyptian/Arabic 4/4 Maqsum/Baladi `दम तक - तक दम - तक`), `saidi` (Upper Egyptian 4/4 Folk), `celtic_groove` (Reel/Jig), `flamenco_compas` (Tangos/Compás), `bossa_nova_groove` (Brazilian clave), and `afrobeats_groove` (West African 3:2 log-drum bounce).
  - Updated `get_taal_for_genre()` to match world genres and regional styles.
- **Dynamic Cultural Tempo Engine (`uas/music/tempo.py`)**:
  - Expanded `GENRE_TEMPO_RANGES` with cultural styles (`egyptian`, `arabic`, `maqam`, `celtic`, `flamenco`, `bossa_nova`, `afrobeats`, `country`, `r_and_b`, `boom_bap`) and added substring fallback matching in `recommend_tempo_and_meter()`.
- **Cross-Cultural Instrumentation & Production Exports (`uas/export/suno_udio.py`, `uas/production/suno_udio.py`, `uas/production/arrangement_sheet.py`)**:
  - Suno/Udio prompt packages and 30-point production sheets now dynamically inject authentic cultural instrumentation (e.g., Oud, Darbuka, Qanun, Ney flute for Egyptian Maqam) taking precedence over language defaults.
- **Skill Playbook Rule (`.agents/skills/universal-ai-songwriter/SKILL.md`)**:
  - Added Section 6 "Cross-Cultural & World Style Adaptation Rule" under Adaptive Studio Production Standard.
- **Integration Tests (`tests/test_cli_and_mcp_integration.py`)**:
  - Added `test_cli_cross_cultural_egyptian_maqam` and `test_mcp_cross_cultural_world_styles` verifying Egyptian Maqam in Nepali, Celtic folk, and Hijaz melody mapping. Test suite expanded to 182 tests.

---

## [2.4.2] - 2026-11-13 - Unrestricted All-Genre & Custom Hybrid Fusion Architecture

### Added
- **Open Genre Parsing & Mapping (`uas/core/enums.py`)**:
  - `Genre.from_string(raw)` method with regex character normalization (`-`, `_`, `&` -> `_and_`), whitespace trimming, and comprehensive alias mappings (`r_and_b`, `country`, `lok_pop_fusion`, `lo_fi`, `jazz`, `synthwave`, `afrobeats`, `metal`, `sufi_rock`, `deuda`, `jhyaure`, etc.) safely defaulting to `Genre.EXPERIMENTAL` without raising `ValueError`.
- **Open MCP Tool Schemas (`uas/plugins/mcp/server.py`)**:
  - Removed restrictive `"enum"` constraints from `"genre"` properties in `uas_write_song`, `uas_mukhada_studio`, `uas_generate_music_direction_sheet`, `uas_multi_persona_prompts`, and `uas_analyze_rap_flow`.
  - Automatically records `custom_genre` and `genre_display` in song metadata for all custom genre strings.
- **Open CLI Argument Parsing (`uas/cli/main.py`)**:
  - Removed restrictive `choices=[e.value for e in Genre]` from `write`, `mukhada`, `sheet`, and `prompts` subcommands, allowing arbitrary genre strings from the command line.
- **Preserved Custom Genres in Production Prompts (`uas/export/suno_udio.py`, `uas/production/suno_udio.py`)**:
  - Suno AI style prompt generation and Udio AI prompt tags now preserve exact user-specified custom genre labels.
- **Integration & Regression Tests (`tests/test_cli_and_mcp_integration.py`)**:
  - Added `test_cli_custom_genres` and `test_mcp_custom_genres` verifying end-to-end CLI subprocess and MCP JSON-RPC handling across `r_and_b`, `country`, `lok_pop_fusion`, and `sufi_rock`. Test suite expanded to 180 tests.

---

## [2.4.1] - 2026-11-13 - Full Interface Completion & Validation Framework Exposure

### Added
- **MCP Server Extensions (`uas/plugins/mcp/server.py`)**:
  - `uas_audit_semantic_intent`: Stdio JSON-RPC tool exposing `SemanticIntentAuditor` for deep semantic invariance audits (polarity inversion, perspective drift, role inversion, emotional valence shifts, metaphor conservation).
  - `uas_generate_validation_package`: Tool generating blind review packages, CSV/JSON evaluation templates, and unified quality dashboard reports across Native Speaker, Real Beat, Human Creativity, and Dashboard frameworks.
  - Total registered MCP tools expanded from 20 to 22.
- **CLI Subcommand Extensions (`uas/cli/main.py`)**:
  - `uas semantic-audit --original "..." --revised "..." --lang ...`: Complete terminal interface for semantic intent verification.
  - `uas validate-package --framework ... --format ... --text "..."`: Terminal interface for generating human evaluation packages and dashboard reports.
  - Total CLI subcommands expanded from 22 to 24.
- **Automated Interface Integration Test Suite (`tests/test_cli_and_mcp_integration.py`)**:
  - 16 comprehensive unit tests verifying subprocess execution across all major CLI subcommands and full JSON-RPC tool listing/calling across all 22 MCP tools.
  - Total project test suite expands from 162 to 178 tests with 100% pass rate.

---

## [2.2.0] - Professional Language, Prosody & Vocal Intelligence Edition

### Added
- **Multi-Criteria Language Ratio Validator (`uas/languages/ratio.py`)**:
  - `LanguageRatioValidator`: Computes and validates language distribution across **Word**, **Line**, **Bar** (4/4 musical grid), and **Section** methods.
  - Reports exact calculation methodology, detects shared ambiguous vocabulary (*सपना, रात, दिल, मन, घर, नाम*), and counts code-switch transition boundaries.
- **Roman Script & Phonetic Transliteration Engine (`uas/languages/roman.py`)**:
  - `RomanTransliterationEngine`: Direct syllable counting on Romanized Nepali and Romanized Hindi/Hinglish text.
  - Automatic language detection for Roman script; heuristic Roman-to-Devanagari mapping.
- **Grammar & Syntax Agreement Validator (`uas/languages/grammar.py`)**:
  - `GrammarAgreementValidator`: Detects subject-verb agreement violations in Nepali (*म गयो* vs *म गएँ*, *तिमी जान्छ* vs *तिमी जान्छौ*, *हामी गयो* vs *हामी गयौँ*).
  - Detects Hindi gender-verb mismatches (*रात आया* vs *रात आई*, *चाँद निकली* vs *चाँद निकला*, *मैं ... है* vs *मैं ... हूँ*).
  - Flags unnatural clichés and filler phrases.
- **Advanced Prosody & Schwa Deletion Engine (`uas/intelligence/prosody.py`)**:
  - `AdvancedProsodyEngine`: Distinguishes written Aksharas from spoken syllables using Hindi medial schwa deletion (*करना* -> `kar-naa` [2 syl]) and colloquial/rap terminal schwa deletion.
  - Consonant cluster friction index (0-100) and tongue-twister hazard identification.
  - Explicit pronunciation ambiguity indicators (contrasting classical Chhanda vs modern rap cadence).
- **Alternative Word Suggestion Engine (`uas/intelligence/synonyms.py`)**:
  - `AlternativeWordSuggester`: Suggests meaning-preserving synonyms categorized by exact syllable counts (1, 2, 3, 4 syllables) for Nepali and Hindi.
- **Dedicated Rap Flow & Rhyme Subsystem (`uas/rap/`)**:
  - `uas/rap/genres.py`: 12 Hip-Hop subgenres (Boom Bap, Hardcore, Conscious, Storytelling, Battle, Trap, Drill, Melodic Rap, Desi Hip-Hop, Experimental, Old School, Modern Commercial) with BPM grids and ideal syllable densities.
  - `uas/rap/flow.py`: `RapFlowAnalyzer` computing syllables per bar/beat, cadence pocket, triplet candidates, and pickup syllables.
  - `uas/rap/rhymes.py`: `MultisyllabicRapRhymeEngine` discovering 2-4 syllable multisyllabic rhyme schemes, compound rhymes, internal rhyme chains, and flagging forced rhymes.
  - `uas/rap/performance.py`: `RapPerformanceDirector` assigning delivery intensity tags, emphasis words, contextual ad-libs, and breath markers.
- **3-Tier Meaning Preservation Engine (`uas/workflow/meaning.py`)**:
  - `MeaningPreservationEngine`: 3 defined editing levels (**Light Polish**, **Professional Refinement**, **Creative Rewrite**) with semantic similarity scoring (SequenceMatcher) and explicit meaning change tracking.
- **Vocal Singability & 6 Persona Engine (`uas/vocal/singability.py`)**:
  - `VocalSingabilityEngine`: Articulation friction analysis across Male Solo, Female Solo, Duet, Solo, Rap Vocalist, and Choir Backing personas with licensed medical disclaimers.
- **Quantitative Hook Intelligence (`uas/workflow/mukhada.py`)**:
  - `evaluate_hook_metrics`: Scores hooks on Catchiness, Simplicity, Emotional Impact, Repetition Quality, and Singability.
- **Unified 11-Category Quality Control Engine (`uas/quality/qc_engine.py`)**:
  - `UnifiedQualityControlEngine`: Audits songs across all 11 mandatory dimensions with explicit statuses (`PASS`, `WARNING`, `FAIL`, `NOT TESTED`).
- **New CLI Subcommands (`bin/uas`)**:
  - `uas ratio`, `uas prosody`, `uas rap-flow`, `uas qc`, and `uas synonym`.
- **4 New Comprehensive Unit Test Suites (22 new tests, 114 total tests)**:
  - `test_v22_language_ratio.py`, `test_v22_roman_prosody_grammar.py`, `test_v22_rap_flow_rhymes.py`, `test_v22_meaning_vocal_qc.py`.

---

## [2.1.0] - Universal Music Notation & Symbol Intelligence Edition

### Added
- **Indian Classical Notation Engine (`uas/notation/indian/`)**:
  - `BhatkhandeEngine`: Parser and renderer for Pandit V. N. Bhatkhande notation system with Devanagari and Roman support, Shuddha/Komal swaras (`॒`), Tivra Madhyam (`म॑`), Mandra/Taar Saptak dots, Avagraha (`ऽ`) sustain markers, and aligned lyrics.
  - `PaluskarEngine`: Parser and renderer for Pandit V. D. Paluskar notation system with downward slants (`\`), upward slants (`/`), fractional duration symbols (`+`, `⌒`, `o`, `-`), and Sam denoted by digit `1`.
  - `ModernSargamEngine`: Standardized modern Devanagari and Roman Sargam notation with octave accents.
  - `TaalGridEngine`: Multi-row tabular rhythmic cycle matrix aligning Matras, Vibhags, Sam/Tali/Khali markers, Theka Bols, Swaras, and Lyrics.
- **Western Music Notation & MusicXML Engine (`uas/notation/western/`)**:
  - `WesternElements`: Foundational mappings for Treble, Bass, Alto, and Tenor clefs, accidentals, 15 circle-of-fifths key signatures, time signatures, and duration types.
  - `StaffVisualizer`: Textual/ASCII 5-line staff representation with aligned lyrics and dynamics; standard ABC notation export.
  - `MusicXMLExporter`: Pure-Python XML generator producing valid MusicXML 3.1 `score-partwise` documents readable by MuseScore, Sibelius, Finale, and Dorico.
- **Modern Vocal Symbol Engine (`uas/notation/vocal/`)**:
  - `VocalSymbolParser`: Parser and formatter for bracketed performance tags (`[CHEST]`, `[MIX]`, `[HEAD]`, `[FALSETTO]`, `[BELT]`, `[WHISPER]`, `[BREATH]`, `[MEEND]`, `[VIB]`, `[SCOOP]`, `[FALL]`, etc.), extracting clean lyrics and detecting vowel extensions (`—`).
- **Unified Symbol Dictionary (`uas/notation/dictionary.py`)**:
  - Central registry storing symbols with official names, languages, notation systems, musical meanings, rendering/parsing rules, pitch/duration impacts, and validation rules.
  - Disambiguation engine resolving context-dependent symbols (e.g. `.` dot in Bhatkhande vs. Western).
- **Lyric-to-Notation Converter (`uas/notation/converter.py`)**:
  - Universal bidirectional converter preserving pitch, duration, octave, rests, breath marks, and aligned lyrics across Sargam, Western pitch, and MIDI.
- **Symbol Validation & Error Detection (`uas/notation/validator.py`)**:
  - Scans scores for measure duration mismatches, conflicting vocal techniques (e.g. `[WHISPER]` + `[BELT]`), unmatched tie pitch mismatches, and invalid Komal swaras on Achala notes (Sa, Pa).
- **Persistent Singer Voice Profile System (`uas/vocal/singer_profile.py`)**:
  - File-backed JSON profile manager tracking individual tested ranges, comfortable tessituras, primary/secondary registers, preferred keys, and performance limitations without gender-based assumptions.
- **Multi-Track MIDI & Pure-Python Audio Preview (`uas/audio/`)**:
  - Multi-track SMF Format 1 generator in `uas/audio/midi.py` supporting 3 tracks: Melody (with Lyric Meta Events `0x05`), Chords, and Bass.
  - Pure-Python Audio WAV Synthesizer in `uas/audio/synth.py` generating 16-bit 44.1kHz PCM WAV files using acoustic ADSR envelopes (zero external C-libraries).
  - `MelodyPreviewManager` in `uas/audio/preview.py` coordinating MIDI and audio previews while clearly distinguishing generated MIDI from rendered audio.
- **Vocal Safety & Health Engine (`uas/vocal/safety.py`)**:
  - Real anatomical safety checks for pitch range violations, sustained high tessitura fatigue, abrupt register leaps, and breath recovery hazards, providing actionable safer alternatives and medical notices.
- **6 Dedicated Technical Reference Guides**:
  - `NOTATION_REFERENCE.md`, `SYMBOL_DICTIONARY.md`, `BHATKHANDE_GUIDE.md`, `PALUSKAR_GUIDE.md`, `WESTERN_NOTATION_GUIDE.md`, `VOCAL_SYMBOL_GUIDE.md`.
- **Expanded CLI & MCP Interfaces**:
  - Added CLI subcommands: `uas notation`, `uas score`, `uas validate-notation`, `uas singer`, `uas preview`.
  - Added MCP tools: `uas_render_notation`, `uas_generate_score_package`, `uas_validate_notation`, `uas_export_musicxml`, `uas_singer_profile`, `uas_vocal_safety_check`.
  - 28 new automated unit tests, bringing total test suite to **92 passing tests** (100% pass rate).

---

## [2.0.0] - Complete Music & Vocal Intelligence Edition

### Added
- **Module 1: Advanced Genre Intelligence (`uas/music/genres.py`)**:
  - Comprehensive genre catalogs across Nepali (17+ genres), Hindi (14+ genres), English (19+ genres), and Cross-Genre Fusions.
  - Multi-dimensional genre recommendation engine analyzing emotional identity, lyrical vocabulary, storytelling, audience, and vocal suitability.
  - Generates top 5 suitable genres with detailed rationale, primary recommendation, fusion possibilities, and incompatible genre clash warnings.
- **Module 2: Complete Music Composition Engine (`uas/music/`)**:
  - `theory.py`: Western notes, MIDI conversions (C4 = 60), frequencies in Hz ($440 \times 2^{(d-69)/12}$), Indian Swara semitones, and Sargam-to-Western mapping.
  - `scales.py`: Western scales (Major, Natural/Harmonic/Melodic Minor, Pentatonic, Blues, Dorian, Mixolydian), Indian Classical Ragas (Yaman, Bhairav, Bhairavi, Kafi, Bilawal, Khamaj, Shivaranjani, Darbari Kanada) with Aroha, Avaroha, Pakad, Vadi, Samvadi; Nepali folk modes (Tamang Selo, Jhyaure, Gandharva); key recommendations tailored to individual vocal ranges (Bass to Soprano).
  - `chords.py`: Diatonic Roman numeral analysis, major/minor triads, 7th chords, suspended (`sus2`, `sus4`) chords, add9, and borrowed minor `iv` in major keys across Intro, Verse, Pre-Chorus, Chorus, Bridge, and Outro.
  - `tempo.py` & `taals.py`: Precise BPM ranges and millisecond calculations per note value; South Asian Taals (Keharwa, Dadra, Teentaal, Rupak, Jhaptaal, Ektaal, Nepali Khemta).
- **Module 3: Vocal Register & Performance Intelligence (`uas/vocal/`)**:
  - `registers.py`: Dynamic mapping of Chest Voice, Mixed Voice, Head Voice, and Falsetto across song sections.
  - `resonance.py`: Acoustic vocal tract shaping, velum elevation, avoiding unwanted nasality, and vowel modifications on ascending pitches past the passaggio.
  - `breathing.py`: Diaphragmatic breath planner injecting `[BREATH]`, `[QUICK BREATH]`, `[LONG BREATH]`, and `[BREATH BEFORE CLIMAX]` tags, plus breath hazard detection for long unpunctuated lines.
  - `ornamentation.py`: 17+ technical vocal ornaments (Vibrato, Meend, Gamak, Murki, Khatka, Kan Swara, Andolan, Melisma, Riffs/Runs, Falsetto Flip, Vocal Fry, Breath Release, Growl/Rasp, Scooping, Falling Off, Belt, Straight Tone) with step-by-step physical execution guides.
  - `range_analysis.py`: Vocal range analysis for Bass, Baritone, Tenor, Contralto, Mezzo-Soprano, Soprano; semitone transpositions to prevent vocal strain.
  - `articulation.py`: Language-specific diction and articulation guides for Nepali, Hindi, and English.
- **Module 4: Composition & Melodic Architecture (`uas/composition/`)**:
  - `note_duration.py`: Subdivisions, beats, and exact milliseconds at given BPM.
  - `word_stretching.py`: Vowel elongation formatting (e.g. `मा— या`, `di— vine`) preventing consonant distortion.
  - `melody_mapping.py`: Word-by-word melody direction, beat duration, exact seconds, and vocal expression scoring table.
  - `emotional_curve.py`: Sectional emotional intensity curve (0–100%) and ASCII curve visualization.
- **Module 5: Studio Production & AI Prompts (`uas/production/`)**:
  - `arrangement_sheet.py`: 30-Point Complete Music Direction Report distinguishing exact musical data from recommendations.
  - `mixing.py`: 8-Step Vocal Mixing Signal Chain (HPF, subtractive EQ, 1176 fast peak compression, LA-2A smoothing, de-esser, saturation, spatial FX sends, fader automation).
  - `suno_udio.py`: Multi-Persona AI Prompt Engine generating 5 distinct production prompts (Suno, Udio, Music Composer, Vocal Producer, Lead Vocalist).
  - `recording.py`: Studio recording preparation, mic selection, pop filter placement, and gain staging.
- **Module 6: Audio & MIDI Generator (`uas/audio/`)**:
  - `midi.py`: Pure-Python Standard MIDI File (SMF Type 0) binary generator using `struct.pack` for chord progressions and melodic lines (zero external C-libraries or pip dependencies).
  - `pitch_detection.py` & `interfaces.py`: Strictly honest audio interface requiring raw audio bytes before performing analysis, disclaiming fake pitch/BPM guessing from text alone.
- **Module 7: Interactive Workflows (Modes A through J)**:
  - Added support for 10 interactive production workflows in `SongwritingEngine` and CLI (`uas workflow --mode <A-J>`).
- **Module 8: Ecosystem & Documentation**:
  - Added 6 dedicated technical guides: `MUSIC_THEORY_GUIDE.md`, `VOCAL_TECHNIQUE_GUIDE.md`, `GENRE_GUIDE.md`, `COMPOSITION_GUIDE.md`, `MUSIC_PRODUCTION_GUIDE.md`, `VOCAL_PERFORMANCE_GUIDE.md`.
  - Expanded CLI subcommands: `uas genres`, `uas melody`, `uas sheet`, `uas midi`, `uas prompts`, `uas workflow`.
  - Expanded Model Context Protocol (MCP) server with 5 new tools.
  - 33 new automated unit tests across 7 new test suites, bringing total test coverage to **64 passing tests** (100% pass rate).

---

## [1.0.0] - Initial Production Release

### Added
- **Core Engine**: Zero-dependency Python architecture with typed enums and dataclass models.
- **Multilingual Linguistic Modules**:
  - `NepaliLanguageModule`: Devanagari Akshara syllabification, Chhanda Matra calculations (Laghu 1 / Guru 2), Tukbandi rhyming, and Hindi intrusion detection.
  - `HindiLanguageModule`: Bollywood, Ghazal, and Sufi prosody, Qafiya and Radeef extraction, and Hindustani/Urdu poetic dictionaries.
  - `EnglishLanguageModule`: Syllable counting with silent 'e' and suffix rules, phonetic rime extraction, and perfect/slant/assonant rhyming.
  - `BilingualLanguageModule`: Code-switching monitoring and cross-script balance for Ne+En, Hi+En, Ne+Hi, and Trilingual anthems.
- **Advanced Lyrical Intelligence**:
  - Syllable variance, line length outliers, and rhythm stability scoring.
  - End rhyme, internal rhyme, and Ghazal scheme identification with rhyming word families.
  - Vocal articulation ergonomics, consonant collision detection, and tempo strain warnings.
  - Sensory imagery scoring and cliché avoidance checks.
  - Musical meter and taal alignment (Keharwa, Dadra, Roopak, 4/4, 6/8).
- **Songwriting Workflow Studios**:
  - Concept Developer: Title generation, perspective, and audience mapping.
  - Structure Engine: Blueprint presets for Bollywood, Ghazal, Western Pop, and Folk Dohori.
  - Mukhada Creation Studio: 4 differentiated variations (Pop Hook, Classical Soul, Cinematic Question, Acoustic Minimalist).
  - Antara Writer: Sequential narrative progression (पहिलो अंतरा, दोस्रो अंतरा).
  - Bridge & Hook Studio: Climax builds and earworm catchphrases.
  - Vocal Arrangement Engine: Male, Female, and Duet (Alternating, Call & Response) with gender grammar adjustments.
  - Lyric Improvement Studio: 10 non-destructive enhancement paths preserving original poetic intent.
  - Musical Translation Engine: Adaptive prosodic and poetic translations across Nepali, Hindi, and English.
- **Quality Control & Evaluation**:
  - Transparent 100-point evaluation system across 12 criteria with actionable recommendations.
- **Music Production Formatting**:
  - Suno and Udio style prompts and tagged lyric sheets.
  - Clean performance lyrics separated from technical notes.
  - Comprehensive Studio Producer Cheat Sheets.
- **Distribution & Ecosystem**:
  - Command Line Interface (`uas`).
  - Google Antigravity Agent Skill (`SKILL.md` + modular prompt templates).
  - Model Context Protocol (MCP) stdio JSON-RPC server (`uas/plugins/mcp/server.py`).
  - OpenAPI 3.1.0 specification for ChatGPT Actions and REST services.
  - 31 automated unit tests with 100% pass rate.
