# Universal AI Songwriter (UAS) v2.1 — Western Music Notation & MusicXML Guide

## 1. Overview
The Western Music Notation Engine in UAS v2.1 provides professional staff visualization, ABC notation, and valid open **MusicXML 3.1** score generation for digital audio workstations, score editors, and session vocalists.

---

## 2. Clefs & Vocal Ranges

| Clef | Glyph | Pitch Anchor | Primary Voice Types |
|---|:---:|---|---|
| **Treble Clef (G-Clef)** | `𝄞` | Fixes **G4** on the 2nd line of the staff. | Soprano, Mezzo-Soprano, Contralto, Tenor (transposed 8vb) |
| **Bass Clef (F-Clef)** | `𝄢` | Fixes **F3** on the 4th line of the staff. | Bass, Baritone |
| **Alto Clef (C-Clef)** | `𝄡` | Fixes **C4** (Middle C) on the 3rd line. | Viola, high male countertenor |
| **Tenor Clef (C-Clef)** | `𝄡` | Fixes **C4** on the 4th line. | Cello, Bassoon, upper tenor orchestral range |

---

## 3. Accidentals & Key Signatures

### 3.1 Accidentals
- **Sharp (`♯` / `#`)**: Raises pitch by one chromatic semitone.
- **Flat (`♭` / `b`)**: Lowers pitch by one chromatic semitone.
- **Natural (`♮`)**: Cancels any preceding sharp or flat within the measure.
- **Double Sharp (`𝄪` / `x`)**: Raises pitch by two chromatic semitones (whole step).
- **Double Flat (`𝄫` / `bb`)**: Lowers pitch by two chromatic semitones (whole step).

### 3.2 Key Signatures & Circle of Fifths
Key signatures establish the tonal center and eliminate redundant accidental glyphs:
- **0 Sharps/Flats**: `C Major / A Minor`
- **Sharps (Ascending 5ths)**:
  * 1 Sharp (F#): `G Major / E Minor`
  * 2 Sharps (F#, C#): `D Major / B Minor`
  * 3 Sharps (F#, C#, G#): `A Major / F# Minor`
  * 4 Sharps (F#, C#, G#, D#): `E Major / C# Minor`
  * 5 Sharps (F#, C#, G#, D#, A#): `B Major / G# Minor`
- **Flats (Descending 5ths / Ascending 4ths)**:
  * 1 Flat (Bb): `F Major / D Minor`
  * 2 Flats (Bb, Eb): `Bb Major / G Minor`
  * 3 Flats (Bb, Eb, Ab): `Eb Major / C Minor`
  * 4 Flats (Bb, Eb, Ab, Db): `Ab Major / F Minor`

---

## 4. Note Values, Durations & Rests

In standard Western 4/4 meter (Common Time):

| Note Value | Duration in Beats | MusicXML `<type>` | Rest Symbol |
|---|:---:|---|:---:|
| **Whole Note (Semibreve)** | 4.0 | `<type>whole</type>` | `𝄻` (hangs below 4th line) |
| **Half Note (Minim)** | 2.0 | `<type>half</type>` | `𝄼` (sits above 3rd line) |
| **Quarter Note (Crotchet)** | 1.0 | `<type>quarter</type>` | `𝄽` |
| **Eighth Note (Quaver)** | 0.5 | `<type>eighth</type>` | `𝄾` |
| **Sixteenth Note (Semiquaver)** | 0.25 | `<type>16th</type>` | `𝄿` |
| **Thirty-second Note** | 0.125 | `<type>32nd</type>` | `𝅀` |
| **Dotted Quarter Note** | 1.5 | `<type>quarter</type><dot/>` | `𝄽.` |

---

## 5. Critical Distinction: Ties vs. Slurs

Untrained engravers frequently confuse ties and slurs:

```text
CORRECT TIE (Identical Pitch):
C4 ────(TIE)────► C4
(Sound sustains across barline without re-attacking)

CORRECT SLUR (Different Pitches / Legato Melisma):
C4 ────(SLUR)───► E4 ───────────► G4
(Syllable sung in one unbroken breath across changing pitches)
```

- **Tie (`<tied type="start"/>`)**: Connects two notes of the **exact same pitch**. The second note is not re-articulated; its duration is added to the first note.
- **Slur (`<slur type="start"/>`)**: Connects two or more notes of **different pitches**. Indicates legato phrasing or a vocal melisma sung on a single vowel syllable.

---

## 6. MusicXML 3.1 Digital Score Standard

UAS v2.1 generates valid MusicXML 3.1 `score-partwise` documents:

```xml
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE score-partwise PUBLIC "-//Recordare//DTD MusicXML 3.1 Partwise//EN" "http://www.musicxml.org/dtds/partwise.dtd">
<score-partwise version="3.1">
  <work><work-title>Juneli Maya</work-title></work>
  <part-list>
    <score-part id="P1"><part-name>Vocal Lead</part-name></score-part>
  </part-list>
  <part id="P1">
    <measure number="1">
      <attributes>
        <divisions>4</divisions>
        <key><fifths>0</fifths><mode>major</mode></key>
        <time><beats>4</beats><beat-type>4</beat-type></time>
        <clef><sign>G</sign><line>2</line></clef>
      </attributes>
      <sound tempo="90"/>
      <note>
        <pitch><step>C</step><octave>4</octave></pitch>
        <duration>4</duration>
        <type>quarter</type>
        <lyric number="1"><text>तिमी</text></lyric>
      </note>
    </measure>
  </part>
</score-partwise>
```

This XML document opens instantly in **MuseScore, Sibelius, Finale, and Dorico**.
