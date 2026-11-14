---
name: universal-ai-songwriter
description: >-
  Universal AI Songwriter (UAS) v2.4 - Professional Language, Musical, Creative & Real-World Validation Edition founded on the Three Pillars of Professional Songwriting with Native Speaker, Real Beat, and Human Creativity Validation Frameworks for Nepali, Hindi, English, and Cross-Genre Music Production.
---

# Universal AI Songwriter (UAS) v2.4 — Master Skill Manual
## Professional Language, Musical, Creative & Real-World Validation Edition

Universal AI Songwriter v2.4 is an enterprise-grade music creation, computational linguistics, rap flow engineering, notation engraving, vocal safety, and multilingual songwriting intelligence system. Built upon **The Three Pillars of Professional Songwriting** and fortified with **Three Human and Audio Validation Frameworks**, it unites the literary depth of master lyricists, the technical precision of rap flow engineers, the microtonal heritage of Indian Classical music (Bhatkhande & Paluskar), the structure of Western digital score engraving (MusicXML), the acoustics of vocal producers, and an honest, scientifically grounded validation architecture.

---

## The Three Pillars of Professional Songwriting (v2.4 Core)

### Pillar 1: Language Accuracy & Computational Linguistics
- **7 Linguistic Registers**: Pure Literary Nepali (शुद्ध साहित्यिक), Conversational Nepali, Colloquial/Slang Nepali contractions (*खान्नँ, गर्दिनँ, हुन्न नि त*), Romanized Nepali, Poetic Hindi (शाइराना), Conversational Hindi, and Natural Nepali-Hindi Code-Switching.
- **Contextual Shared Devanagari Disambiguation**: Words shared between Nepali and Hindi (*रात, दिन, मन, घर, सपना, यहाँ*) are classified using surrounding syntactic and morphological context rather than naive default fallback.
- **Multi-Level Ratio Reporting**: Deterministic ratio calculation across Word, Line, Bar (4/4 musical grid), and Section methods, returning `word_ratio`, `line_ratio`, `bar_ratio`, `section_ratio`, `ambiguous_word_percentage`, and `classification_confidence`.
- **Morphological Inflection Recognition**: High-precision recognition of Devanagari verbal suffixes including dependent matras (`ेगा`, `ेगी`, `ेंगे`, `ूंगा`, `ूंगी`, `ेँ`, `्यौँ`) and colloquial elisions.
- **Native Speaker Grammar Concord**: Real-time validation of Nepali subject-verb concord (*म गएँ*, *हामी गयौँ*, *तिमी आयौ*) and Hindi gender/number agreement (*रात आई*, *चाँद निकला*, *आँखें रोईं*).

### Pillar 2: Musical Accuracy & Vocal Physiology
- **Tempo-Aware Beat Grid & Exact Duration Arithmetic**:
  - Deterministic beat-to-second and bar calculations: `duration_sec = (bars * beats_per_bar * 60) / bpm`.
  - At 92 BPM in 4/4: 1 beat = ~0.6522s, 1 bar = ~2.6087s, 6 bars = ~15.652s, and 4.0s = ~1.53 bars.
- **Configurable Continuous Phonation Governance**:
  - Phonation limits are user- and persona-configurable (default: 4.0s; adjustable from 2.5s for fast patter/novice to 8.0s+ for held belting/master vocalists).
- **Enriched Line Prosody Analysis (`analyze_line_prosody`)**:
  - Calculates exact `syllable_estimate`, `pronunciation_risk` (`GENUINE_DIFFICULTY`, `FAST_TEMPO_HAZARD`, `STYLISTIC_CHOICE`, `INTENTIONAL_POETIC_COMPRESSION`, `LOW_RISK`), `breath_requirement` (urgency, estimated seconds, bars at BPM, performance marker), `suggested_articulation` (Legato vs Balanced vs Staccato), and context-aware `alternative_words`.
- **Phonetic Friction Governance**: Whitelists geminates (`न्न`, `म्म`, `ल्ल`, `स्स`) and liquid glides (`्य`, `्व`, `्ल`, `्र`) to prevent false-positive virama friction warnings.
- **Tala vs Western Meter Notice**: Explicitly documents the fundamental paradigm distinction between Indian cyclic Talas (Avartan, Matras, Bols, Vibhags, Sam, Khali) and Western linear bar meters.
- **Pure-Python SMF MIDI Engine & Binary Validator**: Generates Standard MIDI File Format 0/1 with Lyric Meta events (`0x05`) synced to 480 PPQ, validated down to header chunks (`MThd`), track chunks (`MTrk`), delta-times, and status bytes.

### Pillar 3: Semantic Preservation & Creative Quality
- **Deep Semantic Intent Auditing (`SemanticIntentAuditor`)**:
  - *Polarity Inversion*: Catches 180° negation flips (*म हारेको छैन* vs *म हारेको छु*).
  - *Perspective Drift*: Catches narrator displacement (1st-person *म/मैं* to 3rd-person *ऊ/वह*).
  - *Role Inversion*: Catches grammatical subject-object flips (*म तिमीलाई* vs *तिमी मलाई*).
  - *Emotional Valence Shifts*: Detects unauthorized mood swings between Hope/Triumph and Despair/Grief.
  - *Core Metaphor Conservation*: Tracks cultural imagery (*पहाड, सगरमाथा, आँधी, पसिना*) across rewrites.
  - *Poetic Paraphrase Detection*: Correctly recognizes valid poetic rephrasing despite low surface lexical overlap.
  - *Automated Human Review Escalation*: Flags high-risk semantic shifts with `requires_human_review = True`.
