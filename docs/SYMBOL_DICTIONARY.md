# Universal AI Songwriter (UAS) v2.1 — Unified Symbol Dictionary

## 1. Overview
The Unified Symbol Dictionary (`uas.notation.dictionary.UnifiedSymbolDictionary`) serves as the central authoritative registry for musical, prosodic, and vocal performance symbols across South Asian classical traditions, Western staff notation, and modern vocal recording workflows.

---

## 2. Complete Symbol Registry

### 2.1 Indian Classical Symbols (Bhatkhande & Paluskar)

| Symbol | Official Name | System | Musical Meaning | Pitch Impact | Duration Impact | Validation Rule |
|---|---|---|---|:---:|:---:|---|
| **`_` / `॒`** | Komal Swara Underline | Bhatkhande | Lowers pitch by one semitone. | -1 semitone | None | Only valid on Re, Ga, Dha, Ni. Invalid on Sa or Pa. |
| **`'` / `म॑`** | Tivra Madhyam Stroke | Bhatkhande | Raises Madhyam to Augmented 4th / Tritone. | +1 semitone | None | Valid only on Madhyam (Ma). Invalid on other swaras. |
| **`.` (below)** | Mandra Saptak Dot | Bhatkhande | Indicates lower octave (Kharaj). | -12 semitones | None | Valid on all 7 swaras. |
| **`˙` / `'` (above)**| Taar Saptak Dot | Bhatkhande | Indicates upper octave. | +12 semitones | None | Valid on all 7 swaras. |
| **`⌒`** | Meend Arch | Bhatkhande | Continuous microtonal vocal glide. | Continuous | Spans notes | Must enclose at least two distinct pitches. |
| **`ऽ` / `-`** | Avagraha (मात्रा विस्तार) | Bhatkhande | Extends sound of preceding note by 1 matra. | Sustains note | +1.0 matra | Cannot begin a score without a preceding note. |
| **`X`** | Sam Marker | Bhatkhande | The first and most accented beat of a Taal cycle. | None | None | Must occur on Beat 1 of cycle. |
| **`0`** | Khali Marker | Bhatkhande | The unaccented wave of the hand dividing the cycle. | None | None | Cannot occur on Sam (Beat 1). |
| **`\`** | Paluskar Komal Slant | Paluskar | Komal swara in Paluskar system. | -1 semitone | None | Valid on Re, Ga, Dha, Ni only. |
| **`/`** | Paluskar Tivra Stroke | Paluskar | Tivra Madhyam in Paluskar system. | +1 semitone | None | Valid on Ma only. |
| **`1`** | Paluskar Sam | Paluskar | First beat of Taal cycle in Paluskar notation. | None | None | Occurs on Beat 1 (Paluskar uses '1' instead of 'X'). |
| **`+`** | Paluskar Quarter-Matra | Paluskar | Indicates note lasting 1/4 of a matra. | None | 0.25 beat | Valid on any swara in Paluskar profile. |

---

### 2.2 Western Staff & MusicXML Symbols

| Symbol | Official Name | System | Musical Meaning | Rendering / Engraving Rule |
|---|---|---|---|---|
| **`𝄞`** | Treble Clef (G-Clef) | Western | Fixes G4 on the 2nd line of the staff. | Standard G-clef glyph U+1D11E at measure start. |
| **`𝄢`** | Bass Clef (F-Clef) | Western | Fixes F3 on the 4th line of the staff. | Standard F-clef glyph U+1D122. |
| **`♯` / `#`** | Sharp Accidental | Western | Raises pitch by one chromatic semitone. | Placed immediately preceding the notehead. |
| **`♭` / `b`** | Flat Accidental | Western | Lowers pitch by one chromatic semitone. | Placed immediately preceding the notehead. |
| **`.` (above/below)**| Staccato Dot | Western | Shortens sounding duration to ~50% with detached attack. | Dot placed opposite note stem directly above/below notehead. |
| **`>`** | Accent (Marcato) | Western | Dynamic emphasis with strong initial vocal attack. | Wedge placed above or below notehead. |
| **`-` (above/below)**| Tenuto | Western | Hold note for its full duration with slight stress. | Horizontal line placed above or below notehead. |
| **`𝄐`** | Fermata | Western | Hold note longer than written duration at conductor's discretion. | Semicircle with dot over notehead. |

---

