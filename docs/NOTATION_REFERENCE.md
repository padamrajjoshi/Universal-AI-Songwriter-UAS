# Universal AI Songwriter (UAS) v2.1 — Universal Music Notation Reference

## 1. Overview
Universal AI Songwriter (UAS) v2.1 introduces a multi-notation score architecture bridging Indian Classical music systems (**Bhatkhande**, **Paluskar**, **Modern Sargam**, **Roman Sargam**), **Western 5-line staff notation**, open **MusicXML 3.1**, and contemporary **Vocal Performance Notation**.

---

## 2. Supported Notation Systems Matrix

| Notation System | Profile Identifier | Primary Script / Form | Target Domain | Key Visual Identifiers |
|---|---|---|---|---|
| **Bhatkhande Notation** | `bhatkhande` | Devanagari / Unicode | Hindustani Classical, Ghazal, Sugam Sangeet | Underline for Komal (`॒`), vertical stroke for Tivra (`म॑`), dots for octaves (`.`, `˙`), Avagraha (`ऽ`) |
| **Paluskar Notation** | `paluskar` | Devanagari / Roman | Traditional Hindustani, Akhil Bharatiya Gandharva Mahavidyalaya | Downward slant (`\`) for Komal, upward slant (`/`) for Tivra, Sam marked as `1`, Khali as `+` |
| **Modern Sargam** | `modern_sargam` | Devanagari | Studio sessions, film scores, modern textbooks | Standard Devanagari Swaras (`सा रे ग म प ध नि`) with octave accents |
| **Roman Sargam** | `roman_sargam` | Latin / ASCII | Global cross-genre productions, digital DAWs | `S, r, R, g, G, M, m', P, d, D, n, N` with apostrophe (`S'`) and dot (`.P`) |
| **Western Staff** | `western` | 5-line Staff / ASCII / ABC | Western Pop, Rock, Orchestral, Musical Theater | Treble/Bass clefs (`𝄞`, `𝄢`), Accidentals (`♯`, `♭`), standard note stems, barlines |
| **MusicXML 3.1** | `musicxml` | Standardized XML Schema | Notation engraving (MuseScore, Sibelius, Finale, Dorico) | `<score-partwise>`, `<measure>`, `<pitch>`, `<notations>`, `<lyric>` |
| **Vocal Performance** | `vocal_performance` | Bracketed Tags + Text | Vocal coaching, studio tracking sessions | `[CHEST]`, `[MIX]`, `[HEAD]`, `[BELT]`, `[BREATH]`, `[MEEND]`, `[VIB]` |

---

## 3. Bidirectional Conversion Matrix

UAS v2.1 provides seamless bidirectional conversion across musical domains while preserving pitch, duration, octave, breath markers, and aligned lyrics:

```
[Lyrics + Performance Tags]
          │
          ▼
   [NotationNote] ◄───────────────► [Bhatkhande / Paluskar Sargam]
          │                                      │
          ├──────────────────────────────────────┼──────────────────┐
          ▼                                      ▼                  ▼
 [Western Pitch (C4, G#4)]             [Standard MIDI File]    [MusicXML 3.1]
```

### 3.1 Pitch Mapping Reference (Root = C4)

| Western Pitch | Semitones | Sargam Swara | Bhatkhande Devanagari | Paluskar Mark | Roman Sargam | MIDI Note | Frequency (Hz) |
|---|:---:|---|---|---|---|:---:|:---:|
| **C4** | 0 | Shadja (Sa) | सा | S | Sa / S | 60 | 261.63 |
| **C#4 / Db4** | 1 | Komal Rishabh (re) | रे॒ | \R | re / r | 61 | 277.18 |
| **D4** | 2 | Shuddha Rishabh (Re) | रे | R | Re / R | 62 | 293.66 |
| **D#4 / Eb4** | 3 | Komal Gandhar (ga) | ग॒ | \G | ga / g | 63 | 311.13 |
| **E4** | 4 | Shuddha Gandhar (Ga) | ग | G | Ga / G | 64 | 329.63 |
| **F4** | 5 | Shuddha Madhyam (Ma) | म | M | Ma / M | 65 | 349.23 |
| **F#4 / Gb4** | 6 | Tivra Madhyam (ma') | म॑ | /M | ma' / m' | 66 | 369.99 |
| **G4** | 7 | Pancham (Pa) | प | P | Pa / P | 67 | 392.00 |
| **G#4 / Ab4** | 8 | Komal Dhaivat (dha) | ध॒ | \D | dha / d | 68 | 415.30 |
| **A4** | 9 | Shuddha Dhaivat (Dha) | ध | D | Dha / D | 69 | 440.00 |
| **A#4 / Bb4** | 10 | Komal Nishad (ni) | नि॒ | \N | ni / n | 70 | 466.16 |
| **B4** | 11 | Shuddha Nishad (Ni) | नि | N | Ni / N | 71 | 493.88 |
| **C5** | 12 | Taar Shadja (Sa') | सा॑ | S\| | Sa' / S' | 72 | 523.25 |

---

## 4. The 8 Multi-Format Music Score Outputs

When a score is generated via `ScoreOrchestrator`, UAS exports 8 synchronized representations:

1. **Devanagari Sargam Sheet**: Full Bhatkhande notation with Devanagari swaras, saptak dots, vibhags, theka bols, and aligned lyrics.
2. **Roman Sargam Sheet**: Standardized Roman Sargam with Western key root context.
3. **Western Staff Sheet**: Visual multi-measure text representation with clef, pitch positions, bar lines, aligned lyrics, and dynamics.
4. **Vocal Performance Sheet**: Performer lead sheet detailing vocal registers (Chest, Mix, Head, Falsetto), diaphragmatic breath points (`[BREATH]`), and vocal ornaments.
5. **Lyric Alignment Sheet**: Tabular score mapping every word and syllable to beat location, duration in seconds, pitch, and vocal technique.
6. **Taal & Rhythm Cycle Sheet**: Rhythmic cycle matrix with Matras, Vibhags, Sam (`X`), Tali (`2, 3`), Khali (`0`), and Theka Bols.
7. **MusicXML 3.1 Document**: Valid digital score file for MuseScore, Sibelius, Finale, and Dorico.
8. **Multi-Track Standard MIDI File**: Multi-track SMF Type 1 file with melody track (including Lyric Meta Events `0x05`), chord accompaniment, and acoustic bass.

---

## 5. Pure-Python Audio Preview WAV Synthesizer

UAS v2.1 includes a pure standard library 16-bit 44.1kHz PCM WAV synthesizer (`uas.audio.synth.PurePythonAudioSynth`):
- Uses additive acoustic synthesis (fundamental sine + 2nd/3rd harmonics) with an ADSR envelope.
- Renders immediate audio previews without requiring FluidSynth, SoundFonts, or external DAWs.
- **Transparency Distinction**: Output clearly distinguishes generated symbolic MIDI (`.mid`) from synthesized acoustic reference audio (`.wav`).

---

## 6. Feature Implementation & Verification Matrix

| Subsystem / Feature | Implementation Status | Test Status | Verified Capability |
|---|:---:|:---:|---|
| **Bhatkhande Notation Parser** | **Implemented** | **Tested** | Parses Shuddha, Komal (`॒`), Tivra (`म॑`), Mandra/Taar dots, Avagraha (`ऽ`). |
| **Bhatkhande Score Renderer** | **Implemented** | **Tested** | Renders Devanagari and Roman scores with Vibhags, Sam (`X`), Khali (`0`), and aligned lyrics. |
| **Paluskar Notation Parser** | **Implemented** | **Tested** | Parses Komal (`\`), Tivra (`/`), fractional matras (`+`, `⌒`, `o`, `-`), and Sam (`1`). |
| **Paluskar Score Renderer** | **Implemented** | **Tested** | Renders Gandharva Mahavidyalaya style tabular scores with beat numbers and Khali (`+`). |
| **Modern & Roman Sargam** | **Implemented** | **Tested** | Standardized Devanagari & Roman Sargam with octave accents and lyric alignment. |
| **Taal Cycle Matrix Grid** | **Implemented** | **Tested** | Aligned matrix across Matras, Vibhags, Markers, Theka Bols, Swaras, and Words. |
| **Western Staff Visualizer** | **Implemented** | **Tested** | ASCII/Unicode staff representation with Treble/Bass clefs, key signatures, and dynamics. |
| **ABC Notation Export** | **Implemented** | **Tested** | Generates standard ABC notation strings for 3rd-party sheet viewers. |
| **MusicXML 3.1 Exporter** | **Implemented** | **Tested** | Pure-Python XML generator; valid `<score-partwise>` with pitch, durations, lyrics, notations. |
| **Modern Vocal Symbols** | **Implemented** | **Tested** | Parses and formats `[CHEST]`, `[MIX]`, `[HEAD]`, `[BELT]`, `[WHISPER]`, `[BREATH]`, `[MEEND]`, `[VIB]`. |
| **Unified Symbol Dictionary** | **Implemented** | **Tested** | Central registry with disambiguation across systems (e.g. `.` dot in Bhatkhande vs Western). |
| **Cross-Notation Converter** | **Implemented** | **Tested** | Bidirectional conversion between Lyrics, Sargam, Western, and MIDI with round-trip integrity. |
| **Score Validation Engine** | **Implemented** | **Tested** | Detects measure duration mismatches, conflicting vocal instructions, and invalid swaras. |
| **Persistent Singer Profiles** | **Implemented** | **Tested** | JSON-backed singer profiles storing comfortable ranges, tessituras, and transpositions. |
| **Multi-Track MIDI Generator** | **Implemented** | **Tested** | Standard MIDI File (SMF Format 1) with 3 tracks: Melody+Lyrics (Meta 0x05), Chords, Bass. |
| **Pure-Python WAV Synthesizer**| **Implemented** | **Tested** | Generates 16-bit 44.1kHz PCM WAV audio with ADSR acoustic envelopes (zero external libs). |
| **Vocal Safety & Health Engine**| **Implemented** | **Tested** | Detects range violations, sustained high tessitura fatigue, leaps, and breath hazards. |
