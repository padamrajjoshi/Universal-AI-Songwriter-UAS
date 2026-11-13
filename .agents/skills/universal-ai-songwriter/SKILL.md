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