### 2.3 Modern Vocal Performance Symbols

| Symbol / Tag | Technique Name | Acoustic & Performance Impact | Mixing / Studio Guidance |
|---|---|---|---|
| **`[CHEST]`** | Chest Voice (Voce di Petto) | Grounded fundamental resonance; thyroarytenoid dominant. | Warm lower fundamental; apply HPF around 80 Hz. |
| **`[MIX]`** | Mixed Voice (Voce Mista) | Balanced co-contraction; effortless passaggio navigation. | Forward epilaryngeal twang; high presence at 3 kHz. |
| **`[HEAD]`** | Head Voice (Voce di Testa) | Luminous, soaring acoustic resonance; cricothyroid dominant. | Gentle opto compression; plate reverb send. |
| **`[FALSETTO]`** | Falsetto | Airy, thin vocal fold edges; delicate vulnerability. | De-ess carefully; avoid heavy saturation. |
| **`[BELT]`** | Vocal Belt | Brassy acoustic power past passaggio with high adduction. | Keep 12 dB headroom on preamp; fast peak compression. |
| **`[WHISPER]`** | Whisper / Sotto Voce | Minimal cord adduction, intimate microphone storytelling. | High vocal fader automation (+3 dB); avoid clipping. |
| **`[BREATH]`** | Standard Diaphragmatic Breath | 360-degree intercostal breath replenishment. | Keep silent on mic; position pop filter 6 inches away. |
| **`[QUICK BREATH]`**| Catch Breath | Rapid 16th-note inhalation in fast pop/rap lines. | Short pause without tempo drag. |
| **`[MEEND]`** | Vocal Meend Slide | Continuous microtonal portamento between words. | Smooth vocal legato without glottal re-attack. |
| **`[VIB]`** | Vibrato | Periodic 5–7 Hz pitch oscillation on held vowels. | Natural suspension; do not force artificial tremolo. |
| **`[SCOOP]` / `/`** | Vocal Scoop | Gliding upward into the target pitch from below. | Conversational intimacy; avoid lazy intonation. |
| **`[FALL]` / `\`** | Vocal Fall-Off | Dropping pitch downward rapidly at line end. | Defeated, sassy, or contemplative closure. |

---

## 3. Disambiguation Rules for Ambiguous Symbols

Several symbols share identical punctuation glyphs across different musical systems. UAS strictly evaluates context to prevent silent misinterpretation:

1. **The Dot (`.`)**:
   - In **Bhatkhande Notation**, a dot placed **beneath** a swara (e.g. `.P` or `प्̣`) denotes the **Mandra Saptak** (lower octave).
   - In **Bhatkhande Notation**, a dot placed **above** a swara (e.g. `S'` or `सा॑`) denotes the **Taar Saptak** (upper octave).
   - In **Western Notation**, a dot placed **adjacent** to a notehead denotes a **dotted note** (+50% duration).
   - In **Western Notation**, a dot placed **above/below** a notehead denotes **staccato** (detached articulation).
2. **The Plus Sign (`+`)**:
   - In **Paluskar Notation**, `+` denotes a **1/4-matra duration** (sixteenth note).
   - In **Paluskar Notation**, `+` also denotes **Khali** (unaccented beat) in rhythmic grids.
   - In **Bhatkhande Notation**, `+` is sometimes used as a synonym for **Sam** (`X`).
3. **The Digit `1`**:
   - In **Paluskar Notation**, `1` denotes the **Sam** (first beat of the cycle).
   - In **Bhatkhande Notation**, `1` is never used for Sam (Bhatkhande uses `X`).

---

## 4. Conflict Resolution & Validation Protocol

The `NotationValidator` flags contradictory vocal instructions:
- **`[WHISPER]` + `[BELT]`**: Mutually exclusive. A singer cannot produce high-intensity closed-phase belting while whispering. *Resolution*: Drop either `[WHISPER]` or `[BELT]`.
- **`[CHEST]` + `[FALSETTO]`**: Mutually exclusive. A singer cannot simultaneously phonate in pure thick-fold chest voice and posterior-chink falsetto without entering mixed voice. *Resolution*: Transition to `[MIX]`.
- **Tied Note Pitch Mismatch**: A tie connects notes of **identical pitch**. If pitches differ, UAS flags `ERR_UNMATCHED_TIE_PITCH` and recommends a **slur** instead.
