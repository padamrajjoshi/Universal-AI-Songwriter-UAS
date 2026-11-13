# Universal AI Songwriter (UAS) v2.0 — Complete User Guide

A complete guide for lyricists, music composers, vocalists, audio engineers, and AI creators using Universal AI Songwriter v2.0.

---

## 1. Quick Start Workflows

### 1.1 Write a Complete Original Song
```bash
uas write --idea "A reunion between childhood friends in Pokhara" --lang nepali --genre folk --vocal duet_alternating
```

**Output Formats Supported:**
- Default formatted text (`-f text`)
- Suno / Udio ready prompt & lyrics (`-f suno`)
- Markdown document (`-f markdown`)
- JSON payload (`-f json`)

Example for Suno/Udio generation:
```bash
uas write --idea "Late night drive in Mumbai rain" --lang hindi --genre pop --format suno
```

---

## 2. Using the Mukhada Creation Studio

The Mukhada is the heart of any South Asian or commercial song. UAS generates 4 distinct variations for you to explore:
```bash
uas mukhada --concept "Unconditional love across mountains" --lang nepali --genre romantic
```

Output includes:
1. **Hook-First Pop Punch**: Instant, catchy 1st-bar hook.
2. **Sugam Sangeet / Classical Soul**: Nuanced literary imagery with authentic cultural metaphors.
3. **Cinematic Storyteller / Questioning Ballad**: Dramatic inquiry that pulls the listener in.
4. **Acoustic Minimalist**: Intimate, conversational phrasing for unplugged performance.

Each variation gives line-by-line syllable counts, matras, rhyme schemes, and vocal tips!

---

## 3. Genre Intelligence & Recommendation

When starting from an emotional concept or lyric, UAS analyzes vocabulary and emotional stakes to recommend the best musical style:
```bash
uas genres --concept "Solitary traveler walking through rain in Kathmandu" --lang nepali
```

Output includes:
- **Top 5 Suitable Genres** with detailed rationale.
- **Primary Genre Recommendation**.
- **Cross-Genre Fusion Options** (e.g., *Nepali Folk + Modern Pop*, *Nepali Acoustic + Indie*).
- **Incompatible Genre Warnings** explaining what musical choices would damage the emotional authenticity.

---

## 4. Word-Level Melodic Scoring & Vowel Stretching

Generate an exact word-by-word melody direction score with tempo-locked millisecond durations and vocal expression tags:
```bash
uas melody --line "तिम्रो मायाले मलाई ब्युँझायो" --bpm 85
```

**Markdown Table Output:**
- Word / Token (with vowel stretching like `मा— या`).
- Melodic Direction (`Ascending`, `Descending`, `Arch`, `Leap Up`).
- Beat Value (`Quarter Note`, `Half Note`, etc.).
- Duration in Seconds (`0.706 s`).
- Performance Expression (`Warm & intimate`, `Chest voice`).
- Vocal Ornament / Stretch (`Meend`, `Murki`, `Vowel Stretch`).

---

## 5. Generating 30-Point Music Direction Sheets

Export a comprehensive, studio-grade 30-Point Music Direction Report for arrangers, session players, and recording engineers:
```bash
uas sheet --idea "Himalayan heartbreak and autumn leaves" --lang nepali --genre "Adhunik Nepali" --voice Tenor
```

The report provides:
1. Exact song identity, tempo, time signature, and Taal.
2. Western Key and Indian Raga mapping (Aroha, Avaroha, Pakad, Vadi, Samvadi).
3. Sectional chord progression breakdown (Intro, Verse, Chorus, Bridge, Outro).
4. Vocal registration (Chest, Mix, Head, Falsetto) across sections.
5. Vowel modification and diaphragmatic breath placement.
6. Recommended microphones, gain staging, and 8-step vocal mixing chain.
7. Streaming loudness targets (-14 LUFS Spotify, -16 LUFS Apple Music).

---

## 6. Multi-Persona AI & Studio Prompts

Generate 5 distinct production prompts tailored for specific workflows:
```bash
uas prompts --idea "Midnight memories in Delhi" --genre "Bollywood Romantic"
```

Generates:
1. **Suno Prompt**: Character-optimized stylistic tags, negative prompts, and structural bracket cues.
2. **Udio Prompt**: Atmospheric descriptors and dynamic arrangement cues.
3. **Music Composer Prompt**: Chords, modal shifts, rhythmic feel, and melodic arches.
4. **Vocal Producer Prompt**: Mic choices, proximity effect, vocal comping, and 8-step mix chain.
5. **Lead Vocalist Prompt**: Emotional mindset, phrasing, vowel modification, and ornament placement.

---

## 7. Pure-Python Standard MIDI File Export

Export chord progressions directly to a Standard MIDI File (SMF Type 0) that opens in any DAW (Logic, Ableton, FL Studio, Pro Tools) with zero external dependencies:
```bash
uas midi --chords "C,Am,F,G" --bpm 90 --output chords.mid
```

---

## 8. The 10 Interactive Modes (Mode A through Mode J)

Execute any of the 10 interactive production workflows:
```bash
uas workflow --mode <MODE_LETTER> --input "<YOUR_INPUT>"
```

