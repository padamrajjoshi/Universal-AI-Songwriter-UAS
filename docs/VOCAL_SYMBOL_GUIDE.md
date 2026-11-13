# Universal AI Songwriter (UAS) v2.1 — Modern Vocal Performance Symbols & Score Guide

## 1. Overview
The Vocal Performance Symbol Engine in UAS v2.1 provides contemporary vocalists, producers, arrangers, and vocal coaches with standardized, bracketed cues and musical markings to communicate performance intent directly on lead sheets.

---

## 2. Standard Vocal Performance Symbols

### 2.1 Vocal Registration Tags
Registration cues guide the vocalist's muscular coordination across song sections:
- **`[CHEST]`**: Phonate in chest voice (Thyroarytenoid dominant). Used for conversational verses and grounded storytelling.
- **`[MIX]`**: Phonate in mixed voice (balanced TA-CT co-contraction). Blends chest power with head resonance for soaring pre-choruses and anthemic choruses.
- **`[HEAD]`**: Phonate in pure head voice (Cricothyroid dominant). Luminous, pure upper register for soaring melodies without strain.
- **`[FALSETTO]`**: Thin-fold vocal fold vibration with a gentle posterior gap. Airy, vulnerable, and delicate.

### 2.2 Dynamic Delivery & Vocal Texture Tags
- **`[BELT]`**: High-power mixed belt using acoustic twang (epilaryngeal narrowing). Reserved for Chorus hooks and Bridge emotional climaxes.
- **`[WHISPER]`**: Unvoiced or lightly voiced sotto voce phonation for intimate, close-mic verse lines.
- **`[MELISMA]`**: Multiple pitches articulated on a single vowel syllable.
- **`[RIFF]` / `[RUN]`**: Fast scalar agile vocal riff.
- **`[AD-LIB]`**: Free improvisation around the melodic hook.
- **`[HARMONY: +3rd]` / `[HARMONY: +6th]`**: Dedicated backing harmony passes.

### 2.3 Breath Control & Phrase Architecture Tags
- **`[BREATH]`**: Full diaphragmatic inhalation at phrase boundary (typically 1 beat duration).
- **`[QUICK BREATH]`**: Fast catch-breath (sixteenth-note duration) during fast-tempo pop, rap, or folk phrases.
- **`[LONG BREATH]`**: Two-bar calm replenishment before demanding choruses.
- **`[BREATH BEFORE CLIMAX]`**: Mandatory acoustic reset before high-belt climaxes.
- **`[PAUSE]`**: Measured musical silence / fermata.

### 2.4 Vocal Ornaments & Inflections
- **`[MEEND]` / `~`**: Continuous microtonal vocal slide between words.
- **`[VIB]`**: Expressive 5–7 Hz vibrato on held vowel endings.
- **`[SCOOP]` / `/`**: Gliding upward into target pitch from below.
- **`[FALL]` / `\`**: Dropping pitch downward rapidly at line end.

---

## 3. Persistent Singer Voice Profiles

UAS v2.1 provides a file-backed Singer Voice Profile system (`SingerProfileManager`):
- Avoids gender-based assumptions about vocal tessitura.
- Evaluates individual tested ranges (e.g. `lowest_comfortable_pitch="G2"`, `highest_comfortable_pitch="E4"`).
- Automatically calculates semitone transpositions when a song exceeds a singer's comfortable range.

### CLI Example:
```bash
# Register a singer
uas singer --id singer_priya --name "Priya Gurung" --low A3 --high F#5

# List all registered singers
uas singer --list
```

---

## 4. Vocal Safety & Health Engine

The `VocalSafetyAnalyzer` scans note sequences for acoustic and physiological strain hazards:
1. **Pitch Range Violations**: Notes exceeding the singer's registered comfortable limits.
2. **Sustained High Tessitura Fatigue**: Sustained notes ($>3.0$ seconds) in the top 10% of the singer's range without dynamic relief.
3. **Abrupt Register Leaps**: Ascending leaps of $>10$ semitones without preparation notes or breath resets.
4. **Insufficient Breath Opportunities**: Lines containing $>12$ words without a designated breath mark.

### Ethical & Medical Notice:
> **VOCAL HEALTH NOTICE**: UAS provides acoustic and vocal performance guidance for music production. It does not diagnose vocal cord pathologies or guarantee clinical medical safety. If experiencing persistent hoarseness or vocal fatigue lasting longer than 48 hours, consult a licensed laryngologist.
