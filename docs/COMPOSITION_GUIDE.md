# Universal AI Songwriter (UAS) v2.0 — Composition & Melodic Architecture Guide

## 1. Overview
The Composition Engine in UAS v2.0 elevates songwriting beyond static text. It enables composers, producers, and arrangers to score word-level melodic contours, precise note durations, vocal vowel elongation, and harmonic structures.

---

## 2. Word-Level Melodic Scoring

In traditional song transcription, lyricists often struggle to communicate melodic intent to arrangers. UAS v2.0 solves this by generating **Word-Level Melodic Direction Sheets**:

| Column Name | Meaning / Function | Examples |
|---|---|---|
| **Word** | The sung lyrical token (with vowel extensions if sustained) | `तिम्रो`, `मा— या`, `shadows` |
| **Melodic Direction** | The directional contour of the melody over that word | `Ascending`, `Descending`, `Stationary`, `Arch (Up-Down)`, `Leap Up` |
| **Beats** | Number of quarter-note beats allocated to this word | `1.0 beat (Quarter Note)`, `2.0 beats (Half Note)` |
| **Duration (Sec)** | Exact acoustic duration in seconds at song tempo | `0.706 s` (at 85 BPM) |
| **Performance Expression** | Dynamic, emotional, and timbral vocal instruction | `Warm & intimate (Chest voice)`, `Bright & soaring (Head voice)` |
| **Vocal Ornament / Stretch** | Prescribed vocal technique or vowel elongation | `Meend (Smooth Slide)`, `Murki`, `Vowel Stretch [a:]` |

### 2.1 The Melodic Contour Archetypes
1. **Ascending Contour**: Builds tension, creates anticipation, signals emotional awakening or questioning. Ideal for Pre-Chorus and second-line Mukhada phrases.
2. **Descending Contour**: Provides emotional resolution, resignation, peaceful closure, or sorrowful collapse. Ideal for verse endings and song outros.
3. **Arch (Ascend $\rightarrow$ Peak $\rightarrow$ Descend)**: The classic melodic shape found in timeless hooks and memorable choruses. Catches the ear with a peak note before grounding back on the root or fifth.
4. **Stationary / Monotone Rhythmic Recitation**: Anchors rhythmic groove and conversational storytelling. Used in verse storytelling and rap/hip-hop cadences.
5. **Leap Up (Octave or 5th/6th Interval)**: Dramatic, passionate exclamation. Best used sparingly on the primary emotional keyword of the Chorus.

---

## 3. Word Stretching Intelligence (Vowel vs. Consonant Rules)

### 3.1 The Cardinal Rule of Singability
> **Vowels carry the tone and melody; consonants articulate the rhythm and meaning.**

Untrained writers frequently attempt to stretch consonants (e.g., writing `ररररमाउनु` or `mmmaking`). In phonetics and vocal physics:
- Plosives (`/p/`, `/b/`, `/t/`, `/d/`, `/k/`, `/g/`) **cannot** be sustained without stopping sound.
- Fricatives (`/s/`, `/f/`, `/sh/`) create harsh sibilance and wind noise on a microphone if held.
- Nasals (`/m/`, `/n/`) can be hummed, but lose lyric clarity and vocal formant power if over-extended.

### 3.2 Proper Vowel Elongation Syntax
In UAS v2.0, prolonged words are formatted using Devanagari avagraha / em-dash notation or English hyphenated syllables:

```text
CORRECT:
Nepali:  माया  ->  मा— या (Maaa-ya) or तिमी  ->  तिमी—— (Timi-ee)
Hindi:   दीवाना ->  दी— वा— ना (Dee-waa-na)
English: Forever ->  For-e— ver

INCORRECT:
Nepali:  म्म्म्माया (Stretches consonant 'm')
English: Ffffforever (Stretches unvoiced fricative 'f')
```

---

## 4. Sectional Chord Progression Architecture

A song’s harmonic rhythm controls emotional energy. UAS v2.0 plans progressions section by section:

```
[INTRO] -> [VERSE 1] -> [PRE-CHORUS] -> [CHORUS / MUKHADA] -> [INTERLUDE]
  -> [VERSE 2 / ANTARA] -> [CHORUS] -> [BRIDGE] -> [CLIMAX CHORUS] -> [OUTRO]
```

### 4.1 Emotional Functions of Each Section
- **Intro**: Establishes tonal center, tempo, and atmospheric mood.
  * *Typical Progression*: `I - vi - IV - V` or ambient tonic pedal `I(add9)`.
- **Verse 1**: Introduces the lyrical setting and narrative perspective. Low to moderate tension.
  * *Typical Progression*: `I - vi - ii - V` or `vi - IV - I - V` (introspective minor start).
- **Pre-Chorus**: Accelerates harmonic rhythm, ascends melodically, and introduces chromatic or suspended chords (`sus4`, `ii`, `V`) to create tension demanding resolution.
- **Chorus / Mukhada**: Harmonic release and anthemic payoff. Uses strong root movements (`I - V - vi - IV`).
- **Bridge**: Harmonic shift. Moves to a contrasting key area (relative minor, IV chord, or modal interchange) to offer a fresh perspective.
- **Outro**: Cadential resolution (`IV - iv - I` or fade out on tonic loop).

---

## 5. Emotional Intensity Curve (0–100%)

The emotional trajectory across a 3.5-minute production:

```text
Intensity (%)
 100 |                                       * (Climax Belt)
  90 |                                    * *
  80 |               * * (Chorus 1)     *     * * (Chorus 2 / Outro)
  70 |             *                  *
  60 |           * (Pre-Chorus)      * (Bridge)
  50 |
  40 |       * * (Verse 1)        * * (Verse 2)
  30 |
  20 |   * * (Intro)                                    * * (Fade)
   0 +------------------------------------------------------------> Time
```

1. **Intro (20%)**: Atmospheric, establishes the key and tonal space.
2. **Verse 1 (40%)**: Conversational, grounded, chest-voice dominant.
3. **Pre-Chorus (65%)**: Ascending pitch, increased rhythmic density, chest-mix transition.
4. **Chorus 1 (85%)**: Soaring head/mix resonance, full instrumentation, singalong hook.
5. **Verse 2 (45%)**: Retains groove while resetting dynamic space for lyrical development.
6. **Bridge (75% $\rightarrow$ 95%)**: Philosophical turning point; vocal dynamics soar toward the apex.
7. **Climax Chorus (100%)**: Maximum vocal power, drum fills, full frequency spectrum.
8. **Outro (30% $\rightarrow$ 0%)**: Emotional resolution, dying echoes, contemplative closure.