| Mode | Name | How to Use |
|:---:|:---|:---|
| **Mode A** | **Full Song Package** | Provide a seed idea $\rightarrow$ receive complete lyrics, composition sheet, and production cues. |
| **Mode B** | **Lyrics First $\rightarrow$ Music Next** | Provide existing lyrics $\rightarrow$ receive optimal genre, key, chord progression, tempo, and vocal register plan. |
| **Mode C** | **Music First $\rightarrow$ Lyrics Next** | Provide musical constraints (e.g. `120 BPM, 6/8 Dadra, E Minor`) $\rightarrow$ receive lyrics precisely metered to the groove. |
| **Mode D** | **Vocal Performance Coaching** | Provide lyrics $\rightarrow$ receive section registration, breath markings (`[BREATH]`), vowel shifts, and ornament notes. |
| **Mode E** | **Mukhada & Hook Workshop** | Provide a concept $\rightarrow$ receive 4 differentiated melodic hooks with Sargam directions. |
| **Mode F** | **Melody Direction & Word Scoring** | Provide a lyrical line $\rightarrow$ receive word-level melody contours and note durations. |
| **Mode G** | **Music Production & Arrangement** | Provide a song outline $\rightarrow$ receive instrumentation frequency map and 8-step mix chain. |
| **Mode H** | **AI Music Prompt Generator** | Provide concept and genre $\rightarrow$ receive 5 multi-persona production prompts. |
| **Mode I** | **Genre Transformation** | Provide lyrics and target genre $\rightarrow$ receive a rewritten version adapted to the new style. |
| **Mode J** | **MIDI & Audio Export** | Provide chords and tempo $\rightarrow$ receive an exported `.mid` file for immediate DAW import. |

---

## 9. Lyric Improvement Studio

Refine and polish your own lyrics while strictly protecting your original message:
```bash
uas improve --text "म तिमीलाइ धेरै माया गर्छु\nतिम्रो साथ म कहिल्यै छोड्दिन" --lang nepali --types grammar,vocabulary,poetic,rhyming
```

**Available Improvement Types:**
- `grammar_correction`: Fixes typos and grammatical agreements.
- `vocabulary_improvement`: Replaces generic words with expressive poetic terms.
- `poetic_enhancement`: Infuses sensory imagery (visual, auditory, tactile).
- `emotional_enhancement`: Deepens emotional stakes and resonance.
- `rhyming_improvement`: Tightens end rhymes (Tukbandi / Qafiya).
- `rhythm_correction`: Balances meter across lines.
- `syllable_matching`: Equalizes syllable counts between paired couplets.
- `pronunciation_improvement`: Cleans up difficult consonant clusters.
- `professional_refinement`: Complete professional polish.
- `complete_restructuring`: Reorganizes stanzas into Verse/Chorus format.

---

## 10. Poetic and Musical Translation

Translate lyrics musically across Nepali, Hindi, and English without losing meter or singability:
```bash
uas translate --text "मेरो मनको बाँसुरीमा तिम्रो मीठो भाका" --from-lang nepali --to-lang english
```

UAS adapts cultural idioms and maintains rhythmic flow, reporting a transparent **Rhythm Preservation Score**.

---

## 11. Analyzing Existing Lyrics

Run comprehensive prosody, matra, rhyme, and singability diagnostics on any lyrics:
```bash
uas analyze --file my_lyrics.txt --lang hindi
```

Returns a full breakdown of:
- Average syllables and variance.
- Rhyme scheme and detected pairs.
- Articulation hurdles at fast tempos (120+ BPM).
- Sensory imagery scores.
- Taal and bar compatibility.

---

## 12. Universal Music Notation & Score Formatting

Render any lyrical line or melodic phrase into your choice of classical or Western notation systems:
```bash
# Bhatkhande Devanagari Notation
uas notation --line "तिम्रो मायाले मलाई ब्युँझायो" --notes "Sa Re Ga Ma" --system bhatkhande

# Paluskar Notation
uas notation --line "तिम्रो मायाले मलाई ब्युँझायो" --notes "Sa re Ga ma'" --system paluskar

# Modern Devanagari Sargam
uas notation --line "तिम्रो मायाले मलाई ब्युँझायो" --notes "Sa Re Ga Ma" --system modern

# Western Staff Notation
uas notation --line "तिम्रो मायाले मलाई ब्युँझायो" --notes "C4 D4 E4 F4" --system western
```

---

## 13. Complete 8-Sheet Music Score & MusicXML Export

Generate an exhaustive score package across 8 synchronized representations and export directly to MusicXML:
```bash
uas score --title "Juneli Maya" --line "तिमी नै मेरो माया" --notes "Sa Re Ga Ma" --key C --bpm 90 --taal Keharwa --musicxml score.musicxml
```

Generates:
1. Devanagari Sargam Sheet (Bhatkhande)
2. Roman Sargam Sheet
3. Western Staff Sheet
4. Vocal Performance Sheet (cues & registers)
5. Lyric Alignment Sheet (seconds & beats)
6. Taal & Rhythm Cycle Matrix (bols & matras)
7. Valid MusicXML 3.1 file (ready for MuseScore, Sibelius, Finale)
8. Score validation diagnostics

---

## 14. Score Validation & Error Detection

Scan any score or lyrical line for measure duration mismatches, conflicting vocal techniques, and pitch boundaries:
```bash
uas validate-notation --line "[WHISPER] [BELT] Scream loud" --notes "Sa Re Ga Ma"
```

Output highlights:
- Specific measure/note error location.
- Detailed explanation of why the instructions conflict.
- Concrete, actionable suggested corrections.

---

## 15. Managing Persistent Singer Voice Profiles

Track and manage individual singer vocal ranges, preferred keys, registers, and performance limitations:
```bash
# Register a singer profile
uas singer --id singer_priya --name "Priya Gurung" --low A3 --high F#5

# List all registered singers
uas singer --list

# Inspect an existing profile
uas singer --id singer_priya
```

---

## 16. Generating Audio & Melody Previews

Generate both a multi-track Standard MIDI File (`.mid`) and a synthesized 16-bit 44.1kHz PCM WAV audio file (`.wav`) using the pure-Python synthesizer:
```bash
uas preview --notes "C4:1.0,E4:1.0,G4:1.0,C5:2.0" --output /tmp/song_preview --bpm 90
```