- **5 Hook Archetypes**:
  1. *Melodic Anthem Hook*: Soaring lines, sustained open vowels, expansive vocal pocket.
  2. *Rhythmic Staccato Hook*: Punchy, syncopated, percussive consonants in a 16th-note pocket.
  3. *Conversational Raw Hook*: Intimate, spoken-word cadence, narrow range, raw vulnerability.
  4. *Call-and-Response Hook*: Alternating lead prompts and backing/gang vocal responses.
  5. *Minimalist Hypnotic Hook*: Trance-like, circular mantra repetition with hypnotic groove.
- **Cliché Density Scoring**: Automatic detection and penalization of worn-out pop rhymes (*दिल/मिल*, *सपना/अपना*, *माया/छाया*) in favor of vivid sensory specifics.

---

## Human & Real-World Validation Architecture (v2.4 Core)

UAS v2.4 introduces three dedicated human and audio evaluation frameworks to prevent algorithmic self-congratulation and maintain strict scientific honesty:

### 1. Native Speaker Validation Framework (`NativeSpeakerValidationFramework`)
- Generates anonymized evaluation packages for blind native speaker reviews.
- Evaluates 10 linguistic criteria: Naturalness, Grammatical Correctness, Idiomatic Authenticity, Register Consistency, Pronounceability, Cultural Appropriateness, Emotional Resonance, Code-Switching Smoothness, Poetic Flow, and Absence of Awkward Phrasing.
- Computes Inter-Rater Agreement (Krippendorff's alpha approximation / Cohen's Kappa) across multi-reviewer panels.
- Maintains honest status: `PENDING EXTERNAL HUMAN VALIDATION` until verified native reviews are ingested.
- Exports standardized JSON and CSV review templates.

### 2. Real Beat & Vocalist Validation Framework (`RealBeatValidationFramework`)
- Ingests external beat metadata (BPM, sample rate, key, transients, grid offset).
- Provides manual grid alignment corrections for live vocal recordings.
- Tracks multi-take studio vocal recordings with pitch drift, pocket alignment, and phonetic stumbling notes.
- Records professional producer feedback and mix notes.
- Maintains honest status: `PENDING REAL AUDIO & VOCALIST VALIDATION` until real studio stems are verified.
- Exports standardized JSON and CSV recording templates.

### 3. Human Creativity Evaluation Framework (`HumanCreativityEvaluationFramework`)
- Organizes blind human evaluation across 4 distinct reviewer cohorts:
  1. *Literary Poets & Lyricists* (Depth, imagery, metaphor)
  2. *Rap MCs & Battle Rappers* (Cadence, pocket, punchlines)
  3. *Commercial Music Producers* (Hooks, radio appeal, arrangement)
  4. *General Native Listeners* (Catchiness, emotional resonance)
- Evaluates 12 artistic dimensions: Originality, Emotional Impact, Memorability, Metaphor Freshness, Narrative Cohesion, Voice Uniqueness, Cadence Pocket, Punchline Impact, Hook Stickiness, Code-Switch Naturalness, Avoidance of Cliché, and Overall Artistic Value.
- Compares algorithmic prediction against human perception and tracks the Algorithmic Divergence Delta.
- Maintains honest status: `PENDING HUMAN CREATIVITY VALIDATION` until external ratings are ingested.
- Exports standardized JSON and CSV evaluation templates.

### 4. Unified Quality Dashboard (`UnifiedValidationDashboard`)
- Consolidates all 11 quality dimensions into a single production report.
- Strictly categorizes results into: `PASS`, `PARTIAL`, `FAIL`, `PENDING HUMAN VALIDATION`, `PENDING AUDIO VALIDATION`, and `NOT VERIFIED`.
- Exports to Markdown tables, structured JSON, and CSV spreadsheets.

---

## Procedural Agent Execution & Tool-Routing Playbook (MCP Primary, CLI Fallback)

### Primary Tool-Invocation Mandate
The AI agent MUST NOT estimate or fabricate computational linguistics metrics (syllables, matras, tukbandi rhymes, phonetic friction, schwa deletion), musical grid timings (seconds per beat, bar durations, PPQ ticks), notation engraving, vocal safety parameters, or quality control scores using ungrounded LLM weights alone.

**Operational Rules:**
1. **Primary Route (MCP Server):** When connected to the `universal-ai-songwriter` MCP server, ALWAYS invoke the corresponding `uas_*` tool first.
2. **Fallback Route (CLI Engine):** If operating in a standalone terminal, script, or environment without MCP tool binding, execute the equivalent `uas <subcommand>` CLI command via terminal execution.
3. **Synthesis & Presentation:** Use the exact programmatic output returned by the MCP or CLI tool to ground all explanations, tables, lyrics, and production reports.

### Intent → MCP Tool → CLI Fallback Routing Table

