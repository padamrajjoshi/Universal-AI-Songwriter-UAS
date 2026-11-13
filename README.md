# Universal AI Songwriter (UAS) v2.2

> **Professional Language, Prosody, Rap Flow & Vocal Intelligence System**  
> *Nepali • Hindi • English • Rap Flow • Multisyllabics • Schwa Prosody • Bhatkhande • Paluskar • Western Staff • MusicXML*

[![Python](https://img.shields.io/badge/Python-3.9%20|%203.10%20|%203.11%20|%203.12%20|%203.13%20|%203.14%20|%203.15-blue.svg)](https://python.org)
[![Version](https://img.shields.io/badge/Version-2.2.0-green.svg)](docs/CHANGELOG.md)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Tests](https://img.shields.io/badge/Tests-114%20Passing-brightgreen.svg)](tests/)
[![Dependencies](https://img.shields.io/badge/Dependencies-Zero%20(Pure%20Stdlib)-success.svg)](setup.py)
[![Rap Flow](https://img.shields.io/badge/Rap%20Flow-12%20Subgenres%20Engine-red.svg)](uas/rap/)
[![QC Engine](https://img.shields.io/badge/Quality-11--Category%20Audit-blue.svg)](uas/quality/)
[![Score Engraving](https://img.shields.io/badge/Score-MusicXML%203.1%20Ready-blueviolet.svg)](uas/notation/western/)
[![Audio Preview](https://img.shields.io/badge/Audio-WAV%20Pure--Python%20Synth-orange.svg)](uas/audio/)
[![MIDI Export](https://img.shields.io/badge/MIDI-Multi--Track%20SMF%201%20Ready-purple.svg)](uas/audio/)

---

## 🌟 Executive Overview

**Universal AI Songwriter (UAS) v2.1 — Universal Music Notation & Symbol Intelligence Edition** unites literary lyricism, musical composition, vocal ergonomics, and digital score engraving into a unified multi-notation platform.

It bridges the **literary depth of a master lyricist**, the **microtonal precision of Indian Classical music (Bhatkhande & Paluskar)**, the **rigor of Western functional harmony & staff engraving (MusicXML)**, the **anatomical insight of a professional vocal coach**, and the **audio preview power of pure-Python synthesis**.

### Key Architectural Capabilities:
1. **Universal Indian Classical Notation**:
   - **Bhatkhande System**: Devanagari and Roman script with Shuddha, Komal underline (`॒`), Tivra Madhyam vertical stroke (`म॑`), Mandra/Taar Saptak dots, Avagraha sustain markers (`ऽ`), and aligned lyrics.
   - **Paluskar System**: Slanted strokes (`\`, `/`), precise fractional matra symbols (`+` for 1/4, `⌒` for 1/2, `o` for 1/8, `-` for 2), Sam marked as `1`, and Khali as `+`.
   - **Modern & Roman Sargam**: Standard studio lead sheets with octave accents.
   - **Taal Cycle Grid**: Matrix aligning Matras, Vibhags, Sam/Tali/Khali markers, Theka Bols, Swaras, and Words.
2. **Western Music Notation & MusicXML 3.1**:
   - Treble, Bass, Alto, and Tenor clefs (`𝄞`, `𝄢`, `𝄡`).
   - 15 Circle-of-Fifths Key Signatures and standard Time Signatures (4/4, 3/4, 6/8, etc.).
   - Notes, durations, dotted values, rests, ties, slurs, fermatas, and dynamics (`ppp` to `fff`).
   - **MusicXML 3.1 Generation**: Valid open score files readable by MuseScore, Sibelius, Finale, and Dorico.
   - 5-line textual staff visualizer and standard ABC notation export.
3. **Modern Vocal Performance Notation**:
   - Standard bracketed cues: `[CHEST]`, `[MIX]`, `[HEAD]`, `[FALSETTO]`, `[BELT]`, `[WHISPER]`, `[MELISMA]`, `[RIFF]`, `[BREATH]`, `[QUICK BREATH]`, `[MEEND]`, `[VIB]`, `[SCOOP]`, `[FALL]`.
   - Automatic extraction of clean lyrics and detection of vowel extensions (`—`).
4. **Unified Symbol Dictionary & Disambiguation**:
   - Central authoritative registry storing symbols with linguistic, acoustic, duration, pitch, and validation rules.
   - Disambiguation engine resolving context-dependent symbols (e.g. `.` dot in Bhatkhande vs. Western).
5. **Bidirectional Cross-Notation Conversion**:
   - Lossless conversion across Lyrics $\leftrightarrow$ Sargam $\leftrightarrow$ Western Pitch $\leftrightarrow$ MIDI notes.
6. **Score Validation Engine**:
   - Detects measure duration mismatches, conflicting vocal techniques (e.g. `[WHISPER]` + `[BELT]`), unmatched tie pitch mismatches, and invalid Komal swaras on Achala notes (Sa, Pa).
7. **Persistent Singer Voice Profile System**:
   - File-backed JSON profiles tracking individual tested ranges, comfortable tessituras, preferred keys, and performance limitations without gender-based assumptions.
8. **Multi-Track MIDI & Pure-Python Audio WAV Synthesizer**:
   - SMF Format 1 multi-track MIDI with Melody (Lyric Meta Events `0x05`), Chords, and Bass.
   - 16-bit 44.1kHz PCM WAV synthesizer using acoustic ADSR envelopes (zero external C-libraries).
9. **Vocal Safety & Health Engine**:
   - Real anatomical safety checks for pitch range violations, sustained high tessitura fatigue, abrupt register leaps, and breath recovery hazards, providing actionable safer alternatives and medical notices.
10. **Advanced Rap Flow & Rhyme Subsystem (v2.2)**:
   - 12 Hip-Hop subgenres (Boom Bap, Hardcore, Conscious, Storytelling, Battle, Trap, Drill, Melodic Rap, Desi Hip-Hop, Experimental, Old School, Modern Commercial).
   - Cadence pocket analysis (16th-note swing, straight 8ths, triplet bounce, double-time burst, half-time crawl).
   - Multisyllabic rhyme schemes (2-4 rhyming syllables), compound rhymes, and internal rhyme chains.
11. **Advanced Prosody & Schwa Deletion Engine (v2.2)**:
   - Distinguishes written Aksharas from spoken syllables with Hindi medial schwa deletion (*करना* -> `kar-naa` [2 syl]) and colloquial/rap terminal schwa deletion.
   - Consonant cluster friction index (0-100) and tongue-twister detection.
   - Syllable-matched synonym finder for metric fitting.
12. **Multi-Criteria Language Ratio Validator (v2.2)**:
   - Discloses exact methodology across Word, Line, Bar (4/4 musical grid), and Section methods.
   - Flags shared ambiguous vocabulary (*सपना, रात, दिल, मन, घर, नाम*).
13. **3-Tier Meaning Preservation Engine (v2.2)**:
   - Light Polish, Professional Refinement, and Creative Rewrite with semantic similarity tracking.
14. **Unified 11-Category Quality Control Engine (v2.2)**:
   - Evaluates: Language Naturalness, Poetic Quality, Meaning, Rhyme, Prosody, Flow, Pronunciation, Singability, Structure, Originality, Production Readiness with PASS/WARNING/FAIL statuses.

---

## 📊 Feature Implementation & Verification Matrix

| Subsystem / Feature | Implementation Status | Test Status | Verified Capability |
|---|:---:|:---:|---|
| **Multi-Criteria Language Ratio** | **Implemented** | **Tested** | 4-way calculation (Word, Line, Bar, Section) with ambiguous token disclosure. |
| **Romanized Script Engine** | **Implemented** | **Tested** | Direct syllable counting & language detection for Roman Nepali and Roman Hindi. |
| **Grammar Agreement Validator** | **Implemented** | **Tested** | Detects Nepali verb mismatches (*म गयो*) and Hindi gender clashes (*रात आया*). |
| **Advanced Prosody & Schwa** | **Implemented** | **Tested** | Spoken schwa deletion, friction index (0-100), and pronunciation ambiguity flags. |
| **Syllable-Matched Synonyms** | **Implemented** | **Tested** | Suggests meaning-preserving synonyms categorized by exact syllable count (1-4). |
| **12-Genre Rap Flow Engine** | **Implemented** | **Tested** | Analyzes cadence pocket, syllables/beat, triplet candidates, and pickup syllables. |
| **Multisyllabic Rap Rhymes** | **Implemented** | **Tested** | Detects 2-4 syllable rhyme schemes, internal rhyme chains, and flags forced rhymes. |
| **Rap Performance Director** | **Implemented** | **Tested** | Assigns intensity tags, emphasis words, contextual ad-libs, and breath cues. |
| **3-Tier Meaning Preservation** | **Implemented** | **Tested** | Light Polish, Professional Refinement, and Creative Rewrite with delta similarity. |
| **Vocal Singability (6 Personas)** | **Implemented** | **Tested** | Friction evaluation across Male, Female, Duet, Solo, Rap, and Choir personas. |
| **Quantitative Hook Intelligence** | **Implemented** | **Tested** | Evaluates catchiness, simplicity, impact, repetition, and singability metrics. |
| **11-Category QC Engine** | **Implemented** | **Tested** | Comprehensive audit across 11 professional dimensions with PASS/WARNING/FAIL. |
| **Bhatkhande Notation Parser** | **Implemented** | **Tested** | Parses Shuddha, Komal (`॒`), Tivra (`म॑`), Mandra/Taar dots, Avagraha (`ऽ`). |
| **Bhatkhande Score Renderer** | **Implemented** | **Tested** | Renders Devanagari and Roman scores with Vibhags, Sam (`X`), Khali (`0`), and lyrics. |
| **Paluskar Notation Engine** | **Implemented** | **Tested** | Parses and renders slanted strokes (`\`, `/`), fractional matras, and Sam (`1`). |
| **Modern & Roman Sargam** | **Implemented** | **Tested** | Standardized Devanagari & Roman Sargam with octave accents and lyric alignment. |
| **Taal Cycle Matrix Grid** | **Implemented** | **Tested** | Aligned matrix across Matras, Vibhags, Markers, Theka Bols, Swaras, and Words. |
| **Western Staff & MusicXML 3.1** | **Implemented** | **Tested** | Treble/Bass clefs, 15 key signatures, valid MusicXML 3.1 `score-partwise` export. |
| **Modern Vocal Symbols** | **Implemented** | **Tested** | Parses and formats `[CHEST]`, `[MIX]`, `[HEAD]`, `[BELT]`, `[WHISPER]`, `[BREATH]`, `[MEEND]`. |
| **Unified Symbol Dictionary** | **Implemented** | **Tested** | Central registry with context disambiguation (e.g. `.` dot in Bhatkhande vs Western). |
| **Persistent Singer Profiles** | **Implemented** | **Tested** | JSON-backed singer profiles storing comfortable ranges, tessituras, and transpositions. |
| **Multi-Track MIDI & WAV Synth** | **Implemented** | **Tested** | SMF Format 1 multi-track MIDI + pure-Python 16-bit 44.1kHz PCM WAV synthesizer. |
| **Vocal Safety & Health Engine** | **Implemented** | **Tested** | Detects range violations, sustained high tessitura fatigue, leaps, and breath hazards. |

---

## ⚡ Quickstart & CLI Commands

```bash
# Clone the repository
git clone https://github.com/pebiglobe/Universal-AI-Songwriter.git
cd Universal-AI-Songwriter

# Run full automated test suite (114 tests)
python3 -m unittest discover -s tests -v
```

### Direct CLI Launcher (`bin/uas`)

```bash
# 1. Multi-Criteria Language Ratio Validation (Word, Line, Bar, Section)
./bin/uas ratio --text "खाली पेट चिसो भुइँ कोठाभित्र धुवाँ\nपीठ में खंजर घोपा था" --method line

# 2. Advanced Phonetic Prosody & Schwa Deletion Analysis
./bin/uas prosody --line "खाली पेट, चिसो भुइँ, कोठाभित्र निसासिएको धुवाँ" --lang nepali

# 3. Rap Flow Cadence, Pocket & Multisyllabic Rhyme Audit
./bin/uas rap-flow --text "Verse lines..." --bpm 92 --genre boom_bap

# 4. Unified 11-Category Quality Control Audit (PASS / WARNING / FAIL)
./bin/uas qc --text "Full song lyrics..." --bpm 92 --genre boom_bap

# 5. Syllable-Matched Meaning-Preserving Synonym Finder
./bin/uas synonym --concept love --syllables 2 --lang nepali

# 6. Render lyrics into Bhatkhande Devanagari Notation
./bin/uas notation --line "तिम्रो मायाले मलाई ब्युँझायो" --notes "Sa Re Ga Ma" --system bhatkhande

# 7. Render lyrics into Paluskar Notation
./bin/uas notation --line "तिम्रो मायाले मलाई ब्युँझायो" --notes "Sa re Ga ma'" --system paluskar

# 8. Generate Complete 8-Sheet Score Package + MusicXML
./bin/uas score --title "Juneli Maya" --line "तिमी नै मेरो माया" --notes "Sa Re Ga Ma" --key C --musicxml score.musicxml

# 9. Manage Persistent Singer Voice Profiles
./bin/uas singer --id singer_priya --name "Priya Gurung" --low A3 --high F#5
./bin/uas singer --list

# 10. Generate Melody Preview (Multi-track MIDI + Pure-Python WAV audio)
./bin/uas preview --notes "C4:1.0,E4:1.0,G4:1.0,C5:2.0" --output /tmp/my_song --bpm 90
```

---

## 🤖 Model Context Protocol (MCP) Server

Launch the built-in stdio JSON-RPC MCP server:
```bash
python3 -m uas.plugins.mcp.server
```

Supported MCP tools in v2.2:
- `uas_validate_language_ratio` *(v2.2)*
- `uas_analyze_rap_flow` *(v2.2)*
- `uas_audit_quality_control` *(v2.2)*
- `uas_improve_lyrics_tiered` *(v2.2)*
- `uas_write_song`
- `uas_mukhada_studio`
- `uas_analyze_lyrics`
- `uas_improve_lyrics`
- `uas_translate_lyrics`
- `uas_recommend_genres`
- `uas_map_melody`
- `uas_generate_music_direction_sheet`
- `uas_multi_persona_prompts`
- `uas_export_midi`
- `uas_render_notation`
- `uas_generate_score_package`
- `uas_validate_notation`
- `uas_export_musicxml`
- `uas_singer_profile`
- `uas_vocal_safety_check`
- `uas_render_notation`
- `uas_generate_score_package`
- `uas_validate_notation`
- `uas_export_musicxml`
- `uas_singer_profile`
- `uas_vocal_safety_check`

---

## 🧪 Comprehensive Automated Testing

The automated test suite in `tests/` verifies all linguistic, prosodic, melodic, vocal, harmonic, notation, and audio synthesis capabilities:

```bash
python3 -m unittest discover -s tests -v
```

**92 test cases run in ~0.07 seconds with a 100% pass rate.**

---

## 📜 Documentation Index

- [Notation Reference Manual](docs/NOTATION_REFERENCE.md)
- [Unified Symbol Dictionary](docs/SYMBOL_DICTIONARY.md)
- [Bhatkhande Notation Guide](docs/BHATKHANDE_GUIDE.md)
- [Paluskar Notation Guide](docs/PALUSKAR_GUIDE.md)
- [Western Notation & MusicXML Guide](docs/WESTERN_NOTATION_GUIDE.md)
- [Vocal Performance Symbols Guide](docs/VOCAL_SYMBOL_GUIDE.md)
- [Music Theory Guide](docs/MUSIC_THEORY_GUIDE.md)
- [Vocal Technique Guide](docs/VOCAL_TECHNIQUE_GUIDE.md)
- [Genre & Style Guide](docs/GENRE_GUIDE.md)
- [Composition & Melodic Architecture Guide](docs/COMPOSITION_GUIDE.md)
- [Music Production & Mixing Guide](docs/MUSIC_PRODUCTION_GUIDE.md)
- [Vocal Performance & Ornamentation Guide](docs/VOCAL_PERFORMANCE_GUIDE.md)
- [Architecture & System Design](docs/ARCHITECTURE.md)
- [User Guide](docs/USER_GUIDE.md)
- [Developer Guide](docs/DEVELOPER_GUIDE.md)
- [Changelog](docs/CHANGELOG.md)
- [License (MIT)](LICENSE)

---

## ⚖️ Copyright, Originality & Responsible AI Notice

Universal AI Songwriter is engineered to generate 100% original lyrics and scores. It does not reproduce copyrighted song lyrics or clone living artists' proprietary musical works. Synthesized audio previews are generated algorithmically for pitch reference and clearly distinguished from human vocal performances. Vocal safety analysis offers physiological vocal ergonomics guidance and does not provide clinical medical diagnoses.

---

*Crafted with passion for music, language, and the global songwriting community.*
