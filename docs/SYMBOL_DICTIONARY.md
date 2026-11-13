# Universal AI Songwriter (UAS) v2.4 — Unified Symbol Dictionary

## 1. Overview
The Unified Symbol Dictionary (`uas.notation.dictionary.UnifiedSymbolDictionary`) serves as the central authoritative registry for musical, prosodic, and vocal performance symbols across South Asian classical traditions (Bhatkhande, Paluskar), Western staff notation, and modern studio vocal recording workflows.

Every symbol registered in the UAS backend is cross-validated by `NotationValidator` (`uas/notation/validator.py`) and parsed by `VocalSymbolParser` (`uas/notation/vocal/symbols.py`).

---

## 2. Complete Symbol Registry

### 2.1 Indian Classical Symbols (Bhatkhande & Paluskar)

| Symbol / Glyph | Official Name (Devanagari & English) | System | Musical Meaning & Performance Guidance | Pitch Impact | Duration Impact | Practical Example | Validation Rule |
|:---:|---|:---:|---|:---:|:---:|---|---|
| **`_` / `॒`** | Komal Swara Underline (कोमल स्वर रेखा) | Bhatkhande | Lowers pitch by one chromatic semitone (minor 2nd, minor 3rd, minor 6th, minor 7th). | -1 semitone | None | `रे॒ ग॒ ध॒ नि॒` / `r g d n` | Only valid on Re, Ga, Dha, Ni. Invalid on Sa or Pa. |
| **`'` / `म॑`** | Tivra Madhyam Stroke (तीव्र मध्यम ऊर्ध्व रेखा) | Bhatkhande | Raises Madhyam to Augmented 4th / Tritone. | +1 semitone | None | `म॑` / `M'` | Valid only on Madhyam (Ma). Invalid on other swaras. |
| **`.` (below)** | Mandra Saptak Dot (मन्द्र सप्तक अधो बिन्दु) | Bhatkhande | Indicates lower octave (Kharaj). | -12 semitones | None | `प̣ ध̣ नि̣` / `.P .D .N` | Valid on all 7 swaras. |
| **`˙` / `'` (above)**| Taar Saptak Dot (तार सप्तक ऊर्ध्व बिन्दु) | Bhatkhande | Indicates upper octave. | +12 semitones | None | `सां रें गं` / `S' R' G'` | Valid on all 7 swaras. |
| **`⌒`** | Meend Arch (मींड चाप) | Bhatkhande | Continuous microtonal vocal glide or portamento between swaras. | Continuous | Spans notes | `⌒(प ग)` / `⌒(P G)` | Must enclose at least two distinct pitches. |
| **`ऽ`** | Avagraha (अवग्रह - मात्रा विस्तार) | Bhatkhande | Extends sound of preceding swara or lyric vowel by 1 matra (beat). | Sustains note | +1.0 matra | `सा ऽ ऽ` (Sa held 3 beats) / `माया ऽ` | Cannot begin a score without a preceding note. |
| **`-`** | Dash Sustain (मात्रा विस्तार रेखा) | Bhatkhande | Extends sound of preceding swara or lyric syllable by 1 beat (equivalent to `ऽ`). | Sustains note | +1.0 matra | `S - R -` (Sa 2 beats, Re 2 beats) | Cannot begin a score phrase without a preceding note. |
| **`(कण)` / `(S)R`**| Kan Swara / Grace Note (कण स्वर / स्पर्श स्वर) | Bhatkhande | Grace note rapidly touching an adjacent swara before landing on the target note. | Fleeting pitch touch | Negligible (<0.1s) | `(प)ध` (touching Pa before Dha) / `(S)R` | Must precede or sit above a main swara. |
| **`[MURKI]`** | Murki (मुर्की - द्रुत स्वर-गुच्छ) | Bhatkhande | Swift, light, ornate cluster of 3–4 swaras executed rapidly around a target note. | Circular turn | 0.5 to 1.0 matra | `[MURKI] (नि॒ ध नि॒ सा)` | Valid in semi-classical, Thumri, Ghazal, and Sugam Sangeet. |
| **`[KHATKA]`** | Khatka / Gitkari (खटका / गिटकरी) | Bhatkhande | Sharp, dramatic turn or cluster of swaras with quick dynamic rhythmic bite. | 4-note turn | 0.5 to 1.0 matra | `[KHATKA] (ध नि ध प)` | Must be attached to a melodic phrase. |
| **`[GAMAK]`** | Gamak (गमक - कम्पित स्वर) | Bhatkhande | Heavy, powerful oscillation between two swaras originating from deep diaphragm/chest. | Forceful pulse | 1.0 to 2.0 matras | `[GAMAK] सा~रे~सा` | Requires deep diaphragmatic support; avoid throat tension. |
| **`[ANDOLAN]`** | Andolan (आन्दोलन - मन्द दोलन) | Bhatkhande | Slow, gentle, wide oscillation on a specific microtonal shruti (e.g. Komal Ga). | ±15 to ±30 cents | Sustained (≥2 matras) | `ग॒~ [ANDOLAN]` (in Darbari / Todi) | Valid on ragas featuring andolita swaras. |
| **`~`** | Tilde Glide / Wave (लहर मींड चिह्न) | Bhatkhande | Denotes continuous vocal slide, Meend, or microtonal wave between notes or lyrics. | Continuous | Shares time | `प~ग` / `माया~लु` | Must connect two defined swaras or syllables. |
| **`X`** | Sam Marker (सम चिह्न) | Bhatkhande | The first, most accented beat of a rhythmic Taal cycle. | None | None | Beat 1 marked with `X` | Must occur on Beat 1 of a Taal cycle. |
| **`0`** | Khali Marker (खाली चिह्न) | Bhatkhande | The unaccented wave of the hand dividing the rhythmic cycle. | None | None | Beat 5 in Keharwa marked with `0` | Cannot occur on Sam (Beat 1). |
| **`2`** | Tali 2 Marker (दूसरी ताली चिह्न) | Bhatkhande | Second accented clap of cycle (e.g. Beat 5 in TeenTaal, Beat 4 in Roopak). | None | None | Beat 5 in TeenTaal marked with `2` | Cannot occur on Sam (Beat 1). |
| **`3`** | Tali 3 Marker (तीसरी ताली चिह्न) | Bhatkhande | Third accented clap of cycle (e.g. Beat 13 in TeenTaal). | None | None | Beat 13 in TeenTaal marked with `3` | Cannot occur on Sam or Khali. |
| **`\`** | Paluskar Komal Slant (पलुस्कर कोमल चिह्न) | Paluskar | Komal swara downward slanted stroke under/alongside swara. | -1 semitone | None | `R\` (Komal Re) | Valid on Re, Ga, Dha, Ni only. |
| **`/`** | Paluskar Tivra Stroke (पलुस्कर तीव्र मध्यम) | Paluskar | Tivra Madhyam upward slanted stroke above Ma. | +1 semitone | None | `M/` (Tivra Ma) | Valid on Ma only. |
| **`1`** | Paluskar Sam (१ सम) | Paluskar | Sam in Paluskar notation denoted by digit `1` rather than `X`. | None | None | Beat 1 marked with `1` | Occurs on Beat 1 (Paluskar profile). |
| **`+`** | Paluskar Quarter-Matra (पाव मात्रा चिह्न) | Paluskar | Indicates note lasting 1/4 of a matra (Sixteenth note). | None | 0.25 beat | `S+` (Quarter-matra Sa) | Valid on any swara in Paluskar profile. |

---

### 2.2 Western Staff & MusicXML Symbols

| Symbol / Glyph | Official Name | System | Musical Meaning & Rendering Rule | Duration / Pitch Impact | Practical Example | Validation Rule |
|:---:|---|:---:|---|:---:|---|---|
| **`𝄞`** | Treble Clef (G-Clef) | Western | Fixes G4 on the 2nd line of 5-line staff; standard for female and tenor voices. | Staff reference | `𝄞` at measure start | Must appear at beginning of staff. |
| **`𝄢`** | Bass Clef (F-Clef) | Western | Fixes F3 on the 4th line of staff; standard for bass and baritone voices. | Staff reference | `𝄢` at measure start | Must appear at start of bass staff. |
| **`♯` / `#`** | Sharp Accidental (Diesis) | Western | Raises pitch by one chromatic semitone. | +1 semitone | `F#4`, `C#3` | Valid on all Western pitch classes A-G. |
| **`♭` / `b`** | Flat Accidental (Bemolle) | Western | Lowers pitch by one chromatic semitone. | -1 semitone | `Bb4`, `Eb3` | Valid on all Western pitch classes A-G. |
| **`♮`** | Natural Accidental (Bequadro) | Western | Cancels preceding sharp (#) or flat (b), restoring natural diatonic pitch. | Natural pitch | `F♮4` | Valid on note pitches A-G. |
| **`.` (above/below)**| Staccato Dot | Western | Shortens sounding duration to ~50% with crisp, detached attack. | 50% sounding | `C4.` (Staccato Quarter) | Valid on notes; invalid on rests. |
| **`>`** | Accent (Marcato / Sforzando) | Western | Emphasizes note with dynamic prominence and strong initial attack. | Dynamic attack | `>` over downbeat note | Valid on notes only. |
| **`-` (above/below)**| Tenuto (Stress Mark) | Western | Holds note for full 100% duration without detachment, with slight stress. | Full duration | `C4-` (Tenuto note) | Valid on notes only. |
| **`𝄐`** | Fermata / Pause | Western | Holds note or rest beyond nominal written value at performer's discretion. | Indefinite hold (1.5x–2x) | `G4𝄐` (Final cadential note) | Valid on notes, chords, and rests. |

---

### 2.3 Modern Vocal Performance Symbols

| Symbol / Tag | Technique Name (English & Devanagari) | Acoustic & Performance Impact | Diaphragm & Breath Guidance | Studio / Mixing Guidance | Practical Example |
|---|---|---|---|---|---|
| **`[CHEST]`** | Chest Voice (उरस् स्वर / मन्द्र वक्ष ध्वनि) | Thick vocal fold vibration (M1); warm, grounded fundamental resonance. | Grounded low abdominal support; relaxed larynx. | Warm lower fundamental; apply HPF around 80 Hz. | `[CHEST] सडकको कथा मेरो` |
| **`[MIX]`** | Mixed Voice (मिश्रित स्वर / मध्य संयोजन) | Balanced co-contraction navigating passaggio without break or strain. | Elevated subglottic pressure with forward pharyngeal twang. | Forward presence boost around 3 kHz; clean optical compression. | `[MIX] माया~लु नशालु नजर` |
| **`[HEAD]`** | Head Voice (मूर्ध्न स्वर / शिर ध्वनि) | Thin vocal fold vibration (M2); luminous, bell-like, soaring cranial resonance. | Elevated breath flow; lifted soft palate. | Gentle opto compression; lush plate/hall reverb send. | `[HEAD] (ध नि॒ सां) उडिरह्यो मन` |
| **`[FALSETTO]`** | Falsetto (छाया स्वर / काकली) | Airy, thin vocal fold edges with posterior glottal chink; ethereal texture. | Gentle support; avoid high breath blast. | De-ess carefully; avoid harsh harmonic saturation. | `[FALSETTO] हरायो कि ऽ` |
| **`[BELT]`** | Vocal Belt (तीव्र शक्ति स्वर) | Brassy acoustic power past passaggio with high thyroarytenoid adduction. | Maximum low pelvic locking; avoid laryngeal constriction. | Keep 12 dB headroom on preamp; fast FET peak compression. | `[BELT] उज्यालो बनौँ हामी दुई!` |
| **`[WHISPER]`** | Whisper / Sotto Voce (मन्द कानाफूसी) | Minimal vocal cord adduction; intimate, unvoiced or lightly voiced storytelling. | Gentle steady breath release. | High vocal fader automation (+3 to +5 dB); noise gate check. | `[WHISPER] don't say a word` |
| **`[साँस]`** | Devanagari Vocal Breath Mark (श्वास विराम चिह्न) | Designated point for diaphragmatic inhalation in Nepali/Hindi vocal lyrics. | 360-degree lower rib and abdominal expansion. | Silent inhalation; position singer 6 inches from pop filter. | `माया~लु ऽ - [साँस] नशालु नजरले` |
| **`[BREATH]`** | Standard Diaphragmatic Breath (श्वास चिह्न) | Standard breath replenishment between melodic phrases. | Low diaphragmatic inhalation without clavicular chest lift. | Keep clean and natural; cross-fade room tone if needed. | `तिम्रो माया [BREATH] ब्युँझायो` |
| **`[QUICK BREATH]`**| Quick Catch-Breath (क्षिप्र श्वास) | Rapid 16th-note micro-inhalation in fast pop/rap lines without dragging tempo. | Fast lower abdominal release. | Minimal edit required; preserve rhythmic groove. | `धड्कन छिटो [QUICK BREATH] चल्यो` |
| **`[LONG BREATH]`** | Long Reset Breath (दीर्घ श्वास) | Full 1-to-2 beat diaphragmatic replenishment between major song sections. | Full physical reset, posture re-alignment. | Seamless section transition; zero vocal spill. | `[LONG BREATH] (Antara prep)` |
| **`[BREATH BEFORE CLIMAX]`**| Power Climax Breath (शिखर पूर्व श्वास) | Deep 360-degree power inhalation immediately preceding peak belt or high note. | Pre-tunes vocal tract acoustics; max pulmonary reserve. | Retain subtle natural intake sound for emotional urgency. | `[BREATH BEFORE CLIMAX] [BELT] शिखरसम्म!` |
| **`[PAUSE]`** | Dramatic Silence / Caesura (विश्राम / विराम) | Deliberate full stop or musical silence across vocal and rhythm tracks. | Suspended breath or silent pause. | Absolute silence for dynamic punch and suspense. | `तिमी नै हौ... [PAUSE] मेरो संसार` |
| **`[MEEND]`** | Vocal Meend Slide (मींड प्रवाह) | Continuous microtonal vocal slide between emotional words or notes. | Unbroken phonation with consistent breath support. | Smooth vocal legato without stepped pitch artifacts. | `तिम्रो [MEEND] माया` |
| **`[VIB]`** | Vibrato (कम्पन / भाइब्रेटो) | Periodic 5–7 Hz pitch oscillation on held vowels. | Free airflow; relaxed laryngeal suspension. | Natural acoustic resonance; avoid artificial chorus plugin. | `life— [VIB]` |
| **`[SCOOP]` / `/`** | Vocal Scoop (आरोही उत्थान) | Attacking pitch slightly below and sliding swiftly upward into note center. | Dynamic initial glottal glide. | Warm, soulful touch; avoid lazy pitch wandering. | `/नजरले\` |
| **`[FALL]` / `\`** | Vocal Fall-Off (अवरोही पतन) | Dropping pitch downward rapidly at phrase end with relaxed breath release. | Relaxed abdominal release. | Sassy, contemplative, or resigned ending nuance. | `छोडेर जान्न\` |
| **`[MELISMA]`** | Melisma / Rapid Vocal Run (तान / आलाप गुच्छ) | Singing fluid sequence of multiple pitches on a single sustained vowel. | High vocal agility; flexible breath metering. | Transparent fast-attack optical compressor; clear stereo delay. | `[MELISMA] आ— (सा रे ग रे सा)` |
| **`[RIFF]`** | Vocal Riff / Run (द्रुत अलङ्कार / रिफ) | Fast, intricate pentatonic flourish or ornament characteristic of modern R&B/pop. | Staccato abdominal agility and light vocal cord coordination. | High-frequency detail and stereo width enhancement. | `[RIFF] yeah—` |
| **`[AD-LIB]`** | Vocal Ad-Libitum (स्वेच्छा आलाप / एड-लिब) | Improvised vocal counter-melodies, backing hums, or passionate cries layered over hook. | Free expressive vocal delivery. | Panned stereo background (L30 / R30); wet reverb send. | `[AD-LIB] (ओह माया... yeah yeah)` |

---

## 3. Disambiguation Rules for Ambiguous Symbols

Several symbols share identical punctuation glyphs across different musical systems. UAS strictly evaluates context to prevent silent misinterpretation:

1. **The Dot (`.`)**:
   - In **Bhatkhande Notation**, a dot placed **beneath** a swara (e.g. `.P` or `प्̣` / `नि̣`) denotes the **Mandra Saptak** (lower octave).
   - In **Bhatkhande Notation**, a dot placed **above** a swara (e.g. `S'` or `सां` / `रें`) denotes the **Taar Saptak** (upper octave).
   - In **Western Notation**, a dot placed **adjacent** to a notehead denotes a **dotted note** (+50% duration).
   - In **Western Notation**, a dot placed **above/below** a notehead denotes **staccato** (detached articulation).
2. **The Dash (`-`)**:
   - In **Bhatkhande & Sargam Notation**, `-` denotes **1-matra extension / sustain** of the preceding note (identical to Devanagari Avagraha `ऽ`).
   - In **Western Staff Notation**, `-` placed above or below the notehead denotes **Tenuto** (full duration with gentle stress).
3. **The Slanted Strokes (`/` and `\`)**:
   - In **Paluskar Notation**, `\` denotes a **Komal Swara** and `/` denotes **Tivra Madhyam**.
   - In **Modern Vocal Performance Notation**, `/word` denotes an **upward scoop** and `word\` denotes a **downward fall-off**.
4. **The Plus Sign (`+`)**:
   - In **Paluskar Notation**, `+` denotes a **1/4-matra duration** (sixteenth note) and sometimes Khali.
   - In **Bhatkhande Notation**, `+` is occasionally used as a synonym for **Sam** (`X`).
5. **The Digit `1`**:
   - In **Paluskar Notation**, `1` denotes **Sam** (first beat of the cycle).
   - In **Bhatkhande Notation**, `1` is never used for Sam (Bhatkhande uses `X` for Sam, `0` for Khali, and `2`, `3` for subsequent claps).

---

## 4. Conflict Resolution & Validation Protocol

The `NotationValidator` (`uas/notation/validator.py`) flags contradictory vocal instructions and syntax errors:
- **`[WHISPER]` + `[BELT]`**: Mutually exclusive. A singer cannot produce high-intensity closed-phase belting while whispering. *Resolution*: Drop either `[WHISPER]` or `[BELT]`.
- **`[CHEST]` + `[FALSETTO]`**: Mutually exclusive. A singer cannot simultaneously phonate in pure thick-fold chest voice and posterior-chink falsetto without entering mixed voice. *Resolution*: Transition to `[MIX]`.
- **Avagraha or Dash at Measure Start**: Cannot place `ऽ` or `-` at the start of a musical phrase without a preceding sounding note.
- **Tied Note Pitch Mismatch**: A tie connects notes of **identical pitch**. If pitches differ, UAS flags `ERR_UNMATCHED_TIE_PITCH` and recommends a **slur** instead.
- **Tivra Marker on Ineligible Swara**: Tivra marker (`'`) is valid **only on Madhyam (Ma)** in Indian classical music. Any application to Sa, Re, Ga, Pa, Dha, Ni raises a validation error.
- **Komal Marker on Sa or Pa**: Sa and Pa are *Achala* (immovable) swaras. Underlining Sa or Pa raises a fatal validation error.