| User Intent / Workflow Goal | MCP Tool (`universal-ai-songwriter`) | Primary Arguments & Schema Enums | CLI Fallback Command |
| :--- | :--- | :--- | :--- |
| **Full Song Composition** | `uas_write_song` | `idea` (str), `language` (`LanguageMode`), `genre` (`Genre`), `vocal` (`VocalArrangementType`) | `uas write --idea "..." --lang nepali --genre romantic` |
| **4 Mukhada / Hook Archetypes** | `uas_mukhada_studio` | `concept` (str), `language` (`LanguageMode`), `genre` (`Genre`) | `uas mukhada --concept "..." --lang nepali` |
| **Lyric Syllable, Matra & Rhyme Analysis** | `uas_analyze_lyrics` | `lyrics` (str), `language` (`LanguageMode`) | `uas analyze --text "..." --lang nepali` |
| **Meaning-Preserving Lyric Polish** | `uas_improve_lyrics` | `lyrics` (str), `types` (list of `ImprovementType`), `language` (`LanguageMode`) | `uas improve --text "..." --types grammar_correction poetic_enhancement` |
| **3-Tier Lyric Enhancement** | `uas_improve_lyrics_tiered` | `lyrics` (str), `level` (`light_polish`, `professional_refinement`, `creative_rewrite`), `language` (`LanguageMode`) | `uas improve --text "..." --level professional_refinement` |
| **Poetic & Singable Translation** | `uas_translate_lyrics` | `lyrics` (str), `from_lang` (`LanguageMode`), `to_lang` (`LanguageMode`) | `uas translate --text "..." --from-lang nepali --to-lang english` |
| **Genre & Fusion Recommendation** | `uas_recommend_genres` | `idea` (str), `language` (`LanguageMode`) | `uas genres --idea "..." --lang nepali` |
| **Word-Level Melody & Timing Map** | `uas_map_melody` | `line` (str), `key` (str, e.g. "C"), `scale` (str), `bpm` (int) | `uas melody --line "..." --key C --bpm 90` |
| **30-Point Music Direction Report** | `uas_generate_music_direction_sheet` | `idea` (str), `language` (`LanguageMode`), `genre` (`Genre`), `voice` (str) | `uas sheet --idea "..." --voice baritone` |
| **Multi-Persona Prompts (Suno/Udio)** | `uas_multi_persona_prompts` | `idea` (str), `language` (`LanguageMode`), `genre` (`Genre`) | `uas prompts --idea "..."` |
| **Export Standard MIDI (.mid)** | `uas_export_midi` | `chords` (str, e.g. "C,G,Am,F"), `output_path` (str), `bpm` (int), optional `include_full_arrangement` (bool), `melody_notes` (str) | `uas midi --chords "C,G,Am,F" --out output.mid --bpm 90` (use `--full` and optional `--melody` for 3-track arrangement) |
| **Notation Rendering (Indian & Western)** | `uas_render_notation` | `line` (str), `notes` (str), `key` (str), `system` (`bhatkhande`, `paluskar`, `modern`, `western`) | `uas notation --line "..." --notes "S R G M" --system bhatkhande` |
| **Complete 8-Format Score Package** | `uas_generate_score_package` | `title` (str), `line` (str), `notes` (str), `key` (str), `bpm` (int), `taal` (str) | `uas score --title "..." --line "..." --notes "..."` |
| **Score & Vocal Tag Validation** | `uas_validate_notation` | `line` (str with tags), `notes` (str), `key` (str) | `uas validate-notation --line "..." --notes "..."` |
| **MusicXML 3.1 Export** | `uas_export_musicxml` | `title` (str), `line` (str), `notes` (str), `key` (str), `output_path` (str) | `uas score --line "..." --notes "..." --musicxml output.xml` |
| **Singer Voice Profile Lookup** | `uas_singer_profile` | `action` (`list`, `get`), `singer_id` (str) | `uas singer list` / `uas singer get --id ...` |
| **Vocal Strain & Breath Safety Audit** | `uas_vocal_safety_check` | `line` (str), `notes` (str), `key` (str), `singer_id` (str), `bpm` (int) | `uas validate-notation --line "..." --notes "..."` |
| **Multilingual Ratio Validation** | `uas_validate_language_ratio` | `lyrics` (str), `method` (`word`, `line`, `bar`, `section`) | `uas ratio --text "..." --method word` |
| **Rap Flow Cadence & Multisyllabics** | `uas_analyze_rap_flow` | `verse_text` (str, newline-delimited), `bpm` (int), `genre` (str, e.g. "boom_bap") | `uas rap-flow --text "..." --bpm 92 --genre boom_bap` |
| **11-Category Quality Control Audit** | `uas_audit_quality_control` | `lyrics` (str), `language` (`LanguageMode`), `bpm` (int) | `uas qc --text "..." --lang nepali --bpm 92` |
| **Deep Semantic Intent & Invariant Audit** | `uas_audit_semantic_intent` | `original_lyrics` (str), `revised_lyrics` (str), `language` (`LanguageMode`) | `uas semantic-audit --original "..." --revised "..." --lang nepali` |
| **Validation Package & Blind Review Generation** | `uas_generate_validation_package` | `framework` (`native_speaker`, `real_beat`, `human_creativity`, `unified_dashboard`), `candidates` (list of str), `export_format` (`json`, `csv`, `markdown`) | `uas validate-package --framework native_speaker --format json` |

