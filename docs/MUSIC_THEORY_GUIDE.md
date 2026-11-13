# Universal AI Songwriter (UAS) v2.0 — Music Theory & Composition Guide

## 1. Overview
The Universal AI Songwriter (UAS) v2.0 bridges Western functional harmony, North Indian classical raga theory, and Nepali traditional folk melodic modes into a single, cohesive compositional engine.

---

## 2. Western Music Theory Foundations

### 2.1 Notes, Chromaticism & Tuning
Standard Western equal temperament divides the octave into 12 semitones:
`C, C#, D, Eb/D#, E, F, F#, G, Ab/G#, A, Bb/A#, B`

In UAS v2.0, every note is represented internally with exact MIDI note numbers (0–127, where Middle C = C4 = 60) and calculated fundamental frequencies ($f = 440 \times 2^{(d-69)/12}\text{ Hz}$).

### 2.2 Western Scale Construction & Intervals
Scales are defined by their semitone interval patterns relative to the tonic:

| Scale Name | Semitone Intervals | Formula / Character | Emotional Character |
|---|---|---|---|
| **Major (Ionian)** | `0, 2, 4, 5, 7, 9, 11` | W-W-H-W-W-W-H | Uplifting, radiant, resolved, optimistic |
| **Natural Minor (Aeolian)** | `0, 2, 3, 5, 7, 8, 10` | W-H-W-W-H-W-W | Somber, melancholic, reflective, deep |
| **Harmonic Minor** | `0, 2, 3, 5, 7, 8, 11` | Raised 7th (augmented 2nd between 6 & 7) | Dramatic, Middle Eastern, classical tension |
| **Melodic Minor (Asc.)** | `0, 2, 3, 5, 7, 9, 11` | Raised 6th & 7th ascending | Fluid, sophisticated, jazz-inflected melancholia |
| **Major Pentatonic** | `0, 2, 4, 7, 9` | 1, 2, 3, 5, 6 | Open, organic, timeless, singable |
| **Minor Pentatonic** | `0, 3, 5, 7, 10` | 1, b3, 4, 5, b7 | Bluesy, raw, anthemic rock/folk |
| **Blues Scale** | `0, 3, 5, 6, 7, 10` | 1, b3, 4, b5, 5, b7 | Soulful, gritty, expressive tension |
| **Dorian Mode** | `0, 2, 3, 5, 7, 9, 10` | Minor with natural 6th | Hopeful sadness, Celtic/ancient lilt |
| **Mixolydian Mode** | `0, 2, 4, 5, 7, 9, 10` | Major with flat 7th | Bluesy folk, rock anthems, casual groove |

### 2.3 Diatonic Chord Progressions & Functional Harmony
Diatonic chords in major keys follow Roman numeral analysis:
- **I** (Tonic Major), **ii** (Supertonic minor), **iii** (Mediant minor), **IV** (Subdominant Major), **V / V7** (Dominant Major / 7th), **vi** (Submediant minor), **vii°** (Leading-tone diminished).

#### Advanced Harmonization Techniques:
1. **Borrowed Minor iv (`iv` in Major Key)**: Borrowed from the parallel minor (e.g., `Fm` in `C Major`). Creates an immediate sentimental, bittersweet emotional pull (widely used in Bollywood and modern Nepali pop).
2. **Suspended Chords (`sus2`, `sus4`)**: Delays harmonic resolution to build vocal anticipation.
3. **Secondary Dominants (`V/vi`, `V/IV`)**: Elevates narrative intensity before Chorus or Bridge entry.

---

## 3. Indian Classical Music (Hindustani Raga & Sargam)

### 3.1 Sargam & Swara Nomenclature
The Indian Sargam system maps relative pitches:
- **Sa** (Shadja - Tonic, invariant)
- **Re** (Rishabh - Komal `re` / Shuddha `Re`)
- **Ga** (Gandhar - Komal `ga` / Shuddha `Ga`)
- **Ma** (Madhyam - Shuddha `Ma` / Tivra `Ma'`)
- **Pa** (Pancham - Perfect Fifth, invariant)
- **Dha** (Dhaivat - Komal `dha` / Shuddha `Dha`)
- **Ni** (Nishad - Komal `ni` / Shuddha `Ni`)

### 3.2 Key Hindustani Ragas in UAS v2.0
A raga is **not** merely a scale; it is an emotional and aesthetic entity defined by movement rules:

