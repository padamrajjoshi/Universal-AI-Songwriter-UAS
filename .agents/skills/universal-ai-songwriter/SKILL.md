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
| **Export Standard MIDI (.mid)** | `uas_export_midi` | `chords` (str, e.g. "C,G,Am,F"), `output_path` (str), `bpm` (int) | `uas midi --chords "C,G,Am,F" --out output.mid --bpm 90` |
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
- **`Genre`**: Strictly use lowercase snake_case values: `romantic`, `sad`, `heartbreak`, `love`, `separation`, `emotional`, `inspirational`, `motivational`, `devotional`, `spiritual`, `folk`, `pop`, `rock`, `indie`, `acoustic`, `classical`, `ghazal`, `cinematic`, `dance`, `rap`, `hip_hop`, `experimental`.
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
  2. Load `suno_udio_prompt.md` to generate the four-part release package:
     - *Clean Lyrics Block:* Marked strictly with clean structural headings (`[Chorus / मुखडा]`, `[Verse 1 / अंतरा]`, `[Bridge]`).
     - *Suno/Udio Prompt String:* Concise prompt text for the "Style of Music" box (genre, instrumentation, vocal tone, BPM, emotional atmosphere).
     - *Performance Cue Lyrics:* Embedded bracketed cues (`[Male Lead]`, `[Female Harmony]`, `[Instrumental Drop]`, `[Fade Out]`).
     - *Producer Cheat Sheet:* Musical Key, Scale, Tempo (BPM), Taal/Groove, and vocal dynamic arc.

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

The system is backed by a 162-test automated verification suite (`python3 -m unittest discover -s tests -v`):
- `tests/test_v24_validation_frameworks.py`: Human & Real-World Validation Frameworks (11 tests)
- `tests/test_v24_language_and_semantics.py`: Language Ratio & Semantic Invariant Auditing (9 tests)
- `tests/test_v24_prosody_and_musical.py`: Beat Grid, Prosody & MIDI Binary Validation (6 tests)
- `tests/test_language_accuracy_v23.py`: Pillar 1 v2.3 regression suite (6 tests)
- `tests/test_musical_accuracy_v23.py`: Pillar 2 v2.3 regression suite (5 tests)
- `tests/test_creative_quality_v23.py`: Pillar 3 v2.3 regression suite (6 tests)
- Baseline v2.1 & v2.2 test suites: 119 tests preserved with 100% pass rate.
- **Total Test Count**: **162 passing tests**, 0 failures, 0 errors in ~0.12 seconds.