### Parameter & Enum Constraints
- **`Genre` (Unrestricted Multi-Genre & Custom Fusion Freedom):** UAS supports completely open, unrestricted genre definitions and custom hybrid fusions across every global, South Asian, regional, and contemporary genre (e.g. `r_and_b`, `country`, `lok_pop_fusion`, `lo_fi`, `jazz`, `blues`, `synthwave`, `afrobeats`, `reggae`, `metal`, `sufi_rock`, `deuda`, `jhyaure`, `kawali_fusion`, etc.). Tools and CLI accept any custom string without hard enum rejection; core canonical presets (`romantic`, `sad`, `folk`, `pop`, `rock`, `indie`, `acoustic`, `classical`, `ghazal`, `cinematic`, `dance`, `hip_hop`, `experimental`, etc.) are mapped intelligently with custom genre labels preserved in all prompt packages and metadata.
- **`LanguageMode`**: `nepali`, `hindi`, `english`, `nepali_english`, `hindi_english`, `nepali_hindi`, `nepali_hindi_english`.
- **`VocalArrangementType`**: `male_solo`, `female_solo`, `duet_alternating`, `call_and_response`.
- **`ImprovementType`**: `grammar_correction`, `poetic_enhancement`, `syllable_meter_fix`, `rhyme_refinement`, `cultural_depth`, `modern_commercial_polish`.
- **Rap Subgenres (`genre` in `uas_analyze_rap_flow`)**: `boom_bap`, `hardcore`, `conscious`, `storytelling`, `battle`, `trap`, `drill`, `melodic_rap`, `desi_hiphop`, `experimental`, `old_school`, `commercial`.

---

## Prompt Templates Integration (`prompts/`)