#### 1. Raga Yaman (Kalyan Thaat)
- **Swaras**: All Shuddha except **Tivra Ma (M')**.
- **Aroha**: `N' R G M' D N S'`
- **Avaroha**: `S' N D P M' G R S`
- **Pakad (Catch Phrase)**: `N' R G, M' D N S', P M' G, R S`
- **Vadi / Samvadi**: `Ga` (King note) / `Ni` (Queen note)
- **Time / Mood**: First quarter of night (Evening). Calm, devotional, romantic, majestic serenity.

#### 2. Raga Bhairav (Bhairav Thaat)
- **Swaras**: **Komal re (r)**, **Komal dha (d)**; Shuddha Ga, Ma, Ni.
- **Aroha**: `S r G M P d N S'`
- **Avaroha**: `S' N d P M G r S`
- **Pakad**: `G M d P, d M P G, M r S` (slow oscillation on `r` and `d`).
- **Vadi / Samvadi**: `dha` / `re`
- **Time / Mood**: Daybreak / Dawn. Majestic, contemplative, deeply solemn.

#### 3. Raga Bhairavi (Bhairavi Thaat)
- **Swaras**: **Komal re, ga, dha, ni** (`r, g, d, n`).
- **Aroha**: `S r g M P d n S'`
- **Avaroha**: `S' n d P M g r S`
- **Pakad**: `M P d n d P, M g, r S`
- **Vadi / Samvadi**: `Ma` / `Sa`
- **Time / Mood**: Morning / Concluding raga of concerts. Pathos, profound separation (viraha), sweet longing.

#### 4. Raga Shivaranjani
- **Swaras**: Pentatonic structure (`S R g P D S'`).
- **Aroha**: `S R g P D S'`
- **Avaroha**: `S' D P g R S`
- **Pakad**: `g P D S', D P g R, S`
- **Vadi / Samvadi**: `Pa` / `Sa`
- **Mood**: Heartbreak, sorrow, haunting separation, poignant nostalgia.

#### 5. Raga Darbari Kanada (Asavari Thaat)
- **Swaras**: **Komal ga, dha, ni** with slow heavy oscillation (Andolan) on `ga` and `dha`.
- **Aroha**: `S R g, M P, d n S'`
- **Avaroha**: `S' d n P, M P g, M R S`
- **Pakad**: `R S, d' n' S, R g, R S`
- **Vadi / Samvadi**: `re` / `Pa`
- **Time / Mood**: Late night (Midnight). Imperial gravitas, profound sorrow, philosophical depth.

---

## 4. Nepali Melodic Traditions & Folk Modes

### 4.1 Tamang Selo Mode
- **Tonality**: Pentatonic with an open major feel (`1, 2, 3, 5, 6`).
- **Rhythmic Heartbeat**: Damphu rhythm (accented 4/4 or syncopated 2/4).
- **Phrasing**: Ascending opening leap followed by cascading descending stepwise figures.
- **Atmosphere**: Mountain breeze, infectious celebration, communal warmth.

### 4.2 Jhyaure Melodic Lilt
- **Tonality**: Major or Dorian-inflected minor with characteristic undulating 6/8 meter.
- **Rhythmic Heartbeat**: Madal triplets (`Dhin-ta-na Tin-ta-na`).
- **Phrasing**: Gentle oscillating micro-melismas around the mediant (3rd) and dominant (5th).
- **Atmosphere**: Village hillsides, seasonal festivals, romantic banter (Jhyaure geet).

### 4.3 Gandharva Sarangi Tradition
- **Tonality**: Minor / Dorian with frequent expressive slides (Meend) and microtonal inflections.
- **Phrasing**: Narrative ballads (Ghatu, Karkha) reflecting historical journeys, personal sacrifice, and mountain terrain.

---

## 5. Vocal Range & Key Selection Matrix
Selecting an inappropriate key forces the singer into vocal tension or loss of acoustic power. UAS v2.0 maps songs to exact singer tessituras:

| Voice Type | Comfortable Range | Passaggio (Bridge) | Recommended Ballad Key | Recommended Anthemic Key |
|---|---|---|---|---|
| **Bass** | `E2 – E4` | `A3 – C4` | `G Major / E Minor` | `A Major / F# Minor` |
| **Baritone** | `A2 – G4` | `C#4 – E4` | `Bb Major / G Minor` | `C Major / A Minor` |
| **Tenor** | `C3 – B4` | `E4 – G4` | `D Major / B Minor` | `E Major / C# Minor` |
| **Contralto** | `F3 – D5` | `A4 – C5` | `Eb Major / C Minor` | `F Major / D Minor` |
| **Mezzo-Soprano** | `A3 – F#5` | `C#5 – E5` | `G Major / E Minor` | `A Major / F# Minor` |
| **Soprano** | `C4 – C6` | `Eb5 – G5` | `Bb Major / G Minor` | `D Major / B Minor` |

---

## 6. Composition Workflow Checklist
1. **Define Concept & Emotion**: Identify whether the lyric demands major optimism, minor melancholia, or raga-based deep pathos.
2. **Select Scale/Raga & Key**: Match the scale to the emotion and the key to the singer's comfortable range.
3. **Plan Chord Architecture**: Sequence Roman numerals across sections, reserving emotional pivots (like borrowed `iv` or deceptive cadences) for the climax.
4. **Align Rhythm & Meter**: Match syllables to note values and meter (4/4 Keharwa, 6/8 Dadra/Jhyaure).
5. **Score Word-Level Contours**: Ensure climax lines hit the highest tessitura with open vowel formations.