UAS provides five specialized, production-tested prompt templates in [prompts/](file:///Users/pebiglobe/Project/Ne_Hi_En_Biling_Lyrics_Writing_Skills/.agents/skills/universal-ai-songwriter/prompts/). The agent should dynamically incorporate these templates to structure user interactions and creative deliverables:

### 1. Concept Development ([concept_prompt.md](file:///Users/pebiglobe/Project/Ne_Hi_En_Biling_Lyrics_Writing_Skills/.agents/skills/universal-ai-songwriter/prompts/concept_prompt.md))
- **When to Use:** When the user initiates a song from a raw idea, theme, or feeling without structured lyrics.
- **Workflow:**
  1. Call `uas_recommend_genres` to determine the top genres and authentic fusion potential.
  2. Load `concept_prompt.md` to generate a concise 1-sentence Central Theme, 4 culturally evocative titles, narrative perspective (1st vs 3rd person), 3 sensory imagery anchors (visual, auditory, tactile), and a 7-part structural roadmap.

### 2. Mukhada / Chorus Studio ([mukhada_prompt.md](file:///Users/pebiglobe/Project/Ne_Hi_En_Biling_Lyrics_Writing_Skills/.agents/skills/universal-ai-songwriter/prompts/mukhada_prompt.md))
- **When to Use:** When the user seeks an unforgettable chorus, hook, or refrain before writing verses.
- **Workflow:**
  1. Call `uas_mukhada_studio` to obtain deterministic algorithmic variations and syllable distributions.
  2. Load `mukhada_prompt.md` to formulate the 4 distinct creative archetypes:
     - *Variation 1: Hook-First Pop Punch* (3-5 word immediate hook, AABB bounce)
     - *Variation 2: Sugam Sangeet / Classical Soul* (Poetic Devanagari Tukbandi, melodic arch)
     - *Variation 3: Cinematic Storyteller* (Introspective inquiry, dynamic build)
     - *Variation 4: Acoustic Minimalist* (Unplugged, intimate, understated phrasing)
  3. Present each variation with exact line syllables, rhyme scheme, and vocal delivery tips.

### 3. Lyric Improvement & Polish ([improvement_prompt.md](file:///Users/pebiglobe/Project/Ne_Hi_En_Biling_Lyrics_Writing_Skills/.agents/skills/universal-ai-songwriter/prompts/improvement_prompt.md))
- **When to Use:** When the user submits draft lyrics to improve singability, flow, meter, or grammar.
- **Workflow:**
  1. Call `uas_analyze_lyrics` and `uas_improve_lyrics_tiered` (or `uas_improve_lyrics`).
  2. Load `improvement_prompt.md` and enforce the **STRICT GOLDEN RULE**: Never destroy the author's original poetic meaning, core metaphors, or emotional identity.
  3. Output the 6-point standardized improvement report: Original Lyrics, Improved Lyrics, Transparent Explanations, Syllable & Meter Comparison, Alternative Word Suggestions, and Preserved Poetic Soul verification.

### 4. Musical Poetic Translation ([translation_prompt.md](file:///Users/pebiglobe/Project/Ne_Hi_En_Biling_Lyrics_Writing_Skills/.agents/skills/universal-ai-songwriter/prompts/translation_prompt.md))
- **When to Use:** When adapting lyrics between Nepali, Hindi, and English.
- **Workflow:**
  1. Call `uas_translate_lyrics`.
  2. Load `translation_prompt.md` and enforce that translation is NEVER literal word-for-word.
  3. Format output with: Poetic & Singable Translation (preserving meter and natural end rhymes), Literal Translation (for meaning verification), Musical Adaptations Made (explaining lyrical choices), and Rhythm Preservation Score.

### 5. Suno & Udio Production Generation ([suno_udio_prompt.md](file:///Users/pebiglobe/Project/Ne_Hi_En_Biling_Lyrics_Writing_Skills/.agents/skills/universal-ai-songwriter/prompts/suno_udio_prompt.md))
- **When to Use:** When preparing finalized lyrics for generation in AI audio engines (Suno, Udio) or studio recording.
- **Workflow:**
  1. Call `uas_multi_persona_prompts` and `uas_audit_quality_control`.
  2. Load `suno_udio_prompt.md` to generate the complete production release package:
     - *Suno AI Custom Mode Control Panel:* Track Title, Style of Music Box, Exclude Styles (negative prompt), Toggles (Vocal Gender, Target Duration, Max Mode, Personalize), and Precision Sliders (Weirdness %, Style Influence %, Audio Influence %, Variety %).
     - *Clean Suno-Translated Lyrics:* Performance lyrics with technical notation (`_`, `~`, `(कण)`, `ऽ`, `[साँस]`) translated into Suno-native tags (`[Melisma]`, `[Glide]`, `[Chest Voice]`, `[Belt]`, `[Breath]`, `[Chorus]`, `[Verse 1]`) and zero unsolicited spoken lines.
     - *Udio AI Release Package:* Comma-separated tag string and clean Devanagari lyrics.
     - *Producer Cheat Sheet:* Musical Key, Scale, Tempo (BPM), Taal/Groove, Chord Voicings, and vocal dynamic arc.

---

## Adaptive Studio Production Standard (Genre-Flexible Blueprint & Songs Archive)

To deliver commercial studio-grade excellence without cookie-cutter constraints, EVERY song produced by this skill must adhere to this dynamic, song-driven production standard:

### 1. Dynamic Song- & Word-Driven Format (Dynamic Layout & Song-Specific Adaptation)
- **Unrestricted All-Genre & Custom Fusion Architecture:**
  - UAS operates with complete genre freedom, supporting any global, South Asian, regional, or cross-genre hybrid fusion (such as R&B, Country, Lok-Pop Fusion, Lo-Fi, Jazz, Blues, Synthwave, Afrobeats, Reggae, Metal, Sufi-Rock, Deuda, Jhyaure, Tamang Selo, Kauda, Bhajan-Rock, Hip-Hop × Classical, etc.).
  - UAS dynamically welcomes and adapts to any creative genre choice. The engine organically configures harmonic structures, tempos, instrumentations, vocal textures, and lyric cadences to fit any requested musical tradition or modern hybrid.
- **Organic Visual Layout & Song Structure:**
  - Each song dynamically defines its own optimal visual layout, stanza structure, verse count, and line lengths tailored to its unique musical character and emotional tone.
- **Emotion- & Word-Guided Formats:**
  - Let the **song's emotion, genre, lyrical words, and musical rhythm** naturally dictate the line length, stanza structure, tempo (BPM), meter/Taal, and presentation layout:
    - **Sugam Sangeet / Romantic Ballad / Acoustic:** Present clean, expressive stanzas (*Sthayi / मुखडा* and *Antara / अन्तरा*) with spacious, breathing, lyrical lines tailored for singing phrasing.
    - **Ghazal / Shayari-Infused Song:** Present authentic couplets (*Matla*, *Ash'aar*, *Maqta*) highlighting *Qafiya* and *Radeef* naturally.
    - **Folk / Lok Dohori / Jhyaure:** Present natural *Thego* and conversational *Tukka* call-and-response stanzas matching the folk rhythm.
    - **Pop / R&B / Fusion:** Present clean, modern song sections (*Verse*, *Pre-Chorus*, *Chorus*, *Bridge*) tailored to the groove.
    - **Hip-Hop / Rap:** Reserve bar-numbered cadence grids specifically for rap verses to enable precise rhythmic pocket and flow tracking.
- **Adaptive BPM & Meter Derivation:** Dynamically calculate and select authentic tempo (e.g. 68–78 BPM for Ghazal/Sad Ballad; 80–96 BPM for Boom-Bap Hip-Hop; 100–118 BPM for Pop/Folk-Fusion; 128–140+ BPM for Fast Rock, Trap, or Dance) and meters/Taals (*Keharwa* 8 matras, *Dadra* 6 matras, *Roopak* 7 matras, *TeenTaal* 16 matras, *Jhyaure* 6/8 folk swing, Western `4/4`, `3/4`, `6/8`).
- **Singability & Breath Rule:** Regardless of genre or tempo, calibrate line length and syllable density to the chosen BPM and meter (validated via `uas_analyze_lyrics`, `uas_analyze_rap_flow`, or `uas_vocal_safety_check`). Every phrase MUST feature natural breath windows (`[साँस]`) and clean, unhurried phrasing.
- **Tailored Analytics & Elegant Delivery:** Tailor analytical sections, notation, and vocal symbols (`docs/SYMBOL_DICTIONARY.md`) specifically to the song's genre and compositional requirements—maintaining elegant, lightweight presentation for intimate acoustic or folk songs, while providing comprehensive score and cadence grids for complex productions.

### 2. Studio-Level Production Depth (Consistent Excellence, Tailored Layout)
Every completed song must deliver complete technical and artistic depth tailored to its specific genre and mood:
1. **Production Specs Header:** Track Title, Genre & Subgenre, Adaptive BPM & Meter/Taal, Key & Scale/Raga, Chord Progression, Vocal Formation, and Target/Verified Language Ratio (`uas_validate_language_ratio`).
2. **Performance-Annotated Master Lyrics:** Formatted in the genre's natural presentation layout (clean poetic stanzas for melodic/folk/ghazal, or bar-by-bar cadence grids for rap) indicating vocal delivery/ornamentation cues (e.g. *Meend*, *Kan Swara*, *Murki*, *Belting*, *Whisper*, *Chest Voice*), and breath/ad-lib markers (`[साँस]`).
3. **3 Alternative Hook / Mukhada Variations:** Generated via `uas_mukhada_studio`, each providing a distinctly different musical feel, rhythmic bounce, or emotional angle.
4. **Rhyme, Prosody & Semantic Audit:** Real programmatic verification from `uas_audit_quality_control` (11-category audit), `uas_audit_semantic_intent` (meaning conservation), and `uas_analyze_rap_flow` (when auditing rap cadence).
5. **Melodic & Symbolic Score:** Word-to-note melody table (`uas_map_melody`) and Indian (Bhatkhande/Paluskar) or Western notation (`uas_render_notation`).

### 3. Context-Aware Music Notation & Vocal Symbol Standard
The agent must apply music notation and authentic vocal performance symbols intelligently wherever musically appropriate, ensuring notation adds genuine compositional value without forcing classical swara scores onto purely spoken-word rap verses:

1. **When to Apply Music Notation Automatically:**
   - **Always Required:** For Mukhada/Chorus hooks, melodic verses, Ghazals, Sugam Sangeet, Classical/Semi-Classical, Folk/Lok Dohori, Acoustic Ballads, vocal training/range exercises, and whenever the user asks for tune, swara, raga, sheet music, or DAW/session-musician deliverables.
   - **Targeted Use in Rap / Hip-Hop:** Apply notation specifically to the **melodic Hook/Bridge**, bassline/chord voicings, and rhythmic cadence notation—do NOT force swara pitch notation onto spoken-word rap verses unless explicitly requested.

2. **Authoritative Symbol Dictionary Reference (`docs/SYMBOL_DICTIONARY.md`):**
   - The agent MUST consult `docs/SYMBOL_DICTIONARY.md` (and `uas.notation.dictionary.UnifiedSymbolDictionary`) as the authoritative registry for all symbol definitions, notation rules, and vocal performance tags.
   - **Actively Apply Authentic Notation & Vocal Symbols** in both score sheets and performance-annotated master lyrics:
     - **Bhatkhande Sargam Symbols:** Avagraha `ऽ` and dash sustain `-` for beat continuation; Komal underline (`रे॒ ग॒ ध॒ नि॒`); Tivra stroke (`म॑`); Saptak dots (`.प` Mandra, `सां` Taar); Kan Swara grace notes (`(कण)` or `(प)ध`); Meend arch (`⌒` or `~`); classical ornaments (`[MURKI]`, `[KHATKA]`, `[GAMAK]`, `[ANDOLAN]`); and Taal markers (`X` Sam, `0` Khali, `2`, `3` Tali).
     - **Vocal Register & Technique Cues:** `[CHEST]`, `[MIX]`, `[HEAD]`, `[FALSETTO]`, `[BELT]`, `[WHISPER]`.
     - **Breath & Phrasing Markers:** `[साँस]` (Devanagari breath mark), `[QUICK BREATH]`, `[LONG BREATH]`, `[BREATH BEFORE CLIMAX]`, `[PAUSE]`.
     - **Intonation & Ornamentation Tags:** Upward scoop (`/` or `[SCOOP]`), downward fall-off (`\` or `[FALL]`), glide wave (`~`), vibrato (`[VIB]`), `[MELISMA]`, `[RIFF]`, and `[AD-LIB]`.

3. **Multi-System Notation & Vocal Ornamentation Standards (Using Native MCP Tools):**
   - **Word-Level Melody Planning:** Call `uas_map_melody` to generate the word-by-word melody direction, beat duration, and expression table for melodic sections.
   - **Devanagari Sargam Engraving:** Call `uas_render_notation` (or `uas_generate_score_package`) to render:
     - **Bhatkhande (`system: "bhatkhande"`)** or **Paluskar (`system: "paluskar"`)** Devanagari Sargam sheets (with Saptak dots `मं/सं'`, Komal underlines `रे॒/ग॒/ध॒/नि॒`, Teevra vertical ticks `म॑`, and Taal Vibhag markers `X` Sam / `0` Khali) for Nepali/Hindi vocalists and South Asian session musicians.
     - **Western Notation (`system: "western"`)** and **MusicXML 3.1 (`uas_export_musicxml`)** saved inside `Songs/<song_slug>/<song_slug>_melody.musicxml` for digital audio workstations, MuseScore, Sibelius, or Finale.
   - **Vocal Ornamentation & Safety Markers:** Embed explicit vocal ornamentation and performance markers (*Meend* glide, *Kan Swara* grace note, *Murki*, *Gamak*, *Vibrato*, and `[साँस]` breath markers) in `<song_slug>_MASTER_STUDIO.md` wherever vocal melody is scored, validated with `uas_validate_notation` and `uas_vocal_safety_check`.

### 4. Mandatory `Songs/<song_slug>/` Production Folder Rule
Whenever ANY song is written, revised, or produced, the agent MUST automatically create a dedicated folder `Songs/<song_slug>/` (using a lowercase hyphen/underscore slug of the track title, e.g. `Songs/angaar/`, `Songs/kathmandu_hustle/`) and generate the complete 4-file studio production archive inside it:
1. **`Songs/<song_slug>/<song_slug>_MASTER_STUDIO.md`**: Complete studio document containing the Production Specs, Performance-Annotated Master Lyrics, 3 Alternative Hooks, Rhyme & Prosody Analysis, UAS v2.4 Audit Scorecard, Melodic Sargam Score, and Studio Producer Mix/Vocal Chain Notes.
2. **`Songs/<song_slug>/suno_udio_release.md`**: Platform-ready generation package containing the complete Suno AI Custom Mode & Advanced Parameter Control Panel (Title, Style of Music, Exclude Styles, Vocal Gender, Target Duration, Max Mode, Personalize, Weirdness %, Style Influence %, Audio Influence %, Variety %), clean translated lyrics with bracketed cues, Udio Tag String, and Composer/Producer quick sheet.
3. **`Songs/<song_slug>/<song_slug>_chords.mid`**: DAW-ready Standard MIDI File (Format 0/1) exported via `uas_export_midi` on the track's authentic chord progression and tempo.
4. **`Songs/<song_slug>/<song_slug>_melody.musicxml`**: Professional digital score lead sheet exported via `uas_export_musicxml` with lyric-to-note bindings.

### 5. Vocal Delivery & Sung Phrasing Standard (Pure Melody & Natural Openings by Default)
- **Sung Phrasing & Melodic Delivery Priority:**
  - Default every song section (Intro, Verse, Hook, Bridge, Outro) to pure sung melody, rhythmic rap bars, or musical/instrumental cues—creating dynamic, diverse, and authentic song openings tailored to the genre.
  - Reserve `[Spoken]`, `[Male Spoken]`, `[Female Spoken]`, or spoken-word narration specifically for scenarios where the user explicitly requests voiceovers, dialogues, or narrative monologues in their prompt.
  - Focus vocal annotations on singable, rhythmic delivery cues, melodic ornamentation, and authentic performance registers.

### 6. Cross-Cultural & World Style Adaptation Standard (Dynamic Musical Derivation)
- **Universal Musical Derivation & Global Cultural Adaptation:**
  - UAS natively supports pairing Nepali, Hindi, English, or multilingual lyrics with **any world or regional musical tradition** (such as *Egyptian Maqam / Arabic Oud & Darbuka*, *Celtic Folk*, *Flamenco*, *Bossa Nova*, *Afrobeats*, *Japanese Enka*, *Country*, *R&B*, etc.).
  - When a world style is specified, the agent and engine dynamically resolve all composition parameters directly from the chosen tradition:
    - **Modal Scale & Key:** Automatically applies authentic modal intervals (e.g. *Maqam Hijaz / Phrygian Dominant* `[0, 1, 4, 5, 7, 8, 10]`, *Nahawand*, *Bayati*, *Dorian*, *Phrygian*, *In-Sen*) and selects optimal vocal keys (e.g. `D Hijaz` for Egyptian male vocals, `D Dorian` for Celtic, `E Phrygian` for Flamenco).
    - **Rhythm & Taal/Groove:** Automatically selects the tradition's authentic rhythm cycles (e.g. *Maqsum / Baladi* 4/4 `दम तक - तक दम - तक`, *Saidi*, *Celtic 6/8 Jig*, *Flamenco Compás*, *Bossa Nova Clave*, *Afrobeats Log-Drum*).
    - **Cultural Instrumentation & Production Prompt:** Automatically populates Suno/Udio style prompts, music sheets, and producer cheat sheets with authentic cultural instruments (e.g. *Oud, Darbuka (Doumbek), Qanun, Ney flute, Riq* for Egyptian music; *Uilleann pipes, Tin whistle, Bodhrán, Fiddle* for Celtic; *Flamenco guitar, Cajón, Palmas* for Flamenco; *Log drum 808s, Congas, African shakers* for Afrobeats).
    - **Singability & Meter Synergy:** Harmonizes Devanagari or English lyrical meter and vocal breath windows with the authentic rhythmic cadence of the selected world tradition.

### 7. Suno AI Custom Mode & Advanced Parameter Standard (Dynamically Calibrated Controls)
To ensure optimal audio generation fidelity and prevent AI artifacts, EVERY song's `suno_udio_release.md` (and chat output when providing Suno generation instructions) MUST include a complete **Suno AI Custom Mode & More Options Control Panel** dynamically calibrated to that specific song's genre, vocal setup, and fusion complexity:

1. **Title & Style of Music Box:**
   - Ready-to-paste song title and high-density descriptive style string (genre, cultural fusion, tempo BPM, key, authentic acoustic & modern instruments, vocal timbre, emotional atmosphere, and studio fidelity tags).
   - Must contain zero raw technical classical notation glyphs (`_`, `(कण)`, `~`, `ऽ`, `X`, `0`, `/word\`).

2. **Exclude Styles (Negative Prompt Box):**
   - Genre- and song-specific negative tags to eliminate unwanted AI artifacts, synthetic clichés, or sonic contamination:
     - **For Acoustic / Folk / Ghazal / World Ballads:** `autotune, edm drops, heavy synth, distorted bass, trap hi-hats, heavy metal screaming, muddy mix, spoken monologue, synthetic brass`
     - **For Hip-Hop / Boom-Bap / R&B:** `off-beat drums, chipmunk vocals, muddy low-end, harsh sibilance, distorted 808 clipping, acoustic folk strumming, operatic singing, unsolicited spoken dialogue`
     - **For Modern Pop / Rock / Fusion:** `lo-fi hiss, muffled vocals, robotic vocoder, discordant strings, chaotic tempo shifts, abrupt ending`

3. **More Options — Toggles & Vocal Setup:**
   - **Vocal Gender:** `Male` / `Female` / `Duet (Male & Female)` precisely matched to the song's vocal arrangement.
   - **Target Duration:** Recommended generation duration window aligned with tempo and stanza count:
     - `2:45 – 3:30` for modern Pop, Radio R&B, Upbeat Lok-Pop, Commercial Rap singles.
     - `3:30 – 4:30` for deep Ballads, Classical / Sugam Sangeet, Ghazals, Storytelling Folk, Epic Cinematic Fusions.
   - **Max Mode:**
     - `ON` (Recommended): Maximizes acoustic separation, high-fidelity instrument realism (e.g., Oud plucks, Darbuka transients, Sarangi grain, Madal resonance), complex cross-cultural fusions, and crisp Devanagari vowel articulation.
     - `OFF`: Fast draft prototyping or lightweight lo-fi ideas.
   - **Personalize:**
     - `ON`: When generating tracks tailored to the creator's saved profile, listening history, or custom vocal persona.
     - `OFF` (Recommended for pure world/traditional styles): Prevents creator profile bias from diluting authentic cultural traditions (e.g. authentic Egyptian Maqam, Nepali Mountain Folk, or classical Ragas).

4. **More Options — Precision Sliders (0% – 100%, Dynamically Tuned per Song):**
   - **Weirdness (%):**
     - `15% – 25%`: Commercial Pop, Radio Ballads, Standard Folk-Pop, Remasters (high melodic stability, predictable hooks, zero harmonic drift).
     - `30% – 45%`: Creative Cross-Cultural Fusions (e.g., Egyptian Maqam × Nepali Lok-Pop × R&B, Classical Raga × Trap, Celtic × Folk-Pop), introducing rich unexpected modal ornaments and exotic instrumental colors.
     - `50%+`: Experimental Avant-Garde / Psychedelic music only.
   - **Style Influence (%):**
     - `65% – 80%` (Recommended): Strictly enforces the requested prompt styles, cultural instruments (Oud, Sarangi, Ney, Madal), modal scales, and authentic rhythm grooves without drifting into generic Western pop presets.
     - `50% – 60%`: Looser, more fluid genre blend where AI has higher improvisational freedom.
   - **Audio Influence (%):**
     - `60% – 70%`: When extending, re-rolling, or uploading an audio stem, acoustic guitar guide track, or vocal melody demo (locks melody while refreshing production).
     - `N/A (Text-to-Audio)`: For pure text-to-music generation runs.
   - **Variety (%):**
     - `20% – 35%`: Tight, radio-consistent songs with repetitive earworm choruses, uniform verses, and cohesive groove continuity.
     - `40% – 55%`: Dynamic, progressive song structures featuring distinct verses, soaring pre-choruses, contrasting bridges, and ornate instrumental solo interludes.

5. **Clean Suno-Translated Lyrics Box:**
   - Full song lyrics with raw technical symbols (`ऽ`, `~`, `(कण)`, `/`, `\`, `[साँस]`) converted into Suno-native phonetic vowel elongations and English bracketed vocal/instrumental tags (`[Intro]`, `[Chorus]`, `[Verse 1]`, `[Bridge]`, `[Outro]`, `[Chest Voice]`, `[Mix Voice]`, `[Head Voice]`, `[Belt]`, `[Melisma]`, `[Glide]`, `[Breath]`, `[Pause]`).
   - Pure sung delivery throughout with zero unsolicited spoken dialogue lines.

---

## CLI Subcommands

```bash
# Display UAS version and system status
uas --version

# Validate multilingual language ratio across 4 methods (Word, Line, Bar, Section)
uas ratio --text "..." --method word

# Deep phonetic prosody, friction index, pronunciation risk, & breathing analysis
uas prosody --line "खाली पेट, चिसो भुइँ, कोठाभित्र निसासिएको धुवाँ" --lang nepali

# Rap flow, cadence, and multisyllabic rhyme audit
uas rap-flow --text "..." --bpm 92 --genre boom_bap

# 11-Category Quality Control Audit
uas qc --text "..." --lang nepali --bpm 92

# Syllable-matched synonym and alternative word finder
uas synonym --concept love --syllables 2 --lang nepali
```

---

## Test Verification Suite

The system is backed by a 182-test automated verification suite (`python3 -m unittest discover -s tests -v`):
- `tests/test_cli_and_mcp_integration.py`: CLI Subprocess & MCP JSON-RPC Interface Integration (20 tests)
- `tests/test_v24_validation_frameworks.py`: Human & Real-World Validation Frameworks (11 tests)
- `tests/test_v24_language_and_semantics.py`: Language Ratio & Semantic Invariant Auditing (9 tests)
- `tests/test_v24_prosody_and_musical.py`: Beat Grid, Prosody & MIDI Binary Validation (6 tests)
- `tests/test_language_accuracy_v23.py`: Pillar 1 v2.3 regression suite (6 tests)
- `tests/test_musical_accuracy_v23.py`: Pillar 2 v2.3 regression suite (5 tests)
- `tests/test_creative_quality_v23.py`: Pillar 3 v2.3 regression suite (6 tests)
- Baseline v2.1 & v2.2 test suites: 119 tests preserved with 100% pass rate.
- **Total Test Count**: **182 passing tests**, 0 failures, 0 errors in ~1.45 seconds.
